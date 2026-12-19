"""
Printable comparison of the input-driven I585 start and the four-position source check.
"""

from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from ad_paper import sub
from common import output
from ad_paper import prose
from line40_paper import A
from line40_paper import B
from word_start import ROW
from start_edges import SIX
from word_start import ENDS
from audit_paper import DARK
from audit_paper import TEAL
from wolf_paper import table
from word_start import TABLE
from audit_paper import CREAM
from start_edges import CZECH
from word_start import MARGINS
from word_start import opening
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 5
PLAIN = MARGINS.apply(ROW, True, CZECH)
CIRCLE = "ucad-iorse-bnmlft"
STEPS = {"dy": -6, "y": -2, "q": -5, "oke": 6, "ot": 0, "e": 1}
READING = "umfonatursubascellareddi"


def page(n, section, title):
    p = Sheet()
    p.text(14, 11, "F57V   /   ČTYŘI ŠIPKY", 8, TEAL, bold=True)
    p.text(196, 11, f"{section}     /     {n} Z {SIZE}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    p.text(14, 29, title, 21.5, INK, SERIF, True)
    return p


def block(p, y, headline, lines, red=False):
    p.rect(14, y, 182, 12.5 + 5 * len(lines), PALE if red else LIGHT)
    p.text(18, y + 5.9, headline, 10.05, RUST if red else TEAL, bold=True)
    p.lines(18, y + 12.4, lines, 5, 9.25)


def first():
    p = page(1, "NÁVOD", "Kterou šipkou začít")
    prose(
        p,
        41,
        "Máš jedno písmeno předlohy a čtyři možnosti, co za ně napsat. Uvnitř slova střídej",
        "šipky 1, 2, 3, 4 pořád dokola. Na začátku slova se podívej na jeho první písmeno.",
    )
    block(
        p,
        54,
        "Na začátku řádku použij čtyřku.",
        [
            "Další slova začínej trojkou. Jen na krajích abecedy udělej krok stranou.",
            "Pro první políčko použij dvojku, pro poslední čtyřku. Mezery opisuj.",
        ],
    )
    cols = (23, 43, 69, 92, 115, 138, 171)
    labels = ("Číslo", "Vstup", "1", "2", "3", "4", "Po mezeře")
    p.rect(14, 82, 182, 8, DARK)
    for x, label in zip(cols, labels, strict=True):
        p.text(x, 86, label, 8.35, "white", bold=True, align="center")
    initial = opening(ENDS)
    for i, c in enumerate(CZECH):
        v = 90 + i * 7.15
        edge = i in (0, 16)
        p.rect(14, v, 182, 7.15, PALE if edge else CREAM if i % 2 == 0 else "white")
        p.text(cols[0], v + 3.575, i + 1, 9.2, GRAY, MONO, align="center")
        p.text(cols[1], v + 3.575, c, 11, INK, MONO, True, "center")
        for j, row in enumerate(TABLE):
            picked = ENDS[i] == j + 1
            color = RUST if edge and picked else TEAL if picked else INK
            p.text(cols[2 + j], v + 3.575, row[i], 10, color, MONO, picked, "center")
        p.text(cols[-1], v + 3.575, f"{ENDS[i]}   {initial[i]}", 10, RUST if edge else TEAL, MONO, True, "center")
    p.bar(14, 211.6, 196, 211.6)
    p.bar(150, 90, 150, 211.6)
    sub(p, 221, "Čti stejnou tabulkou")
    prose(
        p,
        231,
        "Na začátku řádku hledej ve sloupci 4. Po mezeře hledej v posledním sloupci.",
        "Číslo před značkou říká, kterou šipku jsi právě použil. Vlevo na stejném řádku",
        "najdeš písmeno. Uvnitř slova přejdi vždy na další šipku. Po čtyřce přijde jednička.",
        "V každém sloupci poznáš konec značky jednoznačně.",
    )
    p.text(14, 257, "Zkus po mezeře tati. Dvojka dá q, trojka oke, čtyřka e a jednička dy.", 9.8, TEAL, bold=True)
    footer(
        p,
        "Pokus na f108v.40. Čtyři sloupce pocházejí z pokusu druhé Astry I585 pro úhel 107,9°. Pravidlo začátku je nové.",
        "Písmena ve sloupci Vstup jsem si zvolila pro ukázku. Na f57v jsou na krajích této řady znaky o a 172.",
    )
    return p


def second():
    p = page(2, "CELÝ ŘÁDEK", "Deset slov bez nápovědy")
    prose(
        p,
        41,
        "Druhá Astra uměla zapsat tenhle řádek, když před druhým, třetím a devátým slovem",
        "přehodila šipku. Podívej se, jak tatáž místa vyjdou z pravidla na prvním listu.",
    )
    for i, rect, y in ((0, A, 55), (5, B, 91)):
        window(p, "f108v", rect, 14, y, 182)
        widths = (29, 30, 42, 39, 42) if i == 0 else (31, 39, 40, 31, 41)
        offset = 14
        for w, width in zip(ROW.split()[i : i + 5], widths, strict=True):
            p.text(offset + width / 2, y + (27 if i == 0 else 24), w, 10.1, TEAL, MONO, True, "center")
            offset += width
    pieces = []
    for i, (plain, w) in enumerate(zip(PLAIN.split(), ROW.split(), strict=True)):
        events = list(MARGINS.events(plain, i == 0, False, CZECH))
        pieces.append(
            (i + 1, plain, " ".join(str(a) for c, a, x, m in events), " · ".join(m for c, a, x, m in events), w)
        )
    table(p, 124, (22, 44, 77, 122, 173), ("Slovo", "Vstup", "Šipky", "Tahy pera", "Zápis"), pieces, 7.5, (2, 3, 9))
    block(
        p,
        214,
        "Proč jsem zvolila t, a, i a o",
        [
            "Stačila čtyři písmena a prostředních šest slov můžeš číst jako „tati tati tati toto tato tato“.",
            "Se stejnou volností vznikají i přesvědčivější úryvky. Co se stane hned vedle nich?",
        ],
        True,
    )
    prose(
        p,
        246,
        "I kdyby pro začátek všech slov včetně prvního platilo stejné pravidlo, vyhovělo by",
        "140 622 různých tabulek. Zkusila jsem návod z listu 1 na dalších 1 120 celých řádcích",
        "ve shodě ZL a IT. Nepřečetla jsem jím ani jeden.",
    )
    footer(
        p,
        "Beinecke MS 408, f108v.40, slova 1–5 a 6–10. Zeleně jsou tři místa, kde bylo nutné změnit pořadí šipek.",
        "Mimo f57v, f66r a f108v beru řádky s jistými slovy i předěly. Na prvním slově řádku držím šipku 4.",
    )
    return p


def third():
    p = page(3, "PŘEDLOHA", "Třikrát vale a co dál")
    prose(
        p,
        41,
        "Když si držíš stále tutéž abecedu, musíš při třech qokeedy napsat třikrát stejná",
        "čtyři písmena. První se vždy opakuje na třetím místě. Dovolila jsem každé šipce",
        "vlastní abecedu. Teď se mohou první a třetí písmeno lišit.",
    )
    for j, w in enumerate(ROW.split()[2:8]):
        x = 14 + j * (182 / 6)
        p.rect(x, 63, 29.3, 25, LIGHT if j < 3 else PALE if j == 3 else CREAM)
        p.text(x + 14.65, 68, w, 9.8, INK, MONO, True, "center")
        p.text(x + 14.65, 75, "2 3 4 1", 9.15, GRAY, MONO, False, "center")
        slots = in_row(j)
        p.text(x + 14.65, 82, " ".join(map(str, slots)), 9.5, RUST if j == 3 else TEAL, MONO, True, "center")
    prose(
        p,
        97,
        "Uprostřed vidíš šipky, dole čísla vstupů. Všech jedenáct průchodů deseti slovy",
        "se třemi přepnutími má přesně těchto 24 tahů. To platí i při volbě délky opisu",
        "a při přepnutí uvnitř slova. Čtvrté slovo začíná stejně a na třetím místě má opět",
        "šipku 4 s políčkem 1. Musí tam být stejné písmeno jako na třetím místě na začátku.",
    )
    sub(p, 126, "Co jsem našla v 61 knihách")
    prose(
        p,
        136,
        "Po sjednocení pravopisu na 17 písmen vyšlo sedm možných začátků. Čtyři odpadnou",
        "na třináctém písmenu. Zbylé tři vidíš v tabulce. Ve všech třech selže patnácté.",
    )
    table(
        p,
        150,
        (39, 82, 123, 155, 182),
        ("Kniha", "Třikrát", "Pokračuje", "Potřebuji", "Je tam"),
        (
            ("Jacopone", "eual", "eas", "a", "s"),
            ("Sidrach", "iiiu", "irg", "i", "g"),
            ("Sacchetti", "eiat", "esi", "a", "i"),
        ),
        9,
        (1, 3),
    )
    sub(p, 197, "Proč zrovna eual")
    prose(
        p,
        207,
        "Jacopone má „amore vale vale vale ascende“. Vezmi poslední e z amore. V něm",
        "počítej v jako u. Zkus na chvíli vynechat mezery.",
    )
    p.rect(14, 221, 182, 17, PALE)
    p.text(105, 229.5, "… amor  eual  eual  eual  eas  cende …", 13.5, RUST, MONO, True, "center")
    prose(
        p,
        247,
        "Co když ale políčko neurčuje písmeno přímo? Může přece říkat, o kolik máš posunout",
        "kamínek, který ti ukazuje poslední písmeno. To si můžeš vyzkoušet na dalším listu.",
    )
    footer(
        p,
        "I585, prvních 24 vstupů od třetího slova. ZL i IT. Při každém návratu ke stejnému kontaktu beru tutéž délku.",
        "Tři sbírky obsahují 25 latinských a 36 italských textů, celkem 9 757 203 písmen. Přes konce knih nepřecházím.",
    )
    return p


def in_row(j):
    events = MARGINS.events(PLAIN.split()[j + 2], False, False, CZECH)
    return [x for c, p, x, m in events]


def moves():
    square = list("nirl")
    records = []
    for i, w in enumerate(ROW.split()[2:8]):
        result = []
        for c, p, x, mark in MARGINS.events(w, False, True, CZECH):
            stop = (CIRCLE.index(square[p - 1]) + STEPS[mark]) % 17
            assert CIRCLE[stop] != "-"
            square[p - 1] = CIRCLE[stop]
            result.append(square[p - 1])
        records.append((w, *result, "".join(result)))
    assert "".join(r[-1] for r in records) == READING
    return records


def fourth():
    p = page(4, "JINÝ ZPŮSOB ČTENÍ", "Čtyři kamínky a kus latiny")
    prose(
        p,
        41,
        "Odlož písmena z prvního listu. Teď si každá ze čtyř šipek pamatuje svoje poslední",
        "písmeno. Na tmavá políčka polož čtyři kamínky. Když dojdeš za konec proužku,",
        "pokračuj na druhém konci. Prázdná políčka se počítají.",
    )
    for j, c in enumerate("nirl"):
        y = 63 + 11.5 * j
        p.text(19, y + 5.25, j + 1, 11, INK, MONO, True, "center")
        for i, k in enumerate(CIRCLE):
            x = 25 + i * 10.1
            color = TEAL if c == k else LIGHT if i % 2 else CREAM
            p.rect(x, y, 9.7, 10.4, color)
            p.text(x + 4.85, y + 5.2, k if k != "-" else "·", 11.4, "white" if c == k else INK, MONO, c == k, "center")
    p.text(14, 117, "Pro každé slovo pohni postupně kamínky 2, 3, 4 a 1. Zapisuj, kam došly.", 9.7, TEAL, bold=True)
    for i, (piece, pos, step) in enumerate(
        (("q", 2, "−5"), ("oke", 3, "+6"), ("ot", 3, "0"), ("e", 4, "+1"), ("dy", 1, "−6"), ("y", 1, "−2"))
    ):
        x = 14 + i * 182 / 6
        p.rect(x, 124, 29.3, 18, LIGHT if i in (0, 3) else CREAM)
        p.text(x + 14.65, 129.4, piece, 11.3, TEAL, MONO, True, "center")
        p.text(x + 14.65, 136.5, f"{pos}  {step}", 10.6, INK, MONO, True, "center")
    prose(
        p,
        151,
        "Při q tedy posuň druhý kamínek o pět míst doleva z i na u. Při oke posuň třetí",
        "o šest doprava z r na m. Při e se čtvrtý pohne z l na f. Při dy jde první z n na o.",
    )
    table(p, 165, (36, 69, 93, 117, 141, 174), ("Slovo", "2", "3", "4", "1", "Výsledek"), moves(), 8, (1, 4))
    block(
        p,
        229,
        "Zkus tomu vrátit mezery a původní pravopis.",
        [
            "… folium un[um ponatur sub ascella reddi]t invisibilem …",
            "Do hranatých závorek se šest slov vejde přesně. Písmeno p se při převodu mění na f.",
        ],
    )
    footer(
        p,
        "Michael Scot, Liber introductorius, od písmene 242 857 po převodu, počítáno od nuly. Znaménko plus vede doprava.",
        "Úsek i polohy jsem vybrala po prohledání knih. Tady se předloha může dělit jinde než zápis. Všechny tahy jsou zadané.",
    )
    return p


def fifth():
    p = page(5, "KONTROLA", "Dva kamínky chtějí na i")
    prose(
        p,
        41,
        "I když své čtyři kamínky udržíš přes všech šest slov, celým řádkem takhle neprojdeš.",
        "Co když je při každém vybočení z pořadí nově rozestavíš? Pro úryvek o listu",
        "zůstanou dvě možnosti. V obou musíš přepnout uprostřed devátého slova otedy.",
    )
    p.rect(14, 64, 182, 17, PALE)
    p.text(105, 72.5, "ot  |  e  dy                 ot  e  |  dy", 13.5, RUST, MONO, True, "center")
    sub(p, 93, "Kde musí kamínky stát po přepnutí")
    prose(
        p,
        103,
        "První dvě přepnutí přijdou před sheeal a před první qokeedy. Porovnej druhé a třetí",
        "rozestavení. Na dvou proužcích známe stejný první tah v obou případech.",
    )
    table(
        p,
        117,
        (40, 82, 123, 167),
        ("Kamínek", "První tah", "Před šesticí", "Uvnitř otedy"),
        (("2", "q", "i → u", "i → u"), ("1", "dy", "n → o", "c → n")),
        10,
        (1,),
    )
    prose(
        p,
        157,
        "Pro q musí zůstat druhý kamínek na i. První se přitom musí přesunout z n na c.",
        "Pootočit vším najednou tedy nejde. Nepomůže ani proházet kamínky z listu 4.",
    )
    for i, (name, values) in enumerate((("Před šesticí", "n i r l"), ("Uvnitř otedy", "c i i ?"))):
        x = 14 + i * 92
        p.rect(x, 174, 90, 25, LIGHT if i == 0 else PALE)
        p.text(x + 45, 180, name, 9.5, GRAY, bold=True, align="center")
        p.text(x + 45, 191, values, 16, TEAL if i == 0 else RUST, MONO, True, "center")
    prose(
        p,
        208,
        "Z rozdílných čtyř míst se dvě musí sejít. Čtvrté místo už na tom nic nezmění.",
        "Zkusila jsem i pohyb z koncových poloh. Jedno společné pootočení opět nestačí.",
    )
    block(
        p,
        224,
        "Jak moc můžeš latině věřit",
        [
            "V 61 knihách vyšly dva úryvky na šest slov. Po zamíchání písmen také dva. S volnými",
            "návraty přežily na celém řádku dvě cesty v knihách a pět v zamíchaných textech.",
            "Nevíme, podle čeho by měl čtenář zrovna uprostřed otedy kamínky přestavit.",
        ],
        True,
    )
    footer(
        p,
        "Druhá shoda je u slov et claudit non valentem suggere. Obě shody potřebují pro šipky 1 a 3 rozdílnou délku kroku.",
        "Když si držíš jen poslední písmeno nebo dvě střídavě, nepřežije už ani šestice. Závěr platí pro tento způsob pohybu.",
    )
    return p


def confirm(folder):
    assert PLAIN == "fl uas tati tati tati toto tato tato oti toll" and SIX in PLAIN
    assert MARGINS.apply(PLAIN, False, CZECH) == ROW

    def load(name):
        return list(read_tsv(folder / (name + ".tsv")))

    assert [r["copy"] for r in load("start_trace")] == [
        m for j, w in enumerate(PLAIN.split()) for c, a, x, m in MARGINS.events(w, j == 0, labels=CZECH)
    ]
    assert {int(r["count"]) for r in load("start_cost") if r["goal"] == "each"} == {140622}
    assert [
        r["total"]
        for r in load("start_lines")
        if r["sample"] == "agreement" and r["key"] == "ends" and r["success"] == "0"
    ] == ["1120"]
    assert sum(int(r["letters"]) for r in load("pointer_books") if r["sample"] == "ordered") == 9757203
    assert len({r["core"] for r in load("pointer_paths")}) == 1
    assert sum(r["policy"] == "any" and r["table"] == "free" for r in load("pointer_paths")) == 11
    examples = load("pointer_matches")
    assert len(examples) == 7 and [r["actual"] for r in examples if r["separate"] == "14"] == list("sgi")
    assert sum(r["sample"] == "ordered" for r in load("pointer_delta_examples")) == 2
    assert any(r["body"] == READING and r["circle"] == CIRCLE for r in load("pointer_four"))
    assert [
        sum(r["full"] == "1" and r["sample"] == k for r in load("pointer_four_edges")) for k in ("ordered", "shuffled")
    ] == [2, 5]
    assert all(r["rotations"] == r["reflections"] == "0" for r in load("pointer_rigid"))
    assert all(
        r["delta"] == v
        for r in load("pointer_reset")
        for j, v in ((1, "6"), (2, "0"), (3, "15"))
        if int(r["pointer"]) == j
    )


def run(folder):
    confirm(folder)
    with PdfPages(
        folder / "ctyri-sipky.pdf", metadata={"Title": "Kterou šipkou začít", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for builder in (first, second, third, fourth, fifth):
            pdf.savefig(builder().fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
