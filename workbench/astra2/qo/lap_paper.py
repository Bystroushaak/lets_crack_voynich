"""
Two manuscript spellings, one setting. A paper experiment and its limits.
"""

from paper import INK
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from ad_paper import sub
from one_home import use
from one_lap import walk
from common import output
from one_echo import read
from one_lap import CASES
from ad_paper import prose
from one_paper import disc
from one_echo import encode
from one_home import LABELS
from audit_paper import TEAL
from folio_paper import rows
from wolf_paper import table
from one_home import COMMANDS
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 8


def page(n, kind, title):
    return heading("F116R    /    F81R    /    JEDEN NÁVRAT", n, SIZE, kind, title)


def start():
    p = page(1, "DVA ZÁPISY", "Kam se ztratila otáčka?")
    prose(
        p,
        42,
        "Počítej čárky v posledním slově. Co kdyby dain a daiin byly dva způsoby, jak",
        "zapsat stejné slovo? Stačila by písaři k rozhodnutí poloha kolečka?",
    )
    for x, leaf, loc, box, txt, tone in [
        (14, "f116r", "f116r.16", (1274, 1027, 1599, 1110), "qotey  dain", TEAL),
        (107, "f81r", "f81r.22", (800, 2034, 1217, 2123), "qol  ol  daiin", RUST),
    ]:
        p.text(x, 59, loc, 9.3, tone, MONO, True)
        window(p, leaf, box, x, 64, 89)
        p.text(x + 44.5, 94, txt, 13, INK, MONO, True, "center")
    prose(
        p,
        108,
        "Na obou cestách vezmi nejdřív q. Pod šipkou teď stojí 11. Čtyři další běžné tahy",
        "tě v obou případech dovedou na 33. Na mezeře s kolečkem nehýbej.",
    )
    table(
        p,
        123,
        (34, 66, 92, 118, 144, 177),
        ("Řádek", "Po q", "1. tah", "2. tah", "3. tah", "4. tah"),
        [("f116r.16", 11, "o  61", "t  23", "e  58", "y  33"), ("f81r.22", 11, "o  61", "l  56", "o  38", "l  33")],
        10,
        (1,),
    )
    sub(p, 166, "Co má písař napsat teď?")
    prose(
        p,
        177,
        "V předloze má v obou případech uo. První písmeno u dá d. Kolečko dojede na 61.",
        "Zbývá o. Na horním řádku by měl napsat ain. Na dolním aiin. Kolečko vypadá",
        "v obou chvílích stejně. Dokonce i další slovo v rukopisu v obou případech začíná o.",
    )
    block(
        p,
        199,
        "Kde může být rozdíl",
        [
            "Třeba má písař už v předloze dvě různá slova. Nebo se může rozhodnout podle",
            "toho, co právě dopsal. Anebo smí čárku přidat podle libosti a čtenář ji přehlédne.",
            "Samotná poloha spolu s celým uo mu tady jediný správný zápis neurčí.",
        ],
        True,
    )
    prose(
        p,
        244,
        "Černá písmena jsem zvolila pro zkoušku. Stejná místa můžeš pojmenovat jinak.",
        "Kolo vystřihni na straně 2. Na straně 8 si vyzkoušej tři slova z latinského textu.",
    )
    footer(
        p,
        "Snímky MS 408. Čtení úseků souhlasí v ZL a IT. Na f81r je v ZL nejistá mezera až za dalším ol.",
        "Jedna zkušební sestava se 68 místy, 17 písmeny a společným návratem na 11. Tímto klíčem rukopis přečíst nejde.",
    )
    return p


def finger():
    p = page(3, "PŘEDLOHA A RUKA", "Napiš dvakrát uo")
    prose(
        p,
        42,
        "Na začátku prvního slova nastav pod šipku 2. Vezmi jeden z těchto dvou vstupů.",
        "Čti písmena po jednom. Poslední o prozatím nech stranou.",
    )
    for x, source, ink, color, fill in [
        (14, "atrla  uo", "qotey  d…", TEAL, LIGHT),
        (107, "ats  ts  uo", "qol  ol  d…", RUST, PALE),
    ]:
        p.rect(x, 57, 89, 29, fill)
        p.text(x + 44.5, 66, source, 14.4, INK, MONO, True, "center")
        p.text(x + 44.5, 78, ink, 12, color, MONO, True, "center")
    sub(p, 99, "První písmeno se shoduje s písmenem pod šipkou")
    prose(
        p,
        110,
        "Na začátku slova porovnej první písmeno předlohy s černým písmenem nahoře.",
        "Když jsou stejná, vezmi z qok tolik znaků, kolik říká červená číslice. Teď je to q.",
        "Přilož prst na podložku vedle šipky a přivez k němu jedenáctku. Prst pusť.",
    )
    sub(p, 138, "Při neshodě a u každého dalšího písmene")
    prose(
        p,
        149,
        "Najdi na kole jedinou kopii písmene se zelenou značkou. Opiš značku. Prst přilož",
        "na papír hned vedle tohoto políčka. Zase k němu přivez 11 a prst pusť. Na mezeře",
        "neudělej nic. Začíná nové slovo, takže znovu porovnáš písmeno se šipkou.",
    )
    prose(
        p,
        175,
        "Při čtení jde ruka stejným směrem. Když vidíš q, vezmi písmeno pod šipkou.",
        "Jinak vyhledej zelený znak a přečti černé písmeno u něj. Po otočení jsi přesně tam,",
        "kde byl písař. Předpokládáme, že oba znáte mezery a výchozí polohu.",
    )
    block(
        p,
        199,
        "Mohl čtenář na začátku vzít celé qo?",
        [
            "Zkus místo dvojky pětku. Opiš qo za d a přivez nahoru 11. Zbývá tey nebo l a ol.",
            "Obě cesty skončí na 51. Tam už čeká právě u pro počáteční d. Shoda by vynutila",
            "další q, ať je na 51 jakákoli červená číslice. V obou rukopisných slovech vidíš d.",
        ],
        True,
    )
    prose(
        p,
        244,
        "Delší začátek qok se nevejde do qotey ani qol. Tím jsou vyčerpány možnosti.",
        "Po samotném q dává u na začátku slova zelené d na políčku 51. Z 33 dojdeš na 61.",
    )
    footer(
        p,
        "Každý vstup je ukázkový řetězec. Začínáš na 2 pro atrla nebo ats a na 5 pro drla nebo ds.",
        "Jakmile se na začátku použije červená číslice, poloha se vždy vrátí na 11. Starší polohu před q zahodíš.",
    )
    return p


def lap():
    p = page(4, "KONTROLA SMĚRU", "Pomohlo by počítat otáčky?")
    prose(
        p,
        42,
        "Otáčej pořád tak, aby čísla pod šipkou klesala. Od q do začátku posledního slova",
        "přejedeš na f116r 114 políček. Na f81r jen 46. Rozdíl je celé kolo.",
    )
    sub(p, 64, "Zkus otočit kamínek při každém přejezdu z 1 na 68")
    prose(
        p,
        75,
        "Po q polož kamínek světlou stranou nahoru. Na f116r a f81r ho teď uvidíš pokaždé",
        "jinak. Přidej ale ještě třetí cestu. Jde o druhé daiin na konci f25v.5.",
    )
    window(p, "f25v", (835, 345, 1285, 406), 24, 90, 162)
    p.text(105, 119, "qochol   dol   cho   daiin   daiin", 11.6, INK, MONO, True, "center")
    prose(
        p,
        133,
        "Zkus vstup atmts uts mt uo uo ze dvojky. I tady přijedeš před posledním uo na 33.",
        "Po d jsi na 61. V tabulce počítám všechna políčka od návratu na 11 až sem.",
    )
    table(
        p,
        149,
        (34, 76, 125, 169),
        ("Řádek", "Pohyb", "Přes 1", "Zápis"),
        [("f116r.16", "−154", "3×", "dain"), ("f81r.22", "−86", "2×", "daiin"), ("f25v.5", "−290", "5×", "daiin")],
        9,
        (1, 3),
    )
    prose(
        p,
        197,
        "Na prvním i třetím řádku leží kamínek tmavou stranou nahoru. Na obou stojíš",
        "na 61 se stejnou předlohou uo. Stejná strana kamínku i poloha kola proto",
        "při tomto směru otáčení znovu připouštějí oba zápisy.",
    )
    block(
        p,
        219,
        "Když vždycky otočíš kratší cestou",
        [
            "Při t se posuneš o 30 vpřed místo o 38 zpátky. Při d o 28 vpřed místo o 40 zpátky.",
            "Na f116r i f81r teď dojedeš na 61 s úplně stejným součtem −18. Přesně jedna",
            "otáčka navíc byla vlastností zvoleného postupu ruky.",
        ],
    )
    footer(
        p,
        "Snímek MS 408, závěr f25v.5. Počítám přechody od posledního q, bez pohybu při mezeře.",
        "Závěr o kamínku závisí na směru a na jeho nastavení při q. Vlastní volba směru pro každý znak je jiná možnost.",
    )
    return p


def tick():
    p = page(5, "DVĚ ÚSPĚŠNÉ UKÁZKY", "Dá se číslice použít dvakrát?")
    prose(
        p,
        41,
        "Při písmenu pro zelené aiin se nejdřív podívej nahoru. Podle červené číslice",
        "napiš ain, aiin nebo iiin. Potom přivez 11 k prstu u zeleného aiin jako vždy.",
    )
    sub(p, 63, "f76v.37    /    začni na 2")
    window(p, "f76v", (900, 2760, 2695, 2875), 14, 70, 182)
    p.text(105, 89, "qoeedy lchedy chees ol oiiin chchky shekeey qokey qoky saiin sy", 9.25, INK, MONO, True, "center")
    p.text(105, 98, "atllua smlua mllh ts to mmea clella ftela ntea ho ha", 9.7, TEAL, MONO, True, "center")
    sub(p, 114, "f78r.30    /    začni na 1")
    window(p, "f78r", (356, 2204, 1915, 2315), 14, 121, 182)
    p.text(105, 141, "qokeedy qokey daiin olkain dal chedy ololdal chchty tedy", 9.5, INK, MONO, True, "center")
    p.text(105, 150, "ellua stela uo tseo ugs mlua tstsugs mmra rlua", 9.8, TEAL, MONO, True, "center")
    table(
        p,
        162,
        (34, 81, 129, 174),
        ("Slovo", "Před koncovkou", "Číslice", "Napiš"),
        [("oiiin", 29, 3, "iiin"), ("saiin", 66, 2, "aiin"), ("daiin", 24, 2, "aiin"), ("olkain", 42, 1, "ain")],
        8,
        (1, 4),
    )
    prose(
        p,
        214,
        "Po obyčejném ch nebo sh spoj další ch s k či t do ckh nebo cth. Když je zrovna",
        "nahoře 43 nebo 68, nech je zvlášť. Na každé písmeno pořád připadá jedno otočení.",
        "U obou vybraných slov chchky a chchty proto zůstanou značky oddělené.",
    )
    prose(
        p,
        241,
        "Obě výjimky i použití číslice jsem vybrala až podle těchto řádků. Zeleně čteš",
        "uměle pojmenované vstupy. Všechny tahy jdou zpátky. Smysl vět tím nezískáme.",
    )
    footer(
        p,
        "Snímky MS 408. ZL značí nejisté mezery před oiiin a sy, IT obě mezery má. Všechna čtyři dělení dají stejných 37 startů.",
        "Počet i lze vyzkoušet v one_ticks.py. Při čtení všech tří koncovek sáhni na zelené aiin. Před otočením ověř číslici.",
    )
    return p


def test():
    p = page(6, "KONTROLA ČTENÍ", "Co se stane o list dál")
    prose(
        p,
        42,
        "Na vytištěném kole vezmi qokaiin, třeba z f5r.2. Po q, qo nebo qok stojíš na 11.",
        "Dopiš zbytek začátku. Na všech třech místech pak uvidíš červenou jedničku.",
    )
    table(
        p,
        59,
        (31, 73, 125, 176),
        ("První tah", "Zbývá", "Před koncovkou", "Vznikne"),
        [("q", "o k", 54, "qokain"), ("qo", "k", 4, "qokain"), ("qok", "–", 11, "qokain")],
        9,
    )
    prose(
        p,
        108,
        "Všechny cesty dají ain. Delší aiin nikde. Na f66r.55 by písař stejnou chybou",
        "napsal rotain místo rotaiin. Při čtení číslice až po otočení qokaiin zvládne, ale na",
        "f66r pořád zůstane rotain. Obě úspěšné ukázky ze strany 5 tak klamou.",
    )
    sub(p, 137, "Co kdyby kratší zápis také jinak otočil kolem?")
    prose(
        p,
        148,
        "Podívej se na čtyři slova z f111v.30. Ve slově qetain je tah q povinný. Při stejném",
        "pohybu pro ain a aiin dorazíš před lkain na 50. Tam je právě písmeno pro l.",
        "Musel bys začít na q. Vyzkoušela jsem proto i všechny stálé posuny po ain.",
    )
    window(p, "f111v", (1781, 1835, 2375, 1937), 37, 167, 136)
    p.text(105, 196, "qetain   otain   ar   lkain", 11, INK, MONO, True, "center")
    block(
        p,
        208,
        "Jak snadné je najít jiné kolečko",
        [
            "Z původních 245 sestav projde při změně pohybu na užším výběru 137. Po přidání",
            "shodných konců řádků ani jedna. Když upustím od podmínek mezi řádky, najdu",
            "25 možností. Stejně dobře nebo lépe vyjde i 52 ze 199 promíchání na téže straně.",
        ],
        True,
    )
    prose(
        p,
        249,
        "Důležité je, co má písař v předloze. Když za ain a aiin stojí dvě různá písmena,",
        "počet čárek zná už předem. Kolo by pak tuto volbu vůbec nemuselo dělat.",
    )
    footer(
        p,
        "Snímek MS 408, f111v.30. Výběr zahrnuje 1 945 úseků s q a dalšími slovy. Délka tahu q je v této kontrole volná.",
        "Výměny zachovají slovo po sjednocení koncovky. Čísla a podmínky výpočtu jsou v dain.md.",
    )
    return p


def doubled():
    p = page(7, "PŘEDLOHA", "Jedno otočení pro dvě písmena")
    prose(
        p,
        42,
        "Vrať se k uo a ke kolečku ze strany 2. Tentokrát se dívej na další písmeno předlohy.",
        "Když bys měl sáhnout na zelené aiin, stačí ti jediná otázka.",
    )
    sub(p, 64, "Stojí ve stejném slově hned za tímto o ještě jedno o?")
    for x, source, ink, color, fill in [
        (14, "uo", "d  ain", TEAL, LIGHT),
        (107, "uoo", "d  aiin", RUST, PALE),
    ]:
        p.rect(x, 71, 89, 27, fill)
        p.text(x + 44.5, 79, source, 15, INK, MONO, True, "center")
        p.text(x + 44.5, 90, ink, 12, color, MONO, True, "center")
    prose(
        p,
        109,
        "Za jedno o napiš ain. Za dvě o napiš aiin a obě přeskoč. V obou případech přivez",
        "11 k témuž prstu jen jednou. Při čtení podle počtu i vrátíš do předlohy o nebo oo.",
        "Na začátku slova má jako dřív přednost shoda pod šipkou. Ta vezme jedno písmeno.",
    )
    sub(p, 137, "Zkus všechny tři úseky od dvojky")
    table(
        p,
        144,
        (33, 75, 145),
        ("List", "Předloha", "Zápis"),
        [
            ("f116r.16", "atrla uo", "qotey dain"),
            ("f81r.22", "ats ts uoo", "qol ol daiin"),
            ("f25v.5", "atmts uts mt uoo uoo", "qochol dol cho daiin daiin"),
        ],
        9,
        (2,),
    )
    prose(
        p,
        190,
        "Všechny dojedou na 41. Když se domluvíš obráceně, jedno o za aiin a dvě za ain,",
        "funguje to také. Ani jedna dohoda tě na straně 6 nedostane přes lkain.",
    )
    block(
        p,
        207,
        "Jaká slova by musela stát v předloze?",
        [
            "Při první dohodě by na f25v stálo dvakrát za sebou slovo tvaru ABB. A a B musí být",
            "různá. Ve 2 030 167 slovech ze 61 knih jsem takovou dvojici našla jednou, ecc ecc.",
            "Ani jedna kniha nemá tři slova před ní ve správném tvaru a pořadí.",
        ],
        True,
    )
    prose(
        p,
        248,
        "Bez ohledu na pořadí stačí slovník 14 z 61 knih. V každé z nich lze složit všechny",
        "tři ukázky s jedinou abecedou. Každý úsek přitom smí začít v jiné poloze.",
    )
    footer(
        p,
        "První pravidlo můžeš zkusit v one_echo.py. Na další straně odpovídá jedno písmeno delšímu aiin.",
        "Latinské a italské texty jsem převedla na 17 písmen. Vzorek dokládá výskyty v těchto knihách. Jazyk rukopisu neznáme.",
    )
    return p


def oresme():
    p = page(8, "F81R.22    /    ORESME", "Jak se z aut stalo qol")
    prose(
        p,
        42,
        "V Oresmově De monetis stojí za sebou aut ut ad alienigenas. Pro první tři slova",
        "jsem zvolila vlastní názvy políček. Čísla, zelené značky i pohyb zůstávají stejné.",
        "Kromě čtyř změn pod obrázkem přepiš ještě původní černé a na s a původní d na o.",
    )
    window(p, "f81r", (418, 2021, 1675, 2127), 14, 56, 182)
    p.text(105, 78, "qotal   chedy   qol   ol   daiin   ol   chedar   ol   oly", 10.1, INK, MONO, True, "center")
    sub(p, 94, "Na kole ze strany 2 čti černé u, t, s, o jako a, u, t, d")
    table(
        p,
        102,
        (36, 66, 100, 132, 174),
        ("Předloha", "Začni na", "Napiš", "Skončíš na", "Rukopis"),
        [
            ("aut", 34, "q o l", 56, "qol"),
            ("ut", 56, "o l", 33, "ol"),
            ("ad", 33, "d aiin", 41, "daiin"),
            ("a…", 41, "d…", 1, "o…"),
        ],
        8,
        (1, 3),
    )
    prose(
        p,
        153,
        "Na 34 je nahoře a, takže z prvního a vznikne q. Když začneš ad, nahoře je 33.",
        "Tentokrát sáhni pro totéž a na 51 k zelenému d. Zbylé d najdeš na 31 u aiin.",
        "Při čtení se vrátíš k aut ut ad. Zleva doprava se zastavíš na 41 stejně jako písař.",
    )
    block(
        p,
        177,
        "O jediné písmeno dál",
        [
            "Další latinské a by dalo zase d. V rukopisu přitom následuje o, tedy naše u.",
            "V knihách jsem našla pět takových trojic, třeba i mio io ne. Pokaždé stačilo",
            "první písmeno dalšího slova, aby shoda skončila. Každá směla mít vlastní klíč.",
        ],
        True,
    )
    sub(p, 219, "A odkud se vlastně vzala 34?")
    prose(
        p,
        230,
        "Zvolila jsem ji podle výsledku. Začni o dvě slova dřív. Po q·otal chedy přijedeš na 60.",
        "Po qo·tal chedy na 10. Na obou místech by aut začalo zeleným d. Pro q musí nahoře",
        "stát a. Jeho čtyři kopie jsou na 17, 34, 51 a 68. Jiná červená číslice tady nepomůže.",
    )
    footer(
        p,
        "Snímek MS 408. ZL značí nejistou mezeru až mezi ol a chedar. Po spojení slov zůstane první o i celý výsledek.",
        "Vstup z knihy latin_oresme_de_monetis, od slova 9 356. Všech pět shod a jejich sousedy najdeš v dain_joins.tsv.",
    )
    return p


def check(folder):
    books = [r for r in rows(folder, "dain_books") if r["order"] == "ordered" and r["mode"] == "long"]
    assert len(books) == 61 and sum(int(r["tokens"]) for r in books) == 2030167
    assert sum(int(r["repeat"]) for r in books) == 1
    assert not any(int(r["f25_q"]) or int(r["f25_qo"]) for r in books)
    vocab = rows(folder, "dain_vocab")
    assert len(vocab) == 261 and sum(int(r["right_both"]) > 0 for r in vocab[:61]) == 14
    joins = rows(folder, "dain_joins")
    assert len(joins) == 5 and all(r["required"] != r["actual"] for r in joins)
    oresme_hit = next(r for r in joins if r["text"] == "aut ut ad")
    assert oresme_hit["starts"] == "34" and oresme_hit["after"] == "alienigenas" and oresme_hit["index"] == "9355"
    for entry, ink, target in [
        (34, "qol", 56),
        (56, "ol", 33),
        (33, "daiin", 41),
        (41, "d", 1),
        (60, "dol", 65),
        (10, "dol", 15),
    ]:
        word = {"qol": "aut", "ol": "ut", "daiin": "ad", "d": "a", "dol": "aut"}[ink]
        assert use(word, entry, False, oresme_hit["names"]) == (ink, target)
        assert use(ink, entry, True, oresme_hit["names"]) == (word, target)
    for (loc, ink), src in zip(CASES, ("atrla uo", "ats ts uoo", "atmts uts mt uoo uoo"), strict=True):
        assert read(ink, 2) == (src, 41)
        assert encode(src, 2) == (ink, 41)
    examples = rows(folder, "dain_three")
    for record, (name, text) in zip(examples, CASES, strict=True):
        assert record["where"].startswith(name + ".") and record["ink"] == text
        for direction, field in (("decrease", "decrease"), ("increase", "increase"), ("short", "short_minus")):
            src, begin, p, moved, end = walk(text, 2, direction)
            assert src == record["input"] and (begin, p, end) == (33, 61, 41) and moved == int(record[field])
            assert walk(text, 5, direction)[1] == 51
    assert all(COMMANDS[i - 1] == "q" for i in (4, 11, 54))
    assert use("qetaiin otaiin ar", 2, True, LABELS)[1] == 50
    assert [int(r["n"]) for r in rows(folder, "bench_ticks")] == [37, 5, 0, 0, 68, 0, 37, 37, 0, 0, 37, 31]
    assert len(rows(folder, "bench_spaces")) == 8 and {r["starts"] for r in rows(folder, "bench_spaces")} == {"37"}
    assert len(rows(folder, "dain_geometries")) == 245
    samples = [r for r in rows(folder, "dain_shift") if r["panel"] == "1" and r["isolated"] == "1"]
    assert samples[0]["multi"] == "1945" and samples[0]["perfect"] == "25"
    assert sum(r["mode"] == "side" and int(r["perfect"]) >= 25 for r in samples) == 52


def run(folder):
    check(folder)
    with PdfPages(
        folder / "jedna-otacka.pdf",
        metadata={"Title": "Kam se ztratila otáčka?", "CreationDate": None, "ModDate": None},
    ) as pdf:
        for p in (start(), disc(page), finger(), lap(), tick(), test(), doubled(), oresme()):
            pdf.savefig(p.fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
