"""Make a printable Czech worksheet for the illustrative I567 key 33 with variable q length."""

import math
import matplotlib
from common import output
from examples import HOME
from examples import RULE
from examples import deck_table
from return_reader import NAMES
from return_reader import decks
from examples import local_lines
from return_reader import stroke
from examples import control_text
from matplotlib.figure import Figure
from matplotlib.patches import Circle
from matplotlib.patches import Polygon
from matplotlib.patches import Rectangle
from matplotlib.backends.backend_pdf import PdfPages

INK = "#162c33"
OCEAN = "#046962"
RUST = "#973f26"
GRAY = "#51626a"
FINE = "#c1cfce"
LIGHT = "#e9f4f0"
PALE = "#f9ece1"
SERIF = "DejaVu Serif"
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"
ORDER = tuple((2 * i + 2) % 68 + 1 for i in range(34))
OUTER = 73
INNER = 55
HOME_NUMBER = HOME + 1
matplotlib.rcParams["pdf.fonttype"] = 42


class Sheet:
    def __init__(self):
        self.fig = Figure(figsize=(210 / 25.4, 297 / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1], xlim=(0, 210), ylim=(297, 0))
        self.ax.set_axis_off()

    def text(self, x, y, value, size=10, color=INK, font=SANS, bold=False, align="left", rotation=0):
        self.ax.text(
            x,
            y,
            str(value),
            fontsize=size,
            color=color,
            family=font,
            fontweight="bold" if bold else "normal",
            ha=align,
            va="center",
            rotation=rotation,
            rotation_mode="anchor",
            parse_math=False,
        )

    def bar(self, x, y, x2, y2, color=FINE, width=0.6):
        self.ax.plot((x, x2), (y, y2), color=color, lw=width, solid_capstyle="butt", zorder=1)

    def circle(self, x, y, r, fill="none", edge=INK, width=0.6):
        self.ax.add_patch(Circle((x, y), r, facecolor=fill, edgecolor=edge, linewidth=width))

    def rect(self, x, y, w, h, fill):
        self.ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor="none"))

    def cross(self, x, y):
        self.circle(x, y, 1.8, "white", GRAY, 0.5)
        self.bar(x - 3, y, x + 3, y, INK)
        self.bar(x, y - 3, x, y + 3, INK)

    def header(self, number, label):
        self.text(14, 11, "F57V     /     PAPÍROVÝ POKUS", 8, OCEAN, bold=True)
        self.text(196, 11, f"{label}     /     {number} ze 3", 8, GRAY, align="right")
        self.bar(14, 16, 196, 16)

    def lines(self, x, y, lines, leading=5.1, size=10, color=INK):
        for i, line in enumerate(lines):
            self.text(x, y + i * leading, line, size, color)


def table(page, y, cols, labels, records):
    page.rect(14, y - 4, 182, 8, INK)
    for x, label in zip(cols, labels):
        page.text(x, y, label, 8.2, "white", bold=True)
    for i, record in enumerate(records):
        v = y + 8.5 * (i + 1)
        if i % 2 == 0:
            page.rect(14, v - 4.25, 182, 8.5, LIGHT)
        for x, value in zip(cols, record):
            page.text(x, v, value, 10, INK, MONO)
    page.bar(14, v + 4.25, 196, v + 4.25)


def instructions():
    sheet = Sheet()
    sheet.header(1, "NÁVOD")
    sheet.text(14, 29, "Dvakrát qokm", 25, INK, SERIF, True)
    sheet.text(14, 42, "Zapiš latinské beate. První qokm přečteš jako be, druhé jako ate.", 12)

    for x, w, fill, color, columns in (
        (14, 80, LIGHT, OCEAN, [(36, "b", "qok"), (73, "e", "m")]),
        (96, 100, PALE, RUST, [(113, "a", "qo"), (146, "t", "k"), (179, "e", "m")]),
    ):
        sheet.rect(x, 51, w, 24, fill)
        for mid, letter, unit in columns:
            sheet.text(mid, 57.5, letter, 14, color, SERIF, True, "center")
            sheet.text(mid, 68, unit, 16, INK, MONO, True, "center")

    sheet.text(14, 85, "Příprava", 13, INK, SERIF, True)
    sheet.lines(
        14,
        93,
        [
            "Vytiskni listy A4 jednostranně ve stejném měřítku. Vystřihni oba kotouče z listu 2.",
            "Na podložku z listu 3 polož nejprve velký kotouč, pak malý. Spoj středy nýtkem",
            "nebo papírovým spojovačem. Obě trojky nastav pod šipku. Podložka zůstává stát.",
        ],
    )

    sheet.text(14, 114, "Zápis", 13, INK, SERIF, True)
    sheet.lines(
        14,
        122,
        [
            "Na malém kotouči najdi vstupní písmeno v plném kolečku. Otáčej oběma kotouči",
            "společně, až bude písmeno pod šipkou. Podívej se na číslo na velkém kotouči.",
        ],
    )
    for i, (tag, rule) in enumerate(
        (
            ("53", "Napiš qok."),
            ("19", "Napiš qo. Pak otoč oběma ještě o půl otáčky na 53."),
            ("Jinde", "Opiš značku pod plným kolečkem, třeba m pro e."),
        )
    ):
        sheet.text(14, 135 + i * 6, tag, 10, OCEAN, bold=True)
        sheet.text(33, 135 + i * 6, rule, 10)
    sheet.text(
        14, 155, "Velký kotouč přidrž. Jen malý vrať trojkou pod šipku. Pokračuj dalším písmenem.", 10, INK, bold=True
    )

    sheet.text(14, 166, "Kontrola pěti tahů", 13, INK, SERIF, True)
    trail = control_text()
    table(
        sheet,
        176,
        (18, 43, 76, 108, 140, 170),
        ("Vstup", "Před", "Plná pozice", "Dopad", "Zápis", "Po"),
        [(s.input, s.before, s.primary, s.landed, s.wrote, s.after) for s in trail],
    )

    sheet.text(14, 233, "Čtení spojeného qokmqokm", 13, INK, SERIF, True)
    sheet.lines(
        14,
        241,
        [
            "Vrať oba kotouče na 3. Při q otoč oběma na vnější 53. Pod šipkou přečti písmeno.",
            "Je v plném kolečku? Odeber qok. Je v prázdném? Odeber jen qo. Případné k zůstane.",
            "U ostatních značek najdi značku pod plným kolečkem a přitoč ho oběma kotouči",
            "pod šipku. Přečti písmeno. Při dopadu na 19 či 53 tento běžný tah neplatí.",
            "Po každém písmenu vrať jen malý kotouč na 3. Ber aiin, al, ar, ch a sh vcelku.",
        ],
        5.15,
        9.8,
    )
    sheet.bar(14, 270, 196, 270)
    sheet.lines(
        14,
        276,
        [
            "Zkušební klíč 33 z I567 s upraveným opisem qokar. Písmena předlohy jsou přiřazená pro pokus.",
            "Příklad beate pochází z latinského srovnávacího textu. Čtení rukopisu zůstává otevřené.",
        ],
        4.6,
        8.6,
        GRAY,
    )
    return sheet


def point(cy, r, theta):
    return 105 + r * math.sin(math.radians(theta)), cy - r * math.cos(math.radians(theta))


def label(sheet, cy, r, angle, value, size, colour=INK, font=SANS, bold=False):
    x, y = point(cy, r, angle)
    sheet.text(x, y, value, size, colour, font, bold, "center", -angle)


def rotor(sheet, cy, r, inner):
    sheet.circle(105, cy, r, "white", INK, 0.95)
    by_pos = {v[slot]: (v, slot == "primary") for v in deck_table() for slot in ("primary", "opposite")}
    delta = 360 / len(ORDER)
    for j, p in enumerate(ORDER):
        angle = j * delta
        left = angle - delta / 2
        sheet.bar(*point(cy, r - 16.5, left), *point(cy, r - 0.8, left), FINE, 0.4)
        if not inner:
            if p in (3, 19, 53):
                sheet.circle(*point(cy, 65, angle), 5.8, PALE if p == 19 else LIGHT, RUST if p == 19 else OCEAN, 0.65)
            label(sheet, cy, 66 if p in (3, 19, 53) else 65, angle, p, 10.2, INK, MONO, True)
            if p in (19, 53):
                label(sheet, cy, 61.9, angle, "qo" if p == 19 else "qok", 8.0, RUST if p == 19 else OCEAN, MONO, True)
            continue

        record, primary = by_pos[p]
        label(sheet, cy, 52.4, angle, p, 7.3, OCEAN if p == 3 else GRAY, MONO, p == 3)
        sheet.circle(*point(cy, 47, angle), 3.35, OCEAN if primary else "white", OCEAN if primary else GRAY, 0.75)
        label(sheet, cy, 47, angle, record["letter"], 11, "white" if primary else INK, SERIF, True)
        if primary:
            label(sheet, cy, 40.5, angle, record["ordinary"], 7.6, INK, MONO, True)

    sheet.circle(105, cy, r - 16.7, edge=FINE)
    sheet.cross(105, cy)
    sheet.text(105, cy - 14, "Malý kotouč" if inner else "Velký kotouč", 14, INK, SERIF, True, "center")
    sheet.text(105, cy - 7, "PÍSMENA" if inner else "POLOHA", 7.5, OCEAN, SANS, True, "center")
    if inner:
        sheet.text(105, cy + 10, "Po tahu vrať", 10, align="center")
        sheet.text(105, cy + 16, "trojku pod šipku.", 10, align="center")
    else:
        sheet.text(105, cy + 11, "Na tento kotouč polož malý.", 10, align="center")
        sheet.text(105, cy + 17, "Spoj je s podložkou v místě křížku.", 10, align="center")


def cutouts():
    sheet = Sheet()
    sheet.header(2, "VYSTŘIHNI PO OBVODU")
    rotor(sheet, 92, OUTER, False)
    rotor(sheet, 225, INNER, True)
    sheet.text(
        14, 285, "Na obou kotoučích je vyznačena každá druhá poloha z 68. Používají se pouze lichá čísla.", 8.5, GRAY
    )
    return sheet


def base():
    sheet = Sheet()
    sheet.header(3, "PODLOŽKA")
    sheet.text(105, 22, "PEVNÁ ŠIPKA", 8, INK, bold=True, align="center")
    sheet.ax.add_patch(Polygon([(101.7, 26), (108.3, 26), (105, 32)], closed=True, color=INK))
    sheet.circle(105, 106, OUTER, edge=FINE, width=1)
    sheet.circle(105, 106, INNER, edge=FINE)
    sheet.cross(105, 106)
    sheet.text(105, 91, "Polož sem kotouče", 17, INK, SERIF, True, "center")
    sheet.text(105, 121, "Při každém novém příkladu začni oběma trojkami nahoře.", 9, GRAY, align="center")

    sheet.text(14, 190, "Dvě stejná slova na f66r", 17, INK, SERIF, True)
    sheet.text(14, 200, "Začni na 3. Přejdi z řádku tabulky na další bez přestavení velkého kotouče.", 10)
    data = list(local_lines())
    rows = []
    for j in range(1, 5):
        steps = [s for s in data if s["line"] == "f66r.54" and s["word"] == j]
        rows.append(
            (
                steps[0]["spelling"],
                steps[0]["before"],
                "".join(s["input"] for s in steps),
                " ".join(s["wrote"] for s in steps),
                steps[-1]["after"],
            )
        )
    table(sheet, 211, (18, 52, 80, 113, 179), ("Zápis", "Před", "Vstup", "Jednotlivé tahy", "Po"), rows)
    sheet.lines(
        14,
        258,
        [
            "Při prvním qokeody přijede g z 49 rovnou na 53. Opíšeš qok jedním tahem.",
            "Podruhé přijede o ze 43 na 19. Opíšeš jen qo a po půlotáčce přidá t samostatné k.",
        ],
        5.5,
        9.7,
    )
    sheet.bar(14, 271, 196, 271)
    sheet.lines(
        14,
        277,
        [
            "Ukázku jsem vybrala podle známého řádku. Písmena vlevo od tahů mají význam jen v tomto klíči.",
            "Pokus přečte celý řádek f66r.54. Na f66r.55 při stejném startu narazí na o ve třetím slově okeody.",
        ],
        4.7,
        8.5,
        GRAY,
    )
    return sheet


def check_rotors():
    marks = {v[slot]: (v, slot == "primary") for v in deck_table() for slot in ("primary", "opposite")}
    assert set(marks) == set(ORDER) and ORDER[0] == HOME_NUMBER
    for j, current in enumerate(ORDER):
        for rec in deck_table():
            landed = ORDER[(j + ORDER.index(rec["primary"])) % 34]
            actual = rec["primary"]
            out = rec["ordinary"]
            after = landed
            if landed in (19, 53):
                out = "qo" if landed == 19 else "qok"
                after = 53
                actual = ORDER[(ORDER.index(53) - j) % 34]
                item, main = marks[actual]
                assert item == rec and main == (landed == 53)
            physical = stroke(decks()[33], HOME, current - 1, NAMES.index(rec["letter"]), RULE)
            assert (out, after, landed, actual) == (physical.wrote, physical.after, physical.landed, physical.actual)
    print("Verified 578 physical letter positions against the printable dials.")


def run(directory):
    check_rotors()
    with PdfPages(
        directory / "qok-paper.pdf", metadata={"Title": "Dvakrát qokm", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for page in (instructions, cutouts, base):
            pdf.savefig(page().fig)


if __name__ == "__main__":
    run(output(__doc__))
