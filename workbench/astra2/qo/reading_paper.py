"""Illustrate the literal reading tests on f108v and f77v."""

from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from common import output
from common import sources
from audit_paper import DARK
from audit_paper import TEAL
from audit_paper import CREAM
from triple_paper import footer
from triple_paper import window
from anchor_spokes import splits
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

A = "latin_kempis_imitatio_christi"
SONG = "qokeedy"
FIRST = (803, 2327, 1514, 2432)
SECOND = (941, 2444, 1720, 2551)
LAST = (1920, 1931, 2406, 2042)


def title(n, section, name):
    p = Sheet()
    p.text(14, 11, "F57V    /    CO MUSÍ ČTENÁŘ POZNAT", 8, TEAL, bold=True)
    p.text(196, 11, f"{section}     /     {n} ZE 3", 8, GRAY, align="right", bold=True)
    p.bar(14, 16, 196, 16)
    p.text(14, 29, name, 22.7, INK, SERIF, True)
    return p


def strip(p, y, words, plain, widths, danger=None):
    x = 14
    for i, (word, txt, w) in enumerate(zip(words.split(), plain.split(), widths, strict=True)):
        fill = PALE if i == danger else LIGHT if i % 2 == 0 else CREAM
        color = RUST if i == danger else TEAL
        p.rect(x, y, w - 0.65, 17.1, fill)
        p.text(x + w / 2, y + 5, word, 10.6, INK, MONO, True, "center")
        p.text(x + w / 2, y + 12.1, txt, 10.7, color, MONO, True, "center")
        x += w
    assert x == 196


def first():
    p = title(1, "JEDNA LÁKAVÁ SHODA", "Čtyři písmena na tři tahy")
    p.lines(
        14,
        41,
        [
            "Zkus číst opakovaná slova na f108v podle latinské modlitby Tomáše Kempenského.",
            "Vezmi vždy jedno písmeno předlohy a z kola opiš aspoň jeden znak. Vstupní p se čte jako f.",
        ],
        5.05,
        9.45,
    )
    p.text(14, 56, "f108v.38    /    slova 2–5", 9.6, TEAL, MONO, True)
    p.text(196, 56, "super omnem gloriam et honorem", 10, GRAY, SERIF, align="right")
    window(p, "f108v", FIRST, 14, 60, 182)
    strip(p, 89, "qokeedy qokeedy chey qokeedy", "suferom nem glor iame", (50, 49, 32, 51), 2)
    p.lines(
        14,
        113,
        [
            "Nahoře je přepis, dole zkušební vstup. Rozděl si latinu podle zvolených tahů. Slovo",
            "omnem se rozpadne na om a nem. Z konce gloriam a začátku et dostaneš iame.",
        ],
        5.05,
        9.55,
    )
    p.text(14, 130, "f108v.40    /    slova 3–6", 9.6, TEAL, MONO, True)
    p.text(196, 130, "… dignitatem super omnem scientiam", 10, GRAY, SERIF, align="right")
    window(p, "f108v", SECOND, 14, 134, 182)
    strip(p, 161, "qokeedy qokeedy qokeedy qotey", "tem suferom nem sc…", (47, 46, 46, 43))
    p.lines(
        14,
        185,
        [
            "Tady před stejnou dvojicí stojí třetí qokeedy. Vychází na poslední tři písmena",
            "dignitatem. I přes jinou polohu v řádku se pod dvojici zase vejde celé super omnem.",
        ],
        5.05,
        9.55,
    )
    p.text(14, 204, "Teď zkus na prvním řádku napsat glor.", 13.5, INK, SERIF, True)
    for x, marks, ink, bg in ((14, ("g", "l", "o", "r"), RUST, PALE), (114, ("ch", "e", "y"), TEAL, LIGHT)):
        w = 82 / len(marks)
        for j, c in enumerate(marks):
            p.rect(x + j * w, 212, w - 0.75, 16, bg)
            p.text(x + (j + 0.5) * w, 220, c, 15, ink, MONO, True, "center")
    p.text(105, 220, "→", 14, GRAY, align="center")
    p.lines(
        14,
        237,
        [
            "Na kole je ch jeden znak. Čtyři možná dělení jsou chey, che | y, ch | ey a ch | e | y.",
            "Ani poslední nedá čtyři tahy. Stejná čtyři písmena tu vyjdou při všech 30 umístěních",
            "téhle trojice čtení v knize. Rozpor zůstane, i když čtenář uvidí celé slovo najednou.",
        ],
        5.05,
        9.5,
    )
    p.text(14, 257, "Shoda s latinou končí už na slově mezi opakováními.", 10.45, RUST, bold=True)
    footer(
        p,
        "Beinecke MS 408, f108v.38 a .40. ZL a IT se na obou ukázkách shodují.",
        "De imitatione Christi, zjednodušená abeceda latin17, od pozice 107 824. Mezery jsem přidala pro srovnání.",
    )
    return p


def second():
    p = title(2, "CELÝ ODSTAVEC", "Proč hledat právě tři čtení")
    p.lines(
        14,
        41,
        [
            "Na f108v v řádcích 34 až 52 je sedmnáct celých qokeedy. Kolo má jediné q, v nápisu",
            "qokar. Na první tah si z něj můžeš vzít q, qo nebo qok. Za k už potřebuješ e.",
        ],
        5.05,
        9.5,
    )
    p.rect(14, 54, 182, 7.5, DARK)
    cols = (17, 53, 92, 159)
    for x, s in zip(cols, ("První tah", "Zbývá", "Tahy pro zbytek slova", "Vstup po tahu")):
        p.text(x, 57.8, s, 8.2, "white", bold=True)
    for i, parts in enumerate(
        (
            ("q", "okeedy", "o | k | e | e | d | y", "uferom"),
            ("qo", "keedy", "kee | dy", "em"),
            ("qok", "eedy", "e | e | dy", "ame"),
        )
    ):
        y = 67 + 10.6 * i
        p.rect(14, y - 5.3, 182, 10.6, LIGHT if i % 2 == 0 else CREAM)
        for j, (x, s) in enumerate(zip(cols, parts)):
            p.text(x, y, s, 10, TEAL if j in (0, 3) else INK, MONO, j in (0, 3))
    p.lines(
        14,
        102,
        [
            "Předpokládej, že po každém q skončíš ve stejném nastavení. Totéž platí zvlášť pro qo",
            "a pro qok. Víš tedy, odkud čteš zbytek slova. Až ho uvidíš příště ze stejné polohy,",
            "musíš dostat stejná písmena. Na první tah přitom může pokaždé připadnout jiné písmeno.",
        ],
        5.05,
        9.45,
    )
    p.text(14, 125, "Jedna malá kontrola tužkou", 13.4, INK, SERIF, True)
    p.lines(
        14,
        135,
        [
            "Na řádku 40 máš tem a nem. V obou případech dočteš em stejnými tahy kee a dy.",
            "Dál je v rukopisu q. Pokud v té poloze existuje jediný tah pro q, musíš v předloze",
            "pokaždé vidět stejné písmeno. V latině opravdu dostaneš dvakrát s.",
        ],
        5.05,
        9.45,
    )
    for j, (begin, rest, label) in enumerate((("t", "uper", "super"), ("n", "cientiam", "scientiam"))):
        x = 14 + j * 93
        p.rect(x, 153, 89, 13, LIGHT if not j else CREAM)
        p.text(x + 6, 159.5, begin + "em", 11.6, INK, MONO, True)
        p.text(x + 20, 159.5, "s", 11.6, RUST, MONO, True)
        p.text(x + 23, 159.5, rest, 11.6, INK, MONO)
        p.text(x + 84, 159.5, label, 8.8, GRAY, SERIF, align="right")
    p.text(14, 178, "Kolik knih zůstane", 13.4, INK, SERIF, True)
    for i, (n, txt) in enumerate(
        (
            ("43", "Latinské a italské předlohy, libovolný souvislý úryvek v každé z nich."),
            ("13", "Sedmnáct slov v pořadí, tři čtení ze společné polohy, stejný vstup pro další q."),
            ("6", "Po stejném dočtení si vstup a první znak nesmějí odporovat. Zbývá 20 trojic."),
            ("0", "Mezi slova se musí vejít aspoň nejkratší možné tahy pro ostatní text."),
        )
    ):
        y = 189 + 10 * i
        p.rect(14, y - 4.5, 14, 9, PALE if i == 3 else LIGHT)
        p.text(21, y, n, 11.3, RUST if i == 3 else TEAL, MONO, True, "center")
        p.text(32, y, txt, 9.0)
    p.lines(
        14,
        232,
        [
            "Každý řádek smí začít v jiné poloze. Vstup dál běží v pořadí. Každému mezilehlému",
            "slovu, které z kola vůbec nejde napsat, jsem dovolila jediný tah. Nulu dostanu i při",
            "třech polohách, po jedné pro každý řez. Pokud dovolím víc poloh pro stejný řez,",
            "projdou tímto testem čtyři knihy. Aspoň dvě čtení vyžadují řez qo | kee | dy.",
        ],
        5.05,
        9.45,
    )
    footer(
        p,
        "Podmínkou je jedno písmeno na neprázdný tah, žádné přechody přes mezeru a čitelnost na konci slova.",
        "Čísla počítají knihy. Každá může mít vlastní klíč. Vlastní předloha rukopisu v této sadě vůbec být nemusí.",
    )
    return p


def third(best):
    p = title(3, "PAPÍROVÝ KLÍČ", "Co je těsně před q a za ním")
    p.lines(
        14,
        41,
        [
            "Teď zkus konkrétní kolo z listů Tři délky jednoho tahu. Na f78r jsem ho přizpůsobila",
            "jinému místu u Kempenského, audit servus tuus servus tuus. Zkusíme udržet jedenáct",
            "už určených posunů. Zbylých šest písmen smíš doplnit kterýmkoli ze 720 způsobů.",
        ],
        5,
        9.5,
    )
    p.text(14, 64, "Před q     /     jedno písmeno si vynutí návrat", 13.4, INK, SERIF, True)
    p.lines(
        14,
        74,
        [
            "Po povinném tahu pro k je velké kolo na 18. Malé vrať na 6. Máš teď napsat latinské e.",
            "Jeho čtyři kopie dávají tyto možnosti. Naše karta přikazuje vzít 53, kdykoli to jde.",
        ],
        5,
        9.45,
    )
    p.text(14, 90.4, "Malý kotouč", 9.6, GRAY, bold=True)
    p.text(14, 98.4, "Velký kotouč", 9.6, GRAY, bold=True)
    for i, (a, b) in enumerate(((7, 19), (24, 36), (41, 53), (58, 2))):
        x = 55 + i * 35.4
        p.rect(x, 86, 34.8, 16.9, TEAL if b == 53 else LIGHT)
        for j, c in enumerate((a, b)):
            p.text(x + 17.4, 90.4 + j * 8, c, 11.3, "white" if b == 53 else INK, MONO, True, "center")
    p.text(14, 112, "f77v.25    /    slova 7 a 8", 9.4, TEAL, MONO, True)
    window(p, "f77v", LAST, 14, 117, 82)
    p.text(55, 141, "sheedy   qokeedy", 10.35, INK, MONO, True, "center")
    p.lines(
        102,
        113,
        [
            "Na f77r a f77v je dohromady 215 q.",
            "U 170. q už zbývá jako vstup jen e.",
            "Na 53 se s ním dostaneš jen po tahu",
            "k, ke, ked nebo kedam. Je tu sheedy.",
            "Každá strana zvlášť projde, když můžu",
            "znovu zvolit začátek i místo v knize.",
        ],
        5.05,
        9.2,
    )
    p.bar(14, 151, 196, 151)
    p.text(14, 162, "Za q     /     čtenář položí prst za první tah", 13.4, INK, SERIF, True)
    p.lines(
        14,
        172,
        [
            "V qokeedy máš před sebou jeden ze tří zbytků. Na této kartě se po každém z těchto",
            "začátků vracíš na velkou 53 a malou 6. Další vstupní písmeno tedy přečteš takhle.",
        ],
        5,
        9.5,
    )
    for i, (a, b) in enumerate((("q | okeedy", "o  →  i"), ("qo | keedy", "k  →  u"), ("qok | eedy", "e  →  h"))):
        x = 14 + i * 60.8
        p.rect(x, 184, 60, 17, LIGHT if i != 1 else CREAM)
        p.text(x + 30, 189, a, 10.5, INK, MONO, True, "center")
        p.text(x + 30, 196, b, 10.6, TEAL, MONO, True, "center")
    p.lines(
        14,
        210,
        [
            "Na celé f108v je 28 qokeedy. Nechám tě vybrat libovolnou trojici písmen. V každém",
            "úryvku předlohy si označím všechna q podle pořadí. U těchto 28 si vypíšu vždy právě",
            "jedno písmeno za prvním tahem. I nejlepší možnost potřebuje pět různých písmen.",
        ],
        5,
        9.45,
    )
    p.rect(14, 227, 182, 14, PALE)
    for j, c in enumerate(best):
        p.text(20 + j * 6.28, 234, c, 12.9, RUST if c in "um" else INK, MONO, True, "center")
    p.text(14, 248, "10× i      7× e      5× t      4× u      2× m", 10.1, INK, MONO, True)
    p.text(196, 248, "159 724 800 umístění", 9.25, GRAY, align="right")
    p.text(14, 257, "Ani nový začátek na této stránce souvislé čtení tímto klíčem nezachrání.", 9.95, RUST, bold=True)
    footer(
        p,
        "Beinecke MS 408, f77r–v a f108v. Jediný nejistý znak na f108v lze zkusit i jako další q. Minimum zůstane pět.",
        "Volný začátek na každém řádku spolu s volbou nového úryvku na každý řádek druhou kontrolou projde.",
    )
    return p


def confirm(directory):
    def rows(name):
        return read_tsv(directory / (name + ".tsv"))

    for reading in ("zl", "it"):
        for page, line, start, text in (
            ("f108v", 38, 2, "qokeedy qokeedy chey qokeedy"),
            ("f108v", 40, 3, "qokeedy qokeedy qokeedy qotey"),
            ("f77v", 25, 7, "sheedy qokeedy"),
        ):
            seq = [t.written for t in sources.page(page, reading=reading).words() if t.locus == f"{page}.{line}"]
            assert seq[start - 1 : start - 1 + len(text.split())] == text.split()
    assert [v for v in splits(SONG) if len(v) == 3] == [("qo", "kee", "dy")]
    table = rows("bodies_books")
    assert len(table) == 43
    assert [sum(int(r[m]) > 0 for r in table) for m in ("words", "strict_words", "strict_slice")] == [13, 6, 0]
    assert sum(int(r["strict_words"]) for r in table) == 20
    chosen = next(r for r in rows("bodies_delay") if r["book"] == A)
    assert (chosen["group"], chosen["paths"], chosen["chey"]) == ("ame em uferom", "30", "0")
    src = "".join(r["letters"] for r in rows("bodies_kempis"))
    assert src.startswith("suferomnemgloriamet") and src.endswith("temsuferomnemscientiam")
    trials = {(r["test"], r["limits"], int(r["policy"])): int(r["books"]) for r in rows("routes_summary")}
    assert [trials[m, "slice", 3] for m in ("per_cut", "any", "short_at_most_1", "two_routes")] == [0, 4, 0, 0]
    found = {r["name"]: r for r in rows("followers")}
    exact = found["common_exact"]
    assert (exact["sites"], exact["value"], exact["attempts"]) == ("28", "5", "159724800")
    assert exact["trace"] == "tietiiiiiiuteeimimeetiueuute" and found["common_plus_exact"]["value"] == "5"
    assert (found["edge_77"]["sites"], found["edge_77"]["value"]) == ("215", "169")
    assert len(rows("followers_lines")) == 37
    for name in ("zl", "it"):
        line = next(
            r for r in rows("edge_order") if r["reading"] == name and r["edge"] == "picture" and r["page"] == "f77r"
        )
        assert (line["visible"], line["fail"], line["slot"]) == ("169", "f77v.25", "8")
    return exact["trace"]


def run(directory):
    trace = confirm(directory)
    with PdfPages(
        directory / "co-musi-cist.pdf",
        metadata={"Title": "Co musí čtenář poznat", "CreationDate": None, "ModDate": None},
    ) as pdf:
        for page in (first(), second(), third(trace)):
            pdf.savefig(page.fig)
    print("ZL and IT, the three diagrams and result tables checked.")


if __name__ == "__main__":
    run(output(__doc__))
