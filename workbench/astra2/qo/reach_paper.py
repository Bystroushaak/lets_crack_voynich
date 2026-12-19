"""
An illustrated local obstruction on f9v.1. Separate the continuous sector test from the table test.
"""

import math
from paper import INK
from paper import GRAY
from paper import MONO
from paper import RUST
from paper import LIGHT
from paper import SERIF
from ad_paper import sub
from common import output
from ad_paper import prose
from audit_paper import DARK
from audit_paper import TEAL
from folio_paper import rows
from wolf_paper import table
from folio_paper import heading
from pointer_paper import block
from triple_paper import footer
from triple_paper import window
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 4
LEFT = 229.025
SPAN = 101.625
RIGHT = 356.5875


def page(n, section, title):
    return heading("F57V   /   DOSAH ŠIPEK", n, SIZE, section, title)


def first():
    p = page(1, "F9V.1", "Před kterým q se musíš zastavit")
    prose(
        p,
        41,
        "Na f9v.1 se podívej na šesté a sedmé slovo. V prvním jsou dvě p, v dalším f.",
        "Přepisy ZL a IT tu čtou stejně. Tato dvě slova stačí na zkoušku kola.",
    )
    window(p, "f9v", (320, 266, 1310, 355), 14, 54, 182)
    p.text(105, 79, "fochor oporody opy shor daiin qopchypcho qofol shol cfhol daiin", 9.75, INK, MONO, True, "center")
    p.rect(14, 88, 182, 21, LIGHT)
    for x, w in ((96, "qopchypcho"), (111, "qofol")):
        p.text(x, 98, w, 19.5, TEAL, MONO, True, "right" if x == 96 else "left")
    p.bar(103.5, 91, 103.5, 106, DARK, 1.3)
    sub(p, 122, "Jaké kolo zkouším")
    prose(
        p,
        132,
        "Na druhém kruhu f57v je čtyřikrát po 17 místech. Zvolíš písmeno předlohy,",
        "jeho políčko přivedeš k pevné rysce a u aktivní šipky opíšeš jeden až tři znaky",
        "z vnějšího kruhu po směru hodin. Pak přijde další ze čtyř růžových šipek.",
        "Šipky v tomto pokusu leží u čtyř v. Jsou součástí výkladu kresby.",
    )
    block(
        p,
        160,
        "Když čtvrtina s písmeny postupuje spolu se šipkou",
        [
            "Všechny tahy vybíráš z téhož výseku. Ať ho nastavíš kamkoli, nedáš do něj",
            "zároveň q a f. V druhém slově potřebuješ obojí. Důkaz na straně 2.",
        ],
    )
    block(
        p,
        191,
        "Když vybíráš písmena pořád z jedné čtvrtiny",
        [
            "V první části se dostaneš až k poslednímu o. To už musíš připsat jako součást",
            "delšího tahu. Žádné jeho pokračování nezačíná na q. Rozpis na straně 3.",
        ],
        True,
    )
    prose(
        p,
        230,
        "Tady nevynucuji latinu, jméno jediného políčka ani předlohu. Začátek i konec výřezu",
        "může ležet uvnitř tahu. Při dokončeném tahu v mezeře smíš začít na libovolné šipce.",
        "Můžeš i psát přes mezeru. Tu však nelze použít k přerušení rozdělaného tahu.",
    )
    footer(
        p,
        "Snímek MS 408, f9v.1. Základní výpočet používá 11 148 nastavení studie I586. Obojí ch a sh beru po jednom.",
        "Závěr se týká popsaných pohybů a jediného nastavení. Neplatí automaticky pro jiné použití obrázku.",
    )
    return p


def angular(p, x, y, r, start, end, color, width):
    angles = [math.radians(start + (end - start) * i / 240) for i in range(241)]
    p.ax.plot(
        [x + r * math.sin(a) for a in angles],
        [y - r * math.cos(a) for a in angles],
        color=color,
        lw=width,
        solid_capstyle="butt",
    )


def second():
    p = page(2, "POHYBLIVÁ ČTVRTINA", "Proč se q a f minou")
    prose(
        p,
        41,
        "Když přejdeš o čtvrtinu dál se šipkou i s abecedou, oba pohyby se z velké části",
        "odečtou. Kvůli nepravidelnosti kresby zůstane malý rozdíl. Změřila jsem ho pro",
        "všech 68 možností, včetně nejvzdálenějších okrajů.",
    )
    x = 62
    y = 108
    p.circle(x, y, 38, "white", "#ccd4d3", 5)
    for s, e in ((RIGHT, 366.8875), (25.4875, 47.125), (50.9875, 71.5375)):
        angular(p, x, y, 38, s, e, RUST, 8.5)
    angular(p, x, y, 38, 214.7125, LEFT, DARK, 8.5)
    angular(p, x, y, 30, LEFT, LEFT + SPAN, TEAL, 6.6)
    angular(p, x, y, 30, LEFT + SPAN, RIGHT, RUST, 6.6)
    for a in (LEFT, LEFT + SPAN, RIGHT):
        rad = math.radians(a)
        p.bar(x + 24 * math.sin(rad), y - 24 * math.cos(rad), x + 43 * math.sin(rad), y - 43 * math.cos(rad), DARK, 0.8)
    for a, c in ((221, "q"), (3, "f"), (35, "f"), (61, "f")):
        p.text(
            x + 46 * math.sin(math.radians(a)),
            y - 46 * math.cos(math.radians(a)),
            c,
            12,
            DARK if c == "q" else RUST,
            MONO,
            True,
            "center",
        )
    p.text(x, y - 3, "chybí", 9, GRAY, align="center")
    p.text(x, y + 5, "25,94°", 15.6, RUST, SERIF, True, "center")
    p.text(112, 69, "Jak číst nákres", 12.3, INK, SERIF, True)
    p.lines(
        112,
        80,
        [
            "Na obvodu jsou všechna místa,",
            "odkud by šlo dosáhnout na q",
            "nebo na některé ze čtyř f.",
            "Dvě oblasti pro f se překrývají.",
        ],
        5.05,
        9.25,
    )
    p.bar(112, 107, 122, 107, TEAL, 5)
    p.text(126, 107, "Nejširší výsek", 9.65, TEAL, bold=True)
    p.lines(
        112,
        117,
        [
            "Zeleně je 101,625°. Začínám na",
            "nejvýhodnějším okraji pro q.",
            "K nejbližšímu f ani tak nedojdu.",
            "Kratší cesta měří 127,5625°.",
        ],
        5.05,
        9.25,
    )
    table(
        p,
        161,
        (41, 81, 126, 171),
        ("Čtvrtina vůči šipce", "Shodná", "O jednu dál", "Protilehlá"),
        [("Šířka", "92,325°", "100,425°", "101,625°")],
        9,
        (1,),
    )
    prose(
        p,
        187,
        "Čtvrtá možnost dává 97,15°. Místo přesného opisu dovolím vzít kterýkoli znak",
        "až tři místa vlevo i vpravo od nejbližšího středu. Zahrnu tím i posun přes mezeru.",
        "Pro q stačí mířit mezi 214,7125° a 229,025°. Nejbližší oblast pro f začíná na 356,5875°.",
    )
    window(p, "f66r", (265, 1207, 1227, 1329), 14, 209, 111)
    p.text(133, 214, "f66r.63", 9.7, TEAL, MONO, True)
    p.text(133, 222, "pchof  …  qotar", 10.9, INK, MONO, True)
    prose(
        p,
        236,
        "Na f66r.63 je f už na konci prvního slova a q na začátku třetího. Počítám jen",
        "samostatné f. Na f66r.60 se v p a f přepisy rozcházejí, ten příklad nepotřebuji.",
    )
    footer(
        p,
        "Polohy jsou úhly na snímku. Nula je nahoře. Beru střed podle krajních úhlů každé značky.",
        "Shoda stránky, řádku, čísla slova i znění v ZL a IT dává 31 slov s q a f na 29 stranách.",
    )
    return p


def third():
    p = page(3, "PEVNÁ ČTVRTINA", "Proč za posledním o nemůže být q")
    prose(
        p,
        41,
        "Nech písmena ve stejné čtvrtině a měň jen šipku. Teď můžeš dosáhnout na q i f.",
        "Při každém tahu smíš zvolit délku znovu. Stačí, aby čtenář z opsaných značek",
        "poznal jediné z jeho 17 vstupních políček pod danou šipkou.",
    )
    sub(p, 66, "Co všechno může pokračovat po qopchypcho")
    table(
        p,
        75,
        (36, 73, 118, 169),
        ("Úhel", "Čtvrtina", "Začátek opisu", "Po koncovém o"),
        [
            ("321,9°", "1", "nejbližší", "d  f  r"),
            ("322,0°", "1", "nejbližší", "d  f  r"),
            ("134,3°", "3", "přes mezeru", "d  f  k  s"),
        ],
        9,
    )
    prose(
        p,
        121,
        "Z 2 884 nastavení s pevnou čtvrtinou dovolí první slovo jen tato tři. Ve všech",
        "jdeš proti směru hodin ze šipky 4 na 3, 2, 1 a zase 4. Při posledním o jsi na dvojce.",
    )
    p.rect(14, 137, 182, 28, LIGHT)
    for i, (pointer, ink) in enumerate(
        zip((4, 3, 2, 1, 4, 3, 2), ("qo", "p", "ch", "y", "p", "ch", "o…"), strict=True)
    ):
        x = 27 + 26 * i
        p.text(x, 144, pointer, 9.5, GRAY, MONO, True, "center")
        p.text(x, 155, ink, 13.3, RUST if i == 6 else DARK, MONO, True, "center")
    prose(
        p,
        175,
        "Při 321,9° ukazuje na šipce 2 k písmenu o několik cest. Políčko 4 nabízí of a ofo,",
        "políčko 8 nabízí or a ork, políčko 16 nabízí od a ods. Samotné o by čtenáři neřeklo,",
        "na které políčko sáhnout. Tohle je důvod, proč opis musí pokračovat.",
    )
    block(
        p,
        199,
        "Na řádku následuje qofol.",
        [
            "Za prvním o po pch by tedy mělo přijít q. Do žádné z nabídek se nevejde.",
            "Volná výměna šipky mezi slovy nepomůže, protože tah tu ještě neskončil.",
        ],
        True,
    )
    prose(
        p,
        237,
        "Pro jistotu jsem nechala na obou koncích výřezu kusy neznámých tahů.",
        "Po vnitřní mezeře smíš začít znovu i pokračovat. Na těchto třech tabulkách",
        "jsem zkusila za poslední o připsat postupně každý znak z vnějšího kruhu.",
    )
    footer(
        p,
        "Počítám všechny volby v původní mřížce I586. V 8 264 dalších nastaveních se čtvrtina pohybuje se šipkou.",
        "Posun přes mezeru vezme další znak, pokud míříš za poslední střed slova do prázdného místa mezi slovy.",
    )
    return p


def fourth():
    p = page(4, "KONTROLY", "Co kdyby f a p splývala")
    prose(
        p,
        41,
        "Podruhé si smíš každé f a p zvolit podle potřeby. Nemusíš říct, podle čeho by to",
        "písař poznal. Dokonce nechám čtenáři původní rozlišení obou značek v tabulkách.",
    )
    table(
        p,
        56,
        (79, 151, 179),
        ("Výřez f9v.1", "Přesně", "f či p"),
        [
            ("qopchypcho qofol", 0, 25),
            ("daiin qopchypcho qofol", 0, 10),
            ("daiin qopchypcho qofol shol", 0, 2),
            ("shor daiin qopchypcho qofol shol", 0, 0),
        ],
        9,
        (3,),
    )
    sub(p, 114, "Na dvou místech se čtyři slova opravdu vejdou")
    p.text(105, 126, "da·iin     qo·p·ch·ypch·o     qo·p·o·l     sh·o·l", 11.6, TEAL, MONO, True, "center")
    prose(
        p,
        138,
        "Při 16,9° a 17,0° vyjde třetí slovo jako qopol. Když před daiin přidáš skutečné shor,",
        "obě možnosti ztroskotají. Koncové r lze dokončit jen připsáním a nebo o. Potřebuješ d.",
    )
    block(
        p,
        158,
        "Při zpřesnění úhlů se závěr o pěti slovech mění.",
        [
            "Pět slov někde projde. Prvních osm při čitelných tazích neprojde ani po povolení f/p.",
            "Samotná dvojice s doslovným f zůstane pro úplnou tabulku nemožná.",
        ],
        True,
    )
    sub(p, 195, "Dvě další zkoušky bez úplné tabulky")
    prose(
        p,
        205,
        "Povolím i polohy, kde pro některá písmena chybí použitelný tah. Pokud má každý",
        "skutečně opsaný tah pořád určit jedno políčko, prvních osm slov s volným f/p selže.",
        "Když pustím i nerozlišitelné tahy, osm slov s doslovným f stále selže. Obě úlevy",
        "dohromady už dovolují průchod. Takto volná zkouška žádné čtení sama neposkytuje.",
    )
    p.rect(14, 234, 182, 18, LIGHT)
    p.text(105, 243, "fochor  oporody  opy  shor  daiin  qopchypcho  qofol  shol", 10, INK, MONO, True, "center")
    footer(
        p,
        "V původním měření mohou změny nastat po 0,0125°. Zkouším všechny hranice i body mezi nimi.",
        "Vedle obou pravidel I586 jsem prošla i zásah přímo do znaku s volbou nejbližšího středu v mezeře.",
    )
    return p


def check(folder):
    assert math.isclose(RIGHT - LEFT - SPAN, 25.9375)
    sample = rows(folder, "reach_pair")
    assert len(sample) == 11148 and sum(r["kind"] == "follow" for r in sample) == 8264
    assert [sum(int(r["merged_" + t]) for r in sample) for t in ("pair", "left", "both", "shor")] == [25, 10, 2, 0]
    assert not any(int(r["literal_pair"]) for r in sample)
    assert [r["next"] for r in rows(folder, "reach_tails")] == ["d f r", "d f r", "d f k s", "a o", "a o"]
    text = [r for r in rows(folder, "reach_words") if r["zl"] == r["it"] == "1"]
    assert len(text) == 31 and len({r["line"].split(".")[0] for r in text}) == 29
    for r in rows(folder, "reach_fine_summary"):
        if r["table"] == "unique" or r["merge"] == "0":
            assert int(r["begin"]) == 0
        if r["table"] == "unique" and r["merge"] == "0" and r["scope"] == "good":
            assert int(r["pair"]) == 0
    assert [float(r["raw"]) for r in rows(folder, "reach_grid") if r["kind"] == "follow" and r["rule"] == "pair"] == [
        92.325,
        100.425,
        101.625,
        97.15,
    ]


def run(folder):
    check(folder)
    with PdfPages(
        folder / "kam-dosahne-sipka.pdf", metadata={"Title": "Kam dosáhne šipka", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for builder in (first, second, third, fourth):
            pdf.savefig(builder().fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
