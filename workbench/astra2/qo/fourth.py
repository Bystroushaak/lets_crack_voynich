"""A Czech facing comparison of manuscript witnesses and a two-way worked example."""

from PIL import Image
from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from paper import OCEAN
from paper import SERIF
from paper import Sheet
from common import folio
from common import write
from common import output
from examples import HOME
from examples import RULE
from common import latin17
from box.sources import paths
from dataclasses import asdict
from return_reader import NAMES
from return_reader import decks
from return_reader import plain
from return_reader import joined
from return_reader import example
from return_reader import read_text
from return_reader import write_text
from matplotlib.backends.backend_pdf import PdfPages

PAIRS = (
    ("f78r", 3, "qokedy", "okedy", " dal", (15, (907, 1209, 1360, 1304)), (7, (698, 701, 1220, 799))),
    ("f114r", 1, "qoeedy", "okchedy", "", (6, (205, 517, 633, 612)), (38, (212, 2489, 650, 2579))),
    ("f108v", 4, "qokeedy", "okeedy", "", (8, (1156, 632, 1543, 728)), (40, (1170, 2449, 1560, 2547))),
)


def check_words():
    for page, slot, prev, word, tail, *instances in PAIRS:
        for i, (n, _) in enumerate(instances):
            for source in ("zl", "it"):
                line = folio(page, source)[f"{page}.{n}"]
                parts = (prev + " " + "q" * i + word + tail).split()
                window = line[slot - 1 : slot - 1 + len(parts)]
                assert [w.written for w in window] == parts
                assert all(not w.uncertain for w in window)
                assert all(w.before == " " for w in window[1:])
                assert window[0].before == ("|" if slot == 1 else " ")


def verify():
    check_words()
    deck = decks()[33]
    assert HOME == 2 and RULE == "direct"
    start = example(deck, HOME, HOME, RULE, "biicg")
    assert joined(start) == "qokeedy" and start[-1].after == 35
    for i, step in enumerate(start, 1):
        yield dict(sample="shared", step=i, **asdict(step))
    for raw, word, last in (
        ("dicit", "qoedek", 61),
        ("vicit", "oedek", 57),
        ("dtiicg", "qokeedy", 65),
        ("utiicg", "okeedy", 61),
    ):
        msg = "".join(NAMES[c] for c in latin17.fold(raw))
        steps = example(deck, HOME, 34, RULE, msg)
        assert steps[-1].after == last and joined(steps) == word
        for i, step in enumerate(steps, 1):
            yield dict(sample=raw, step=i, **asdict(step))
    for n, msg, end in ((8, "utiicg", 61), (40, "dtiicg", 65)):
        row = folio("f108v", "zl")[f"f108v.{n}"]
        pair = "".join(w.written for w in row[3:5])
        path = read_text(deck, HOME, HOME, pair, RULE)
        assert plain(path) == "biicg" + msg and path[-1].after == end
        more = row[5].written
        assert read_text(deck, HOME, HOME, pair + more, RULE) is None
        if n == 8:
            assert more == "okeedy"
            assert joined(write_text(deck, HOME, end - 1, "utiicg", RULE)) == "okeedqo"
        else:
            assert more == "qotey"
            assert joined(write_text(deck, HOME, end - 1, "h", RULE)) == "qok"
    before = read_text(deck, HOME, HOME, "qokedy", RULE)
    assert before[-1].after == 29
    for msg, words in (("bicglicgcb", "qokedyqokedydal"), ("bicguticgcb", "qokedyokedydal")):
        path = example(deck, HOME, HOME, RULE, msg)
        assert joined(path) == words
    assert all(read_text(deck, HOME, s, "qoeedyokchedy", RULE) is None for s in range(0, 68, 2))


def header(p, i):
    p.text(14, 11, "RUKOPIS MS 408     /     DETAIL ZÁPISU", 8, OCEAN, bold=True)
    p.text(196, 11, f"ASTRA 2     /     {i} ze 2", 8, GRAY, align="right")
    p.bar(14, 16, 196, 16)


def signs(p, x, y, prior, word, tail, marked):
    base = prior + " " + ("q" if marked else " ") + word + tail
    delta = 2.46
    for i, ch in enumerate(base):
        highlight = i == len(prior) + 1
        color = RUST if highlight else INK
        p.text(x + delta * (i - (len(base) - 1) / 2), y, ch, 11.4, color, MONO, highlight, "center")


def witnesses():
    p = Sheet()
    header(p, 1)
    p.text(14, 29, "Čtvrté slovo", 25, INK, SERIF, True)
    p.text(14, 42, "Na f78r je před ním pokaždé qokedy, za ním dal. Jednou začíná o, podruhé q.", 11.2)
    for i, entry in enumerate(PAIRS):
        page, _slot, prior, word, tail, *instances = entry
        top = 54 + i * 60
        p.text(
            14, top, ("Stejní sousedé", "Druhý výraz na řádku", "Dvakrát stejný začátek úseku")[i], 13, INK, SERIF, True
        )
        p.text(196, top, ("3. až 5. slovo", "1. a 2. slovo", "4. a 5. slovo")[i], 9, GRAY, align="right")
        with Image.open(paths.DATA / "scans" / (page + ".jpg")) as scan:
            for j, (n, window) in enumerate(instances):
                x = 14 + 93 * j
                y = top + 11
                color = RUST if j else OCEAN
                p.text(x, top + 7, f"{page}.{n}", 9, color, MONO, True)
                p.text(x + 89, top + 7, "s q" if j else "bez q", 8.6, color, bold=True, align="right")
                x1, y1, x2, y2 = window
                # A facsimile viewport. Original proportions, no drawn strokes on the source.
                h = 89 * (y2 - y1) / (x2 - x1)
                view = p.fig.add_axes([x / 210, 1 - (y + 11.5 + h / 2) / 297, 89 / 210, h / 297])
                view.imshow(scan.crop(window), interpolation="none")
                view.set_axis_off()
                p.rect(x, y + 24, 89, 10, PALE if j else LIGHT)
                signs(p, x + 44.5, y + 29, prior, word, tail, j)
        if i < 2:
            p.bar(14, top + 51, 196, top + 51)
    p.bar(14, 226, 196, 226)
    p.text(14, 237, "Co by musel vědět písař?", 14, INK, SERIF, True)
    p.lines(
        14,
        247,
        [
            "Na f78r by pravidlo podle obou sousedů, tvaru okedy a pořadí slova rozhodlo",
            "pokaždé stejně. K odlišné volbě stačí třeba jiné písmeno předlohy, jiná poloha",
            "kotouče nebo volnost v zápisu. Na druhé straně si můžeš vyzkoušet první možnost.",
        ],
        5.4,
        10.3,
    )
    p.bar(14, 268, 196, 268)
    p.lines(
        14,
        275,
        [
            "Beinecke Library, Yale University, MS 408. Výřezy z místních skenů, přepis EVA.",
            "Čísla udávají stránky a řádky v projektu. V uvedených slovech i mezerách mezi nimi se shodují",
            "ZL3b a IT2a. Na každé dvojici srovnávám stejnou pozici počítanou ve slovech od začátku řádku.",
        ],
        4.6,
        8.5,
        GRAY,
    )
    return p


def reading():
    p = Sheet()
    header(p, 2)
    p.text(14, 29, "Kdo napsal q?", 24, INK, SERIF, True)
    p.text(14, 42, "Použij kotouče z listu Dvakrát qokm. Velký nastav na 35, malý na 3.", 11.6)
    for x, head, left, mid, tail, color, bg in (
        (14, "dicit", "d", "qo", "edek", RUST, PALE),
        (107, "vicit", "u", "o", "edek", OCEAN, LIGHT),
    ):
        p.rect(x, 51, 89, 38, bg)
        p.text(x + 5, 58, head, 15, color, SERIF, True)
        p.text(x + 84, 58, mid + tail, 14, INK, MONO, True, "right")
        p.text(x + 5, 69, f"{left}    i    c    i    t", 10.9, INK, MONO)
        p.text(x + 5, 78, f"{mid:<2}   e    d    e    k", 10.9, color, MONO, True)
    p.text(14, 99, "Při psaní", 14, INK, SERIF, True)
    p.lines(
        14,
        108,
        [
            "Otoč oběma kotouči na plné d. Velký dojede na 19. Napiš qo, oba pootoč",
            "o půl kruhu na velkou 53 a vrať malý na 3. Ve druhém pokusu začni znovu",
            "na 35 a 3. Pro v vezmi u. Velký dojede na 49. Napiš o a vrať malý na 3.",
            "Zbytek icit dá v obou případech edek. Velký skončí na 61, nebo na 57.",
        ],
        5.6,
        10.3,
    )
    p.text(14, 139, "Při čtení", 14, INK, SERIF, True)
    p.lines(
        14,
        148,
        [
            "Začni opět na 35 a 3. Vidíš q? Otoč oběma na velkou 53. Prázdné d na malém",
            "říká, že máš přečíst d a vzít z textu obě značky qo. Pokud začínáš rovnou o,",
            "najdi o u plného u. V obou případech vrať jen malý kotouč na 3 a pokračuj.",
        ],
        5.6,
        10.3,
    )
    p.bar(14, 168, 196, 168)
    p.text(14, 179, "Co se stane na f108v", 15, INK, SERIF, True)
    p.lines(
        14,
        188,
        [
            "Začni až u čtvrtého slova s oběma trojkami nahoře. Pět písmen biicg dá qokeedy",
            "a nechá velký kotouč právě na 35. Změň jen první písmeno další skupiny.",
        ],
        5.3,
        10,
    )
    p.rect(14, 202, 182, 8, INK)
    for x, s in zip((18, 52, 101, 158), ("Řádek", "Zkušební vstup", "Páté slovo", "Velký po")):
        p.text(x, 206, s, 8.8, "white", bold=True)
    for i, (n, msg, w, last) in enumerate(((8, "u t i i c g", "okeedy", 61), (40, "d t i i c g", "qokeedy", 65))):
        y = 215 + 10 * i
        p.rect(14, y - 5, 182, 10, LIGHT if not i else PALE)
        for x, s in zip((18, 52, 101, 158), (n, msg, w, last)):
            p.text(x, y, s, 10.6, INK, MONO)
    p.lines(
        14,
        240,
        [
            "Šesté slovo už nevyjde. Na řádku 8 by poslední y při tomto vstupu nahradilo qo.",
            "Na řádku 40 by kotouč u prvního q napsal qok, ale v rukopisu stojí qotey.",
        ],
        5.5,
        10,
    )
    p.bar(14, 257, 196, 257)
    p.lines(
        14,
        266,
        [
            "Klíč 33 a domácí poloha 3 vycházejí z projektového pokusu I567. Délku zápisu u q jsem doplnila.",
            "Jde o ukázku vratného postupu. Písmena biicg a obě pokračování mají význam jen v tomto klíči.",
            "Slova dicit a vicit jsem zvolila pro ukázku. Při čtení získáš uicit, protože klíč slučuje v a u.",
            "Podrobné tahy najdeš v souboru fourth.tsv.",
        ],
        4.8,
        8.6,
        GRAY,
    )
    return p


def run(directory):
    write(directory / "fourth.tsv", list(verify()))
    info = {"Title": "Čtvrté slovo", "CreationDate": None, "ModDate": None}
    with PdfPages(directory / "ctvrte-slovo.pdf", metadata=info) as pdf:
        for draw in (witnesses, reading):
            pdf.savefig(draw().fig)


if __name__ == "__main__":
    run(output(__doc__))
