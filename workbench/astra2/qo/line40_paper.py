"""
Make the two full working discs and the f108v.40 comparison.
"""

from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import SANS
from line40 import KEYS
from line40 import LINE
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from paper import label
from paper import point
from common import WHEEL
from line40 import cycle
from common import output
from paper import Polygon
from audit_paper import DARK
from audit_paper import TEAL
from audit_paper import CREAM
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from collections import defaultdict
from matplotlib.backends.backend_pdf import PdfPages

A = (630, 2432, 1556, 2550)
B = (1556, 2464, 2450, 2560)
LAST = (2040, 2420, 2450, 2491)
NEXT = (638, 2491, 972, 2569)
COUNT = 10
KEYSHEET = {"item": 3, "habent": 4}
HUE = {"item": TEAL, "habent": RUST}
FILL = {"item": LIGHT, "habent": PALE}
GREEN = "#07615c"


def heading(p, n, section):
    p.text(14, 11, "F57V   /   JEDEN ŘÁDEK, DVA KLÍČE", 8, TEAL, bold=True)
    p.text(196, 11, f"{section}     /     {n} Z {COUNT}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)


def title(n, section, caption):
    p = Sheet()
    heading(p, n, section)
    p.text(14, 29, caption, 21.5, INK, SERIF, True)
    return p


def groups(p, folder):
    rows = read_tsv(folder / "line40_words.tsv")
    for start, rect, y, piles in ((0, A, 59, (29, 30, 42, 39, 42)), (5, B, 123, (31, 39, 40, 31, 41))):
        assert sum(piles) == 182
        p.text(14, y - 5, f"f108v.40    /    slova {start+1}–{start+5}", 9.3, GRAY, MONO, True)
        window(p, "f108v", rect, 14, y, 182)
        x = 14
        for j, w in enumerate(piles):
            idx = start + j
            blocks = [(LINE.split()[idx], INK, CREAM)] + [
                (rows[idx + 10 * i]["letters"], HUE[k], FILL[k]) for i, k in enumerate(KEYS)
            ]
            for i, (text, col, fill) in enumerate(blocks):
                v = y + (24.2 if not start else 20.8) + 9.5 * i
                p.rect(x, v, w - 0.65, 9, fill)
                p.text(x + w / 2, v + 4.5, text, 10.7, col, MONO, True, "center")
            x += w


def first(folder):
    p = title(1, "ZKOUŠKA NA F108V", "Jeden řádek, dva klíče")
    p.lines(
        14,
        40,
        [
            "Obě kola dokážou napsat všech deset slov a přečíst je i bez mezer. Každé ti přitom",
            "vrátí jinou pasáž z téže latinské knihy. Zkus číst po sloupcích a pak po řádcích.",
        ],
        5,
        9.5,
    )
    groups(p, folder)
    for i, (name, at, text) in enumerate(
        (
            ("item", "12 / 13", "item animalium quedam habent corrium c…"),
            ("habent", "16 / 25", "habent corrium cum pillo ut equus quedam la…"),
        )
    ):
        y = 184 + 18 * i
        p.text(14, y, name.upper(), 10, HUE[name], bold=True)
        p.text(196, y, at, 10, HUE[name], MONO, True, "right")
        p.text(14, y + 7, text, 12.2, INK, SERIF)
    p.lines(
        14,
        221,
        [
            "Mezery a původní pravopis dole známe z předlohy. Kolo vrací souvislou řadu písmen.",
            "V ní čtu q jako c a p jako f. V tabulce nahoře dělím tu řadu podle slov rukopisu.",
        ],
        5,
        9.4,
    )
    p.rect(14, 234, 182, 24, PALE)
    p.lines(
        18,
        241,
        [
            "Oba klíče jsem sestavila se znalostí obou textů. Na obou stranách řádku",
            "selžou hned na sousedním písmenu. Na listu 6 si to můžeš ověřit sám.",
            "Pro pokus s prvním klíčem si nachystej listy 2, 3, 8 a 10.",
        ],
        5,
        9.5,
    )
    footer(
        p,
        "Beinecke MS 408, f108v.40. Shodný zápis ZL a IT. Oba klíče využívají vybraná místa z přepisu f57v.",
        "Michael Scot, Liber introductorius. Začátky 334 999 a 335 018 po převodu do latin17. Pozice zdroje počítám od nuly.",
    )
    return p


def guide():
    p = title(2, "OBĚMA RUKAMA", "Jak projít celý řádek")
    p.lines(
        14,
        41,
        [
            "Vyber jeden klíč. Vystřihni obě jeho kola. Na podložku z listu 10 polož velké kolo,",
            "na ně malé. Spoj středy nýtkem. Pod pevnou šipku nastav obě výchozí čísla.",
        ],
        5,
        9.5,
    )
    for i, (name, top, start, code, reset) in enumerate(
        (
            ("item", "listy 3 a 8", "12 a 13", "Čti obě čísla pod šipkou.", "13     30     47     64"),
            ("habent", "listy 4 a 9", "16 a 25", "Čti malé číslo proti velké 53.", "8     25     42     59"),
        )
    ):
        x = 14 + 91.6 * i
        p.rect(x, 55, 90.4, 36, FILL[name])
        p.text(x + 4, 61, name.upper(), 10.2, HUE[name], bold=True)
        p.text(x + 86, 61, top, 9.15, INK, align="right")
        p.text(x + 4, 69, "Začni na " + start + ".", 9.4, INK, bold=True)
        p.text(x + 4, 76, code, 9.15)
        p.text(x + 4, 84, reset, 10.9, HUE[name], MONO, True)
    p.text(14, 103, "Vyber tah", 13.1, INK, SERIF, True)
    p.lines(
        14,
        112,
        [
            "Nahoře na kartě jsou běžné zápisy všech písmen. V dolní tabulce najdi řádek pro svou",
            "polohu. Pro uvedená písmena máš místo běžných voleb nové. Ostatní platí dál.",
            "Chybí-li celý řádek, platí běžné volby a také qo.",
        ],
        5,
        9.4,
    )
    p.lines(
        14,
        132,
        [
            "Ještě najdi písmeno malého kola proti velké 53. Pro tohle písmeno použij qo, případně",
            "jen q podle tabulky. Jeho jinou volbu vynech. Pomlčka ve sloupci 53 znamená, že",
            "tentokrát q ani qo k dispozici není. V tom případě platí i pro tohle písmeno karta.",
        ],
        5,
        9.4,
    )
    p.lines(
        14,
        152,
        [
            "Píšeš-li, vezmi další písmeno předlohy. Čteš-li, najdi nabízený zápis na začátku zbytku",
            "rukopisu. V každé poloze se hodí nejvýš jeden zápis. Přečti jej celý.",
            "Jestli nesedí žádný, tady čtení končí.",
        ],
        5,
        9.45,
    )
    p.text(14, 174, "Společně tam, zvlášť zpátky", 13.1, INK, SERIF, True)
    p.lines(
        14,
        183,
        [
            "Podrž obě kola u sebe. Otoč jimi, až bude vybrané malé číslo pod šipkou. U q a qo",
            "to bude zároveň velká 53. Opiš přesně tolik znaků, kolik uvádí karta. Při čtení je",
            "přeškrtni a zapiš si písmeno předlohy. Velké kolo zůstává stát.",
        ],
        5,
        9.35,
    )
    p.lines(
        14,
        202,
        [
            "Po q nebo qo najdi zvýrazněné číslo v téže čtvrtině malého kola, ve které máš prst.",
            "Pod šipku vrať jen toto číslo. Po všem ostatním vrať malé kolo na jeho původní",
            "číslo, u ITEM na 13, u HABENT na 25. Mezera mezi slovy nic nemění.",
        ],
        5,
        9.3,
    )
    p.rect(14, 222, 182, 36, CREAM)
    p.text(18, 229, "Zkus začátek ITEM", 10.9, INK, SERIF, True)
    p.lines(
        18,
        237,
        [
            "Na 12 a 13 má i výjimku. Jdi na malou 58 a vezmi daiin. Dojedeš na velkou 57.",
            "Vrať malou na 13. Teď t na malé 22 dává z velké 66 zápis she. Spolu s e a al",
            "dostaneš sheeal. Z prvních dvou slov tak přečteš i a tem.",
        ],
        5,
        9.3,
    )
    footer(
        p,
        "Čísla na obvodu obou kol počítám od 1 do 68. Každá čtvrtina má stejných sedmnáct písmen.",
        "Kroky oběma směry jsou na listu 7. Plný řádek můžeš přečíst i beze všech vyznačených hranic.",
    )
    return p


def print_card(key):
    name = key.name
    n = KEYSHEET[name]
    col = HUE[name]
    p = title(
        n, "KARTA PRO LIST " + str(n + 5), name.upper() + "    /    " + str(key.start[0]) + " a " + str(key.start[1])
    )
    p.lines(
        14,
        40,
        [
            "Písmeno, číslo na malém kole, přesný opis. Hvězdička u opisu ukazuje na velké kolo.",
            "Na kole může být delší nápis. Řiď se délkou uvedenou zde.",
        ],
        5,
        9.45,
    )
    p.text(14, 55, "Běžné volby", 11.7, INK, SERIF, True)
    p.text(196, 55, "Po běžném tahu vrať malé na " + str(key.home) + ".", 9.35, col, bold=True, align="right")
    for i, (c, (a, _, w)) in enumerate(sorted(key.default.items())):
        x = 14 + 20.3 * (i % 9)
        y = 60 + 15.3 * (i // 9)
        p.rect(x, y, 19.7, 14.7, FILL[name])
        p.text(x + 9.85, y + 4.4, c + " " + str(a), 10.4, col, MONO, True, "center")
        p.text(x + 9.85, y + 10.5, w, 10.1, INK, MONO, True, "center")
    p.text(14, 99, "Změny pro tento tah", 11.65, INK, SERIF, True)
    status = "Řádek určují obě čísla pod šipkou." if key.absolute else "Řádek určí malá proti velké 53."
    p.text(196, 99, status, 9.35, col, bold=True, align="right")
    p.rect(14, 104, 182, 7.5, DARK)
    p.text(29, 107.75, "Poloha", 8.6, "white", bold=True, align="center")
    p.text(53, 107.75, "53", 8.6, "white", bold=True, align="center")
    p.text(70, 107.75, "Náhradní volby pro uvedená písmena", 8.6, "white", bold=True)
    rows = sorted(key.edits)
    dy = 6.7 if len(rows) > 16 else 8.15
    for i, state in enumerate(rows):
        y = 111.5 + i * dy
        action = key.special.get(state, "qo")
        if action != "qo" or i % 2 == 0:
            p.rect(14, y, 182, dy, FILL[name] if action != "qo" else CREAM)
        p.text(29, y + dy / 2, " / ".join(map(str, state)), 9.5, INK, MONO, True, "center")
        p.text(53, y + dy / 2, "–" if action == "-" else action, 10.15, col, MONO, True, "center")
        edits = key.edits[state]
        for j, (c, (a, r, w)) in enumerate(edits.items()):
            w += "*" if r == 1 else ""
            p.text(68 + 32 * j, y + dy / 2, f"{c} {a:>2} {w}", 9.85, INK, MONO, True)
    p.bar(14, 111.5 + len(rows) * dy, 196, 111.5 + len(rows) * dy)
    p.lines(
        14,
        248,
        [
            "Chybí-li poloha v tabulce, písmeno proti velké 53 dává jen qo. Jinde platí běžné volby.",
            "Pomlčka ruší pokyn u 53. Po q i qo vracej malé v téže čtvrtině, v níž jsi skončil.",
        ],
        5,
        9.4,
    )
    footer(
        p,
        "Karta má sedmnáct běžných voleb, "
        + str(sum(len(r) for r in key.edits.values()))
        + " náhrad a "
        + ("šest zvláštních pokynů" if key.absolute else "čtyři zvláštní pokyny")
        + " pro velkou 53.",
        "Pořadí písmen i výjimky jsou součástí pokusného klíče. Kontrolní tahy najdeš na listu 7.",
    )
    return p


def arrow(p, x, y, col=INK):
    p.ax.add_patch(Polygon([(x - 2.7, y - 5.3), (x + 2.7, y - 5.3), (x, y)], closed=True, color=col))


def five(folder):
    p = title(5, "K ČEMU JE PODLOŽKA", "Pět voleb, čtyři polohy")
    p.lines(
        14,
        41,
        [
            "Na kartě ITEM si zakryj vstupní písmena. Pětkrát před sebou máš kee. Pokaždé",
            "potřebuješ jinou volbu. Někdy třetí znak patří až k dalšímu tahu.",
        ],
        5,
        9.5,
    )
    trace = read_tsv(folder / "line40_trace.tsv")
    kt = [v for v in trace if v["key"] == "item" and v["mark"][0] == "k"]
    assert len(kt) == 5 and [int(r["turn"]) for r in kt] == [6, 10, 14, 22, 26]
    p.rect(14, 54, 182, 8.2, DARK)
    cols = (23, 43, 78, 113, 143, 173)
    for x, label_ in zip(cols, ("Tah", "Slovo", "Pod šipkou", "Čtu", "Písmeno", "Malé místo"), strict=True):
        p.text(x, 58.1, label_, 8.45, "white", bold=True, align="center")
    for i, r in enumerate(kt):
        y = 62.2 + 9.75 * i
        color = TEAL if i == 0 else RUST if i == 3 else INK
        vals = (r["turn"], r["word"], r["outer"] + " / " + r["inner"], r["mark"], r["letter"], r["pos"])
        p.rect(14, y, 182, 9.75, LIGHT if i == 0 else PALE if i == 3 else CREAM)
        for x, v in zip(cols, vals, strict=True):
            p.text(x, y + 4.9, v, 10.55, color, MONO, True, "center")
    p.text(14, 121, "Najdi tah 6 a tah 22 na stejném úseku kol.", 12.15, INK, SERIF, True)
    p.text(18, 132, "Tah 6", 9.6, TEAL, bold=True)
    p.text(192, 132, "Tah 22", 9.6, RUST, bold=True, align="right")
    for i in range(22):
        a, b = cycle(i + 51), cycle(i + 62)
        x = 14 + 8.29 * i
        active = i in (2, 19)
        col = TEAL if i == 2 else RUST if i == 19 else INK
        if active:
            arrow(p, x + 3.98, 141, col)
        for j, c in enumerate((a, b)):
            p.rect(x, 142 + j * 8, 7.99, 7.7, col if active else CREAM if not j else LIGHT)
            p.text(x + 4, 146 + j * 8, c, 9.2, "white" if active else col, MONO, True, "center")
    p.lines(
        14,
        165,
        [
            "Nahoře velké kolo, dole malé. Proti velké 53 je v obou případech malá 64.",
            "Kdybys měl jen čísla proti sobě, obě situace by vypadaly stejně. Pod šipkou je",
            "ale v prvním případě 53 a 64, v druhém 2 a 13. Liší se přesně o čtvrt otáčky.",
        ],
        5,
        9.4,
    )
    p.text(14, 189, "Proč nestačí vybrat jinou kopii", 12.5, INK, SERIF, True)
    p.lines(
        14,
        198,
        [
            "Před těmito pěti tahy tě q dovede na velkou 53. Buď rovnou čteš kee, nebo ještě",
            "vezmeš samostatné o pro a. Písmeno a je na 13, 30, 47 a 64.",
            "Může tedy s velkým kolem pohnout jen o celé čtvrtiny. A malá se vrací vždy",
            "na jednu ze čtyř třináctek.",
        ],
        5,
        9.45,
    )
    p.rect(14, 224, 182, 34, CREAM)
    p.lines(
        18,
        231,
        [
            "Zbývají čtyři vzájemná natočení. I kdybys je přidělil libovolně, pátá volba",
            "už se s některou musí dělit. V tomto pokusu pomáhá šipka na podložce.",
            "Kdo by při čtení počkal na další znaky, měl by víc informací. Tady chci",
            "poznat tah už při pohledu na kee.",
        ],
        5.05,
        9.45,
    )
    footer(
        p,
        "Tvrzení platí pro tuto abecedu, rozdělení tahů a společné otáčení. Na ostatní čtení se automaticky nepřenáší.",
        "Čtvrtina je sedmnáct po sobě jdoucích míst. Pro druhý klíč HABENT stačí vidět číslo proti 53.",
    )
    return p


def limits(folder):
    p = title(6, "KONTROLA NA OKRAJÍCH", "Stačí o písmeno dál")
    p.lines(
        14,
        41,
        [
            "Na listu 1 jsme začali přesně od slov item a habent. Co kdybychom v téže knize",
            "začali o písmeno dřív nebo četli o jedno dál? Zkus třeba i nové natočení.",
        ],
        5,
        9.4,
    )
    for i, (rect, head, tail) in enumerate(
        ((LAST, "f108v.39   /   konec", "oteey   chedy   rl"), (NEXT, "f108v.41   /   začátek", "dshedy   tedy"))
    ):
        x = 14 + 92 * i
        p.text(x, 56, head, 9.35, TEAL, MONO, True)
        window(p, "f108v", rect, x, 61, 90)
        p.rect(x, 83, 90, 8.5, CREAM)
        p.text(x + 45, 87.25, tail, 10.7, INK, MONO, True, "center")
    edges = read_tsv(folder / "line40_edges.tsv")
    for i, (name, summary) in enumerate(
        (("item", "e  |  item … corrium c  |  u"), ("habent", "m  |  habent … quedam la  |  n"))
    ):
        y = 102 + 26 * i
        p.text(14, y, name.upper(), 10.2, HUE[name], bold=True)
        p.text(47, y, summary, 10.45, INK, MONO, True)
        for j, r in enumerate(row for row in edges if row["key"] == name):
            x = 14 + 92 * j
            p.rect(x, y + 5, 90, 11, FILL[name])
            p.text(
                x + 5, y + 10.5, r["letter"] + "   →   " + "   ".join(r["options"].split()), 10.2, HUE[name], MONO, True
            )
    p.lines(
        14,
        153,
        [
            "Vlevo musí poslední tah končit na l. Vpravo musí první začít na d. V barevných",
            "řádcích máš všechny možnosti z 272 poloh pro každý klíč. Žádná se nehodí.",
            "Při přímém pokračování napíšeš klíčem ITEM znak v. Klíčem HABENT napíšeš che.",
        ],
        5,
        9.4,
    )
    p.text(14, 176, "Kde jsem měla volnou ruku", 12.9, INK, SERIF, True)
    p.lines(
        14,
        185,
        [
            "V témže úryvku jsem vyzkoušela sedm začátků slov od item po pillo. Při volném výběru",
            "místa a délky opisu prošly tři začátky. Celých deset slov ještě před zkouškou čtení",
            "vyšlo z item jednou, z animalium jednou a z habent sedmnáctkrát.",
        ],
        5,
        9.35,
    )
    p.lines(
        14,
        205,
        [
            "První klíč má 25 náhrad běžného zápisu a šest výjimek pro q. Druhý má 27 náhrad",
            "a čtyři výjimky pro q. Sama jsem vybrala pořadí písmen i začátek. Při čtení druhým",
            "klíčem dostaneš tentýž text ze čtyř společných otočení. Po prvním tahu se sejdou.",
        ],
        5,
        9.35,
    )
    p.rect(14, 225, 182, 33, PALE)
    p.text(18, 232, "Proč mě zajímají zrovna malá 34 a 48", 11.6, RUST, SERIF, True)
    p.lines(
        18,
        240,
        [
            "Na f57v jsou tam značky 172 a 171. U klíče HABENT tu obě ruší příkaz pro q.",
            "Měla jsem pět čitelných možností se stejnou latinou a tímto pohybem ruky.",
            "Vybrala jsem tu, která se značkami souhlasila. Sama o sobě jejich úlohu nedokazuje.",
        ],
        5.05,
        9.1,
    )
    footer(
        p,
        "Beinecke MS 408, f108v.39–41. Předpokládám souvislou předlohu a hranici mezi tahy na konci řádku.",
        "Změna klíče, přeskočení předlohy nebo jiné dělení mezi řádky by vyžadovaly další pravidlo.",
    )
    return p


def table(folder):
    p = title(7, "KONTROLNÍ TAHY", "Zkouška oběma směry")
    p.lines(
        14,
        40,
        [
            "Před a Po jsou čísla pod šipkou, vždy velké / malé. Ve sloupci Na je místo malého",
            "kola, kam dojedeš při společném pohybu. Zelený nebo rezavý pruh vyznačuje q.",
        ],
        5,
        9.45,
    )
    rows = read_tsv(folder / "line40_trace.tsv")
    for i, key in enumerate(KEYS):
        x = 14 + 92 * i
        p.text(x, 54, key.upper(), 10.5, HUE[key], bold=True)
        p.rect(x, 59, 90, 7.4, DARK)
        cols = (4, 19, 36, 49, 61, 80)
        for z, txt in zip(cols, ("Č.", "Před", "Vstup", "Na", "Opis", "Po"), strict=True):
            p.text(x + z, 62.7, txt, 8.25, "white", bold=True, align="center")
        for j, r in enumerate(t for t in rows if t["key"] == key):
            y = 66.4 + 5.33 * j
            on = r["mark"].startswith("q")
            if on or j % 2 == 0:
                p.rect(x, y, 90, 5.33, FILL[key] if on else CREAM)
            cells = (
                r["turn"],
                r["outer"] + "/" + r["inner"],
                r["letter"],
                r["pos"],
                r["mark"],
                r["stop"] + "/" + r["reset"],
            )
            for z, t in zip(cols, cells, strict=True):
                p.text(x + z, y + 2.7, t, 8.75, HUE[key] if on or z == 36 else INK, MONO, on or z in (36, 61), "center")
    footer(
        p,
        "Vlevo je 33 tahů, vpravo 36. Výstup je v obou případech po spojení stejný. Na prvním a třetím slově",
        "uvidíš rozdílné dělení. Pro čtení zakryj sloupec Vstup, pro zápis zakryj sloupec Opis.",
    )
    return p


def inventory(folder, key):
    result = defaultdict(set)
    for r in read_tsv(folder / "line40_choices.tsv"):
        if r["key"] != key.name:
            continue
        result[int(r["ring"]), int(r["contact"])].add(r["mark"])
    printed = {}
    for addr, terms in result.items():
        w = max(terms, key=len)
        assert all(w.startswith(v) for v in terms)
        printed[addr] = w
    return printed


def discs(folder, key):
    p = Sheet()
    col = HUE[key.name]
    data = inventory(folder, key)
    page = KEYSHEET[key.name] + 5
    p.text(9, 11, f"0{page}    /    10", 7.5, GRAY, bold=True)
    for j, (cy, rad) in enumerate(((87, 80), (229, 58))):
        large = j == 0
        start = key.start[j]
        p.circle(105, cy, rad, "white", INK, 0.95)
        circles = (74.5, 63, 58.4) if large else (53.15, 48.2, 38.2, 28.2)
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
            hit = (pos == 53 or pos == start) if large else pos in key.homes
            distance = 77.15 if large else 55.65
            if hit:
                p.circle(
                    *point(cy, distance, a), 2.52 if large else 2.15, col if not large or pos == 53 else INK, "none"
                )
            label(p, cy, distance, a, pos, 8.85 if large else 7.3, "white" if hit else INK, MONO, True)
            if large:
                if pos == 53:
                    p.circle(*point(cy, 60.7, a), 2.05, col, "none")
                    label(p, cy, 60.7, a, "Q", 8.65, "white", MONO, True)
                if (1, pos) in data:
                    p.text(*point(cy, 68.8, a), data[1, pos], 10.1, col, MONO, True, "center", 90 - a)
            else:
                c = key.letters[(pos - 1) % 17]
                main = pos == key.default[c][0]
                p.circle(*point(cy, 50.7, a), 2.04, INK if main else FILL[key.name], "none")
                label(p, cy, 50.7, a, c, 9.3, "white" if main else INK, MONO, True)
                for r, at in ((3, 43.25), (4, 33.2)):
                    w = data.get((r, pos))
                    if w:
                        size = 7.65 if len(w) > 4 else 8.55 if r == 3 else 8.05
                        p.text(*point(cy, at, a), w, size, INK if r == 3 else col, MONO, True, "center", 90 - a)
                if not key.absolute and (pos,) in key.special:
                    label(p, cy, 26.4, a, "–" if key.special[pos,] == "-" else "q", 8.15, col, MONO, True)
        p.cross(105, cy)
    p.text(105, 64, key.name.upper(), 16, col, SERIF, True, "center")
    p.text(105, 74, "VELKÉ KOLO", 8, INK, SANS, True, "center")
    p.text(105, 102, "Začni na velké " + str(key.start[0]) + ".", 10, INK, SANS, True, "center")
    p.text(105, 110, "Po tahu nech stát.", 9, GRAY, align="center")
    p.text(105, 216, key.name.upper(), 11.2, col, SERIF, True, "center")
    p.text(105, 222, "MALÉ KOLO", 7.45, INK, SANS, True, "center")
    p.text(105, 236, "Běžně na " + str(key.home) + ".", 8.35, INK, SANS, True, "center")
    p.text(105, 241, "Po q a qo vracej", 7.8, INK, align="center")
    p.text(105, 245, "v téže čtvrtině.", 7.8, INK, align="center")
    p.text(10, 281, "VYSTŘIHNI", 7.2, GRAY, bold=True)
    p.text(10, 286, "PO OBVODU", 7.2, GRAY, bold=True)
    return p


def base():
    p = Sheet()
    heading(p, 10, "SPOLEČNÁ PODLOŽKA")
    p.text(105, 21, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    arrow(p, 105, 30.7)
    p.circle(105, 111, 80.1, edge=FINE, width=0.9)
    p.circle(105, 111, 58, edge=FINE)
    p.cross(105, 111)
    p.text(105, 95, "Nejdřív velké, potom malé.", 11, INK, SERIF, True, "center")
    p.text(105, 127, "Oba křížky nad středem.", 9.5, GRAY, align="center")
    for i, (tag, where, turn) in enumerate(
        (
            ("item", "Karta 3, kola 8. Pod šipkou 12 a 13.", "Řádek podle obou čísel pod šipkou."),
            ("habent", "Karta 4, kola 9. Pod šipkou 16 a 25.", "Řádek podle malého čísla proti velké 53."),
        )
    ):
        x = 14 + 91.6 * i
        p.rect(x, 198, 90.4, 26, FILL[tag])
        p.text(x + 4, 203.5, tag.upper(), 10.2, HUE[tag], bold=True)
        p.text(x + 4, 211, where, 9.4, INK)
        p.text(x + 4, 218, turn, 9.2, INK)
    p.lines(
        14,
        232,
        [
            "Písmena v tmavém kolečku označují běžná místa. Na velkém kole jsou výřezy z okruhu 1,",
            "na malém z okruhů 3 a 4. Když vidíš více znaků, vezmi od začátku přesně zápis z karty.",
            "U změn na kartě sáhni po uvedeném čísle, i když je písmeno na světlém pozadí.",
        ],
        5,
        9.25,
    )
    p.lines(
        14,
        251,
        [
            "Otáčej oběma koly. Po opisu drž velké a vrať malé. Po q nebo qo na barevné číslo",
            "v téže čtvrtině malého kola. Jinak na 13 u klíče ITEM nebo na 25 u klíče HABENT.",
        ],
        5,
        9.3,
    )
    p.bar(14, 270, 64, 270, INK, 1.3)
    p.bar(14, 268.5, 14, 271.5, INK, 1.3)
    p.bar(64, 268.5, 64, 271.5, INK, 1.3)
    p.text(39, 276, "Kontrola 50 mm", 8.25, GRAY, align="center")
    p.text(196, 275, "Listy tiskni ve stejném měřítku.", 9.4, TEAL, bold=True, align="right")
    return p


def preflight(folder):
    choices = read_tsv(folder / "line40_choices.tsv")
    assert len(choices) == 9248
    for name, key in KEYS.items():
        for r in choices:
            if r["key"] != name:
                continue
            s, h = int(r["outer"]), int(r["inner"])
            pointer = cycle(53 + h - s)
            address = (s, h) if key.absolute else (pointer,)
            rules = {**key.default, **key.edits.get(address, {})}
            flag = key.special.get(address, "qo")
            c = key.letters[(pointer - 1) % 17]
            if flag != "-":
                rules[c] = (pointer, 1, flag)
            pos = int(r["pos"])
            ring = int(r["ring"])
            assert rules[r["letter"]] == (pos, ring, r["mark"])
            assert int(r["stop"]) == cycle(s + pos - h)
            expected = key.home
            if r["mark"].startswith("q"):
                expected = next(v for v in key.homes if (v - 1) // 17 == (pos - 1) // 17)
            assert int(r["reset"]) == expected
    paths = read_tsv(folder / "scot_shift_paths.tsv")
    assert [sum(t["word"] == word for t in paths) for word in ("item", "animalium", "habent")] == [1, 1, 17]
    keys = read_tsv(folder / "scot_key.tsv")
    assert sum(t["word"] == "habent" and t["same_prefix"] == "1" for t in keys) == 5
    assert {KEYS["habent"].letters[16], KEYS["habent"].letters[13]} == {"n", "u"}
    assert WHEEL.row[33] == "@172;" and WHEEL.row[47] == "@171;"


def run(folder):
    preflight(folder)
    pages = (
        first(folder),
        guide(),
        print_card(KEYS["item"]),
        print_card(KEYS["habent"]),
        five(folder),
        limits(folder),
        table(folder),
        discs(folder, KEYS["item"]),
        discs(folder, KEYS["habent"]),
        base(),
    )
    assert len(pages) == COUNT
    with PdfPages(
        folder / "dva-klice.pdf", metadata={"Title": "Jeden řádek, dva klíče", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for page in pages:
            pdf.savefig(page.fig)
    print("Both sets of discs verified against 9248 options. Wrote ten sheets.")


if __name__ == "__main__":
    run(output(__doc__))
