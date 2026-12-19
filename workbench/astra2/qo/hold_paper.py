"""
One held pair in a four-pointer writing exercise, with the two deliberately different starting rules.
"""

from hold import FINE
from hold import HELD
from hold import RING
from paper import INK
from hold import spell
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from hold import FREZZI
from hold import KEMPIS
from hold import decode
from paper import LIGHT
from ad_paper import sub
from hold import convert
from common import output
from ad_paper import prose
from audit_paper import DARK
from audit_paper import TEAL
from folio_paper import rows
from wolf_paper import table
from audit_paper import CREAM
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 6
SIX = ("qokedy", "qokeedy", "qotedy", "qoteedy", "chedy", "cheedy")
EIGHT = SIX + ("qokain", "qokaiin")
TWO = ("sum", "suum", "tum", "tuum", "cum", "cuum", "sano", "sanno")
ONE = ("uole", "uolle", "uile", "uille", "ale", "alle")
START = "qokeedy qokeedy qokedy qokedy qokeedy"
LINE = "ykeey raiin ar ail odaiin"


def page(n, section, title):
    return heading("F57V    /    ZDVOJENÉ PÍSMENO", n, SIZE, section, title)


def band(p, y, word, marker=True):
    names = KEMPIS if marker else FREZZI
    actions = spell(decode(word, marker), marker)
    w = 122 / len(actions)
    for i, a in enumerate(actions):
        x = 14 + w * i
        held = (a.arm, a.place) in HELD
        p.rect(x, y, w - 0.7, 23, PALE if held else LIGHT if a.used else CREAM)
        p.text(x + w / 2, y + 4.4, f"{a.arm}  /  {a.place}", 8.2, GRAY, MONO, True, "center")
        p.text(x + w / 2, y + 11, "".join(names[j - 1] for j in a.used) or "–", 11.6, INK, MONO, True, "center")
        p.text(x + w / 2, y + 18, a.copy, 11.55, RUST if held else TEAL, MONO, True, "center")
    p.rect(137, y, 59, 23, DARK)
    for row, t in enumerate((convert(word, True, marker), word)):
        p.text(166.5, y + 7 + row * 9, t, 11.5, "white", MONO, True, "center")


def first():
    p = page(1, "PÍSAŘ", "Podrž druhé písmeno")
    prose(
        p,
        41,
        "Napiš sum a potom suum. Používej pořád stejné čtyři sloupce tabulky na další",
        "straně. Rozdíl mezi oběma slovy vyřídíš jediným pohledem na sousední písmeno.",
    )
    band(p, 57, "qokedy")
    band(p, 82, "qokeedy")
    p.text(
        14, 112, "Nahoře je šipka a číslo políčka. Pod tím předloha, dole opis. Pomlčka nic nespotřebuje.", 8.9, GRAY
    )
    sub(p, 126, "Co uděláš rukou")
    prose(
        p,
        136,
        "1.  Vidíš počáteční s. Dej před ně q. Na šipce 2 k písmenu s najdeš ok.",
        "2.  Na šipce 3 u písmena u zkontroluj, zda máš v předloze ještě jedno u.",
        "     Když máš jen jedno, napiš e. Když jsou dvě, vezmi je spolu a opiš ee.",
        "3.  V obou případech teď použij šipku 4. Za m opiš dy. Slovo je hotové.",
    )
    sub(p, 168, "Stejný pohyb zkus s n")
    band(p, 177, "qokain")
    band(p, 202, "qokaiin")
    prose(
        p,
        236,
        "U dvojice sano a sanno se zdvojení odehraje na šipce 4. V obou případech zbude",
        "poslední o pro šipku 1. Nemusíš si pamatovat, zda už jsi jedno n zapsal.",
        "Jména písmen jsem zvolila tak, aby byl postup na těchto příkladech vidět.",
    )
    footer(
        p,
        "Jde o pokus s předem známou předlohou. Sano a sanno jsou moje ukázka, obě v použitém Kempisovi chybějí.",
        "Na straně 4 měřím, zda by na stejný postup stačila otáčivá pomůcka zhotovená podle kresby.",
    )
    return p


def reader_table():
    p = page(2, "TABULKA", "Z čeho můžeš opisovat")
    prose(
        p,
        41,
        "Vyber si jednu vstupní abecedu. Při každém tahu přejdi k další šipce v pořadí",
        "1, 2, 3, 4, 1. Na začátku každého slova zvol první šipku znovu podle pravidla dole.",
    )
    x = (23, 43, 65, 90, 119, 150, 182)
    p.rect(14, 54, 182, 8, DARK)
    for i, t in enumerate(("Místo", "Latina", "Italština", "1", "2", "3", "4")):
        p.text(x[i], 58, t, 8.5, "white", bold=True, align="center")
    for j in range(17):
        y = 62 + j * 7.9
        if not j % 2:
            p.rect(14, y, 182, 7.9, CREAM)
        for k, t in enumerate((str(j + 1), KEMPIS[j], FREZZI[j], *(r[j] for r in RING))):
            pair = (k - 2, j + 1)
            change = pair in HELD or pair == (1, 1)
            if change:
                p.rect(x[k] - 12, y, 24, 7.9, PALE)
            if pair in HELD:
                t = t + " / " + t + t
            if pair == (1, 1):
                t = "q / qo"
            p.text(
                x[k],
                y + 3.95,
                t,
                9.5,
                RUST if change else TEAL if k in (1, 2) else INK,
                MONO,
                change or k in (1, 2),
                "center",
            )
    p.bar(14, 196.3, 196, 196.3)
    p.bar(77, 62, 77, 196.3)
    prose(
        p,
        207,
        "Latina. Začni šipkou 2. U d začni jedničkou. Před počáteční s navíc vlož q,",
        "před počáteční t vlož qo. Tah navíc patří šipce 1 a žádné písmeno si nevezme.",
    )
    prose(
        p,
        226,
        "Italština. Začni šipkou 2. U počátečního u nebo c začni jedničkou. Nic nevkládej.",
        "V běžném tahu v políčku 1 na šipce 1 napiš qo před políčkem 15, jinak q.",
    )
    prose(
        p,
        245,
        "To poslední pravidlo platí i uvnitř latinských slov. Oranžové e a i zdvoj pouze při",
        "dvou stejných vstupních písmenech. Pak obě přeškrtni a posuň se o jeden sloupec.",
    )
    footer(
        p,
        "Tabulka I586 při 202,3° na mřížce po desetinách. Nejkratší rozlišující začátky s výjimkami vyznačenými výše.",
        "Přiřazení písmen i začátky slov jsou návrh. V obou předlohách používám u i za v a c i za q.",
    )
    return p


def inverse():
    p = page(3, "ČTENÁŘ", "Kdy přečteš dvě písmena jedním tahem")
    prose(
        p,
        41,
        "Čti zleva a u každé mezery začni znovu. Kterýkoli běžný opis najdeš ve svém",
        "sloupci jednoznačně. U čtyř míst si musíš něco ověřit.",
    )
    block(
        p,
        57,
        "Začátek slova",
        [
            "Pro q zvol šipku 1. Pro d také, s výjimkou začátku dal. Jinak zvol 2.",
            "Proč dal? Začít tahem dar ze sloupce 2 nesmíš, třetí políčko má při startu",
            "vždy šipku 1. A po samostatném d a následném a nemá sloupec 3 žádné l.",
        ],
    )
    block(
        p,
        93,
        "Uvnitř qot vezmi qo, u ostatních q vezmi jen q.",
        [
            "Za prostým q bys musel přečíst ot od šipky 2. Ta to neumí. Na začátku",
            "latinské ukázky přeskoč vložené q či qo. V italské pro ně přečti u.",
        ],
    )
    block(
        p,
        124,
        "Na šipce 3 u čtvrtého políčka vezmi z ee obě e.",
        [
            "Kdybys druhé e nechal šipce 4, muselo by zase pocházet ze čtvrtého políčka.",
            "Písař by proto musel vzít obě písmena už na trojce. Pro ii na šipce 4 je to",
            "ještě snazší. Příští šipka nemá žádný opis začínající i.",
        ],
        True,
    )
    sub(p, 169, "Totéž na papíře, jiná předloha")
    table(
        p,
        178,
        (40, 93, 145, 178),
        ("Opis", "Postup", "Latina", "Italština"),
        [(w, "·".join(a.copy for a in spell(decode(w))), la, it) for w, la, it in zip(SIX, TWO, ONE)],
        8,
        (2, 4, 6),
    )
    prose(
        p,
        244,
        "Při čtení hotové slovo ještě jednou napiš podle zvoleného pravidla. Když se výsledek",
        "liší, zápis je pro tento klíč nemožný. Například samotné q nemůže být latinské slovo.",
    )
    footer(
        p,
        "Toto jsou dvě oddělené dohody o začátku slova. Čtenář i písař musejí předem vědět, kterou používají.",
        "Uprostřed slova má každé q nositele. Ani v latinském příkladu se tam žádná počáteční značka nevkládá.",
    )
    return p


def physical():
    p = page(4, "KRESBA", "Jak přesně musíš mířit")
    prose(
        p,
        41,
        "Na vnějším kruhu najdeš dvojice ee a ii. Písmeno předlohy přiveď na",
        "druhém kruhu k rysce. Vybírej ze stejné čtvrtiny jako aktivní šipka. Od nejbližšího",
        "středu vně opiš po směru hodin nejkratší začátek, který určí jedno políčko.",
    )
    window(p, "f57v", (1120, 2365, 1356, 2585), 14, 64, 58)
    window(p, "f57v", (1740, 2460, 2050, 2660), 115, 64, 79)
    for x, w in ((43, "okeey"), (154, "opaiin")):
        p.text(x, 125, w, 12.4, TEAL, MONO, True, "center")
    prose(
        p,
        138,
        "Podržení povolím u poslední šipky, která ještě míří k prvnímu znaku dvojice.",
        "Na čtvrtém políčku ho u e vidí dvojka a trojka, na jedenáctém u i trojka a čtyřka.",
    )
    sub(p, 158, "Co se stane, když přestanu zaokrouhlovat")
    prose(
        p,
        168,
        "Polohy středů původně zaokrouhlené na desetiny stupně dávají tabulku na straně 2.",
        "Po návratu k měřeným středům už pro všech 68 zásahů neexistuje společné natočení.",
        "Na šipce 1 vyžaduje políčko 16 aspoň 202,300°, políčko 10 nejvýš 202,275°.",
    )
    block(
        p,
        191,
        "Příklady zaberou 0,1875°. S poslední šipkou zbude 0,0125°.",
        [
            "To je na obvodu o poloměru 1 128 pixelů zhruba čtvrt pixelu. Navíc při volbě podle",
            "nejbližšího středu se může šipka dotýkat vedlejší značky. U i je to právě a.",
        ],
        True,
    )
    prose(
        p,
        228,
        "Při 202,26875° se příklady zachovají. Změní se tři buňky šipky 1. Místo am, k, al",
        "čti v políčkách 2, 9 a 16 postupně a, kar, kal. Tabulku si můžeš přepsat na papír.",
        "Jako návod pro každodenní míření na samotné kresbě mi to přijde hodně slabé.",
    )
    footer(
        p,
        "MS 408, f57v. V těsné variantě vybírám podle vzdálenosti od středu. Samotný zásah obrysu dává jiné volby.",
        "Přesnost zde popisuje výpočet nad dnešními souřadnicemi. O původní přesnosti kresby z ní nic neusuzuji.",
    )
    return p


def books(folder):
    p = page(5, "SLOVNÍK", "V knížce jsou všechna slova. Co dál?")
    prose(
        p,
        41,
        "Vybrala jsem dvě knihy, ve kterých se všech šest protějšků opravdu vyskytuje.",
        "U každé ukazuji tvar z knihy a počet jeho výskytů. Vpravo jsou počty na jediné",
        "straně Voynichova rukopisu, když vyžaduji i oba sousedy ve shodném úseku.",
    )
    counts = next(r for r in rows(folder, "aqua_pages") if r["page"] == "f76v" and r["strict"] == "1")
    raw = rows(folder, "hold_raw")
    records = []
    for w in SIX:
        a, b = [r for r in raw if r["word"] == w]
        records.append((w, a["original"].split("=")[0], a["n"], b["original"].split("=")[0], b["n"], counts[w]))
    table(
        p,
        62,
        (37, 77, 102, 133, 156, 181),
        ("Zápis", "Kempis", "Počet", "Frezzi", "Počet", "f76v"),
        records,
        8.5,
        (2, 4, 6),
    )
    sub(p, 137, "Co když si smím vybrat jména políček úplně volně")
    prose(
        p,
        147,
        "Zkouším každou knihu zvlášť. V prvním sloupci hledám všech šest slov při jednom",
        "přiřazení písmen. Potom přidám ještě dvojici qokain a qokaiin. Výsledkem je počet",
        "vyhovujících knih z 61. Stejnou věc zkouším po promíchání písmen v každé knize.",
    )
    table(
        p,
        166,
        (52, 100, 139, 177),
        ("Počáteční q", "Šest slov", "Osm slov", "Osm po mixu"),
        [("písmeno", 5, 0, 5), ("značka", 8, 2, 32)],
        8.6,
        (2,),
    )
    block(
        p,
        202,
        "cap cxi lo re domanda     /     cap cxxi lo re domanda",
        [
            "Takhle vypadají dva zásahy v Libro di Sidrach. Všech deset přiřazení pro osm slov",
            "ve dvou knihách stojí na číslování kapitol. U druhé knihy přispívají chyby přepisu.",
            "Když navíc vyžaduji běžné aiin, nezůstane ani jediné přiřazení.",
        ],
        True,
    )
    prose(
        p,
        245,
        "Čísla kapitol snadno dodají celou řadu podobných tvarů. Přepis do 17 písmen",
        "přitom spojuje také x se s. Vznikne tak třeba csi a cssi.",
    )
    footer(
        p,
        "Latinská a italská sbírka projektu. Kempis, Imitatio Christi. Frezzi, Quadriregio. Druhou knihou s čísly je Crescenzi.",
        "Po jednom promíchání pro každou knihu. Jde o kontrolu volnosti výběru, nikoli odhad pravděpodobnosti.",
    )
    return p


def close():
    p = page(6, "SOUVISLÝ TEXT", "Pět slov, u kterých už nemáš na výběr")
    prose(
        p,
        41,
        "Zkus přečíst začátek f75r.38. Prvních pět slov čtou ZL a IT shodně.",
        "Pořadí dvou tvarů teď musí sedět i v předloze.",
    )
    window(p, "f75r", (387, 2668, 1708, 2776), 14, 55, 182)
    for i, words in enumerate((START + " ldy", convert(START, True, True) + "   ?", convert(START, True) + "   ?")):
        for j, w in enumerate(words.split()):
            x = 30 + j * 29.8
            p.text(x, 81 + 9 * i, w, 10.8, RUST if j == 5 else DARK if not i else TEAL, MONO, True, "center")
    prose(
        p,
        113,
        "Šesté slovo ldy neumím ani s jedním klíčem. A v 61 knihách nenajdu ani prvních",
        "pět slov za sebou. Nepomůže vyměnit všechna písmena. Stačilo by mi jakékoli",
        "slovo o třech či čtyřech písmenech s touto obměnou předposledního písmene.",
    )
    sub(p, 139, "Co projde v širším vzorku")
    table(
        p,
        148,
        (49, 96, 137, 176),
        ("Počáteční q", "202,3°", "202,26875°", "Celé řádky"),
        [("písmeno", "3 875", "3 861", "1"), ("značka", "3 355", "3 345", "1")],
        8,
        (1,),
    )
    prose(
        p,
        181,
        "Ze 16 145 slov zůstane nepřečtené i ol, or, shedy, chol nebo chey. Z 1 900 řádků",
        "o více slovech projde celý jen f108r.13. Obě tabulky vyberou tentýž řádek.",
    )
    window(p, "f108r", (261, 913, 1175, 1021), 14, 194, 182)
    for j, w in enumerate((LINE, convert(LINE, True, True), convert(LINE, True))):
        p.text(105, 225 + j * 8, w, 11.3, DARK if not j else TEAL, MONO, True, "center")
    prose(p, 255, "Zdvojení se takhle psát i číst dá. Pro žádné z obou přiřazení tu nevidím smysluplnou větu.")
    footer(
        p,
        "ZL, celé řádky P bez otazníků na sudých foliích. Vyloučeny f57v, f66r, f108v a fRos. Jde o výběr převzatý z I586.",
        "Zápis i zpětné čtení vyzkoušíš v hold.py. Výchozí volba je italská. Pro latinský příklad přidej --marker.",
    )
    return p


def check(folder):
    for ring in (RING, FINE):
        for mode, terms, forms in ((True, TWO, EIGHT), (False, ONE, SIX)):
            assert convert(" ".join(terms), marker=mode, ring=ring) == " ".join(forms)
            assert convert(" ".join(forms), True, mode, ring=ring) == " ".join(terms)
            assert decode("ldy", mode, ring=ring) is None
            assert convert(LINE, True, mode, ring=ring) == convert(LINE, True, mode)
    assert [
        int(r["ok"])
        for r in rows(folder, "hold_scores")
        if r["sample"] in ("zl_even", "zl_even_fine") and r["mode"] in ("letter", "marker")
    ] == [3875, 3355, 3861, 3345]
    assert all(
        r["line"] == "f108r.13" for r in rows(folder, "hold_lines") if r["sample"] in ("zl_even", "zl_even_fine")
    )
    assert [r["open_width"] for r in rows(folder, "reach_hold_ranges") if r["kind"] == "pair"] == [
        "0.0",
        "0.0125",
        "0.1875",
        "0.0125",
    ]
    for mode, six, eight, shuffled in (("letter", 5, 0, 5), ("marker", 8, 2, 32)):
        data = [r for r in rows(folder, "hold_books") if r["mode"] == mode and r["book"] != "pooled"]
        assert sum(int(r["six"]) > 0 for r in data if r["sample"] == "ordered") == six
        for kind, n in (("ordered", eight), ("shuffled", shuffled)):
            assert sum(int(r["eight"]) > 0 for r in data if r["sample"] == kind) == n
    assert len(rows(folder, "hold_headings")) == 22
    assert len(rows(folder, "hold_eight")) == 10
    assert len(rows(folder, "hold_five")) == 61 and not any(int(r["even_any"]) for r in rows(folder, "hold_five"))


def run(folder):
    check(folder)
    with PdfPages(
        folder / "podrz-pismeno.pdf", metadata={"Title": "Podrž druhé písmeno", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for builder in (first, reader_table, inverse, physical, lambda: books(folder), close):
            pdf.savefig(builder().fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
