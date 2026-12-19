"""
Two sheets of source evidence. Each crop is a 136-pixel square in
the original orientation. The counts come from source_pairs.
"""

import math
from PIL import Image
from paper import INK
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import LIGHT
from ad_paper import sub
from common import output
from ad_paper import prose
from common import sources
from audit_paper import TEAL
from folio_paper import rows
from wolf_paper import CREAM
from box.sources import paths
from fractions import Fraction
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from matplotlib.backends.backend_pdf import PdfPages


def crop(p, scan, cx, cy, x, y, w):
    axes = p.fig.add_axes([(x - w / 2) / 210, 1 - (y + w) / 297, w / 210, w / 297])
    axes.imshow(scan.crop((cx - 68, cy - 68, cx + 68, cy + 68)), interpolation="none")
    axes.set_axis_off()


def ring():
    p = heading("F57V    /    DRUHÝ PRSTENEC", 1, 2, "PŘEPIS A SNÍMEK", "Sedmnáct míst, osmnáct značek")
    prose(
        p,
        42,
        "Na f57v se čtyřikrát opakuje řada sedmnácti míst. Na desátém je vždy vedle 169",
        "ještě v. V každé čtvrtině tak můžeš počítat osmnáct značek. Tady je jedna řada",
        "v přepisu RemoteFoxe. Čísla 169 až 172 jsou jména tvarů.",
    )
    p.rect(14, 59, 182, 12, LIGHT)
    p.text(105, 65, "o  l  d  r  v  x  k  m  f/p  [169 v]  t  s  170  171  y  e  172", 10.9, INK, MONO, True, "center")
    wheel = sources.wheel.row()
    assert [w.text for w in wheel[8::17]] == ["f", "f", "p", "p"]
    assert [j for j in range(17) if len({c.text for c in wheel[j::17]}) > 1] == [8]
    columns = (4, 9, 10, 12, 17)
    labels = ("r", "f / p", "169 a v", "s / r", "172")
    p.text(14, 82, "Místo", 8.6, GRAY, bold=True)
    for i, (k, label) in enumerate(zip(columns, labels, strict=True)):
        p.text(49 + i * 33, 82, f"{k}.  {label}", 9.25, TEAL, bold=True, align="center")
    cx, cy = sources.wheel.SCAN_CENTRE
    with Image.open(paths.DATA / "scans" / "f57v.jpg") as scan:
        for j in range(4):
            y = 88 + j * 29.5
            p.text(14, y + 13, f"{j*17+1}–{j*17+17}", 9.05, INK, MONO, True)
            for i, k in enumerate(columns):
                item = wheel[17 * j + k - 1]
                a = math.radians((item.start + item.end) / 2)
                x0 = round(cx + 922 * math.sin(a))
                y0 = round(cy - 922 * math.cos(a))
                crop(p, scan, x0, y0, 49 + i * 33, y, 27)
    sub(p, 215, "Co se při dalším oběhu změní?")
    prose(
        p,
        226,
        "V tomto přepisu se v devátém políčku vystřídají f, f, p a p. Ostatní místa mají",
        "ve všech čtyřech řadách stejný popisek. Na dvanáctém místě čte starší přepis r,",
        "RemoteFox tu má s. Všechny čtyři výskyty má označené jako nejisté.",
    )
    prose(
        p,
        249,
        "Písmeno v počítám i ve dvojicích. Na prstencích vyjde zvenčí postupně 3, 8, 2 a 1.",
        "I61 tak opravuje starší součet v I7. Na f3r.9 má ZL navíc vor, IT jen ?or.",
    )
    footer(
        p,
        "MS 408, f57v. Výřezy mají každý 136 × 136 bodů původního snímku a jsou v původní orientaci.",
        "Číslování podle box.sources.wheel.row. V přepisu transliteration se navíc na 16. místě píše jednou I a třikrát c.",
    )
    return p


def small(value):
    return value.replace("@", "").replace(";", "")


def column(folder):
    p = heading("F66R    /    SLOUPEC ZNAČEK", 2, 2, "DVA ÚSEKY PO 17", "Co se opakuje po 17 místech?")
    seq = rows(folder, "column_readings")
    marks = [small(w["remotefox"]) for w in seq]
    assert len(marks) == 34 and [j + 1 for j in range(17) if marks[j] == marks[j + 17]] == [3]
    assert [i + 1 for i, r in enumerate(seq) if r["has_text"] == "0"] == [18, 26]
    prose(
        p,
        42,
        "Vezmi 34 značek ve sloupci na f66r a druhou polovinu napiš pod první. Nech tam",
        "i značky 18 a 26, vedle kterých na papíře není řádek textu. Porovnej horní značku",
        "s dolní. V přepisu RemoteFoxe se shodují jen dvě s na místech 3 a 20.",
    )
    for half in range(2):
        y = 60 + half * 21
        p.rect(14, y, 182, 19, LIGHT if half == 0 else CREAM)
        for j in range(17):
            x = 14 + (j + 0.5) * 182 / 17
            k = half * 17 + j
            if j == 2:
                p.rect(x - 5.3, y, 10.6, 19, PALE)
            p.text(x, y + 5, k + 1, 8.35, GRAY, MONO, False, "center")
            p.text(x, y + 13, marks[k], 10.7, RUST if j == 2 else INK, MONO, True, "center")
    with Image.open(paths.DATA / "scans" / "f66r.jpg") as scan:
        for j, (k, cx) in enumerate(((3, 288), (20, 322), (29, 358), (9, 309), (23, 347), (27, 357))):
            sign = next(w for w in sources.f66r.column() if w.kind == "sign" and w.order == k)
            assert sign.word.locus == seq[k - 1]["loc"]
            x = 27.5 + j * 31
            crop(p, scan, cx, sign.middle, x, 108, 27)
            p.text(x, 141, f"{k}.  {marks[k-1]}", 9.55, TEAL, MONO, True, "center")
    sub(p, 156, "Dvě stejné značky, nebo jedna záměna?")
    prose(
        p,
        167,
        "Na pozici 20 má IT r. Po této jediné změně nezůstane žádná shoda. Když naopak",
        "počítáš f a p jako tutéž značku, přidá se dvojice 16 a 33. Značky 172 a 195 tu nechávám",
        "pod původními čísly, aby šlo porovnat jejich tvary přímo.",
    )
    block(
        p,
        188,
        "Jak často se shoduje aspoň jedna dvojice?",
        [
            "Při přeházení všech 34 značek v 66,2 % případů. Když se přehází jen druhá polovina,",
            "v 63,6 %. Když ji jen posouváš dokola, v 10 ze 17 poloh včetně výchozí. Dvojice s",
            "mě zaujala až po přečtení sloupce. Není z ní důvod vybrat jednu polohu kola.",
        ],
    )
    sub(p, 230, "Kolik položek sloupce najdu někde v řadě na kole?")
    prose(
        p,
        241,
        "Ve starším zápisu 28 z 34. V dnešním čtení 30 z 34, když počítám 169 zvlášť.",
        "Přibyla právě ta dvě s díky spornému dvanáctému místu. Podobnost obou sad znaků",
        "přežije obě čtení. Pořadí z ní nevyčteš.",
    )
    footer(
        p,
        "MS 408, f66r. Přepis RemoteFoxe, kontrola proti ZL, IT a papírovému čtení. Značka 3 je na f66r.18, značka 20 na f66r.35.",
        "Podklady E22, I61, I71. V tabulce počítám místa ve sloupci. Čísla 169, 172 a 195 v dolním řádku každé buňky značí tvary.",
    )
    return p


def run(folder):
    comparison = rows(folder, "column_membership")
    assert [r["hits"] for r in comparison if r["split"] == "1"] == ["28", "27", "29", "30"]
    pairs = rows(folder, "column_pairs")
    assert [round(100 * float(Fraction(r["one_or_more"])), 1) for r in pairs[:2]] == [66.2, 63.6]
    assert pairs[2]["one_or_more"] == "10/17"
    with PdfPages(
        folder / "sedmnact-mist.pdf",
        metadata={"Title": "Sedmnáct míst, osmnáct značek", "CreationDate": None, "ModDate": None},
    ) as pdf:
        for sheet in (ring(), column(folder)):
            pdf.savefig(sheet.fig)
        assert pdf.get_pagecount() == 2


if __name__ == "__main__":
    run(output(__doc__))
