"""Check and illustrate the two Jacopone alignments on f108v."""

from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from common import write
from common import output
from common import latin17
from common import sources
from audit_paper import TEAL
from bodies_next import show
from reading_paper import FIRST
from reading_paper import strip
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from reading_paper import SECOND
from matplotlib.backends.backend_pdf import PdfPages

BOOK = "italian_jacopone_da_todi_laude_1490"


def words():
    n = 0
    for row in sources.corpora.words("italian", tokenizer="model", only=BOOK):
        for w in row:
            letters = bytes(latin17.fold(w))
            if 192969 <= n < 192985 or 193057 <= n < 193073:
                yield {"at": n, "word": w, "input": show(letters)}
            if n > 193073:
                return
            n += len(letters)


def verify(directory):
    raw = list(words())
    assert [r["word"] for r in raw] == ["amore", "amore", "amore", "tanto", "morire", "amor", "amore", "tanto"]
    text = {r["at"] + i: c for r in raw for i, c in enumerate(r["input"])}
    cases = [(i, r) for i, r in enumerate(read_tsv(directory / "route_wheel.tsv"), 1) if r["reason"] == "zero"]
    assert sum(int(r["count"]) for i, r in cases) == 256
    assert all(r["book"] == BOOK and r["local"] == "3" and r["with38"] == "0" for i, r in cases)
    moves = read_tsv(directory / "route_traces.tsv")
    for case, _ in cases:
        panel = [r for r in moves if int(r["case"]) == case]
        assert [int(r["at"]) for r in panel[2:8]] == [192974, 192977, 192982, 193063, 193067, 193070]
        assert [
            "".join(text[j] for j in range(p - 1, p + len(r["body"]))) for r in panel[2:8] for p in (int(r["at"]),)
        ] == ["eam", "ore", "ore", "eamo", "ram", "ore"]
    for p, s in ((192973, "e" + "amo" + "reamo" + "ret"), (193062, "e" + "amor" + "amo" + "ret")):
        assert "".join(text[j] for j in range(p, p + len(s))) == s
    for reading in ("zl", "it", "remotefox"):
        fol = sources.page("f108v", reading=reading)
        for line, k, expected in (
            (38, 1, "qokeedy qokeedy chey qokeedy qokedy"),
            (40, 2, "qokeedy qokeedy qokeedy qotey"),
        ):
            seq = [t.written for t in fol.words() if t.locus == f"f108v.{line}"]
            assert " ".join(seq[k : k + len(expected.split())]) == expected
    write(directory / "amore.tsv", raw)


def page():
    p = Sheet()
    p.text(14, 11, "F57V    /    JEDEN LIST K PAPÍROVÉMU KOLU", 8, TEAL, bold=True)
    p.text(196, 11, "JACOPONE DA TODI    /    F108V", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    p.text(14, 29, "Amor, amore a jeden tah navíc", 21.6, INK, SERIF, True)
    p.lines(
        14,
        40,
        [
            "Když v rukopisu vidíš q, přilož prst těsně za tah, který ho napsal. Teď postupuj až",
            "za další takový tah. V obou případech stojíš na q z qokar. V řadě sedmnácti míst",
            "ses musel vrátit na začátek. Zkus to na dvou řádcích a na jedné italské básni.",
        ],
        5,
        9.55,
    )
    p.text(14, 59, "f108v.40    /    slova 3–6", 9.6, TEAL, MONO, True)
    p.text(196, 59, "… morire amor amore tanto …", 10.1, GRAY, SERIF, align="right")
    window(p, "f108v", SECOND, 14, 63, 182)
    strip(p, 90, "qokeedy qokeedy qokeedy qotey", "eamo ram ore t…", (47, 46, 46, 43))
    p.text(14, 118, "f108v.38    /    slova 2–5", 9.6, TEAL, MONO, True)
    p.text(196, 118, "… amore amore amore tanto …", 10.1, GRAY, SERIF, align="right")
    window(p, "f108v", FIRST, 14, 122, 182)
    strip(p, 151, "qokeedy qokeedy chey qokeedy", "eam ore am ore", (50, 49, 32, 51), 2)
    p.lines(
        14,
        175,
        [
            "Dole v políčkách je zkušební vstup. Obě úvodní e patří předchozímu italskému slovu.",
            "Vždycky je vynech. Na konci přiber t z tanto, které zahajuje další q. Na řádku 38",
            "je to začátek slova qokedy těsně vpravo za výřezem. Takhle vyjdou návraty.",
        ],
        5,
        9.4,
    )
    for i, (tag, values) in enumerate((("ř. 40", ("amor", "amo", "ret")), ("ř. 38", ("amo", "reamo", "ret")))):
        y = 193 + i * 10.8
        p.text(14, y + 5.1, tag, 9.6, GRAY, MONO, True)
        for j, s in enumerate(values):
            x = 40 + j * 52.1
            p.rect(x, y, 51.25, 10, LIGHT if i + j != 2 or j == 2 else PALE)
            p.text(x + 25.6, y + 5.2, s, 12, TEAL if s != "reamo" else RUST, MONO, True, "center")
    for i, (mark, s) in enumerate(
        (
            ("r", "Vrací tě amor i amo. Samotné r tedy nechává ukazatel na místě."),
            ("re", "Vrací tě reamo i amo. Také re má dohromady nulový posun."),
            ("t", "Vrací tě ret. Odečti re. Nulový posun potřebuje i t."),
        )
    ):
        y = 224 + i * 8
        p.text(16, y, mark, 10.6, RUST, MONO, True)
        p.text(31, y, s, 9.45)
    p.lines(
        14,
        250,
        [
            "Na jediném místě by musela stát dvě různá písmena. Ani jiné pořadí abecedy, ani jiná",
            "čtvrtina to nespraví. Pro úsek mezi q na řádku 40 přitom vyšly tři možné sady posunů.",
        ],
        5,
        9.35,
    )
    footer(
        p,
        "Beinecke MS 408, f108v. Laude, italský korpus, pozice 192 973 a 193 062 po převodu do latin17.",
        "Pokus předpokládá společný obrat, návrat vnitřku a jeden pevný posun na písmeno. Význam slov rukopisu neznám.",
    )
    return p


def run(directory):
    verify(directory)
    with PdfPages(
        directory / "amor-amore.pdf",
        metadata={"Title": "Amor, amore a jeden tah navíc", "CreationDate": None, "ModDate": None},
    ) as pdf:
        pdf.savefig(page().fig)
    print("Both readings, the Italian words and the three return strings checked.")


if __name__ == "__main__":
    run(output(__doc__))
