"""
Show two impossibility tests, the hand movement, the surviving eight-mark placement and its failure.
"""

from paper import INK
from paper import FINE
from paper import GRAY
from paper import MONO
from paper import PALE
from paper import RUST
from paper import SANS
from paper import LIGHT
from paper import SERIF
from paper import Sheet
from paper import label
from paper import point
from ad_paper import sub
from common import output
from eight_hands import A
from eight_hands import B
from ad_paper import prose
from audit_paper import TEAL
from wolf_paper import table
from audit_paper import CREAM
from wolf_paper import RADIUS
from eight_hands import STRIPS
from line40_paper import arrow
from triple_paper import footer
from triple_paper import window
from bodies_next import read_tsv
from matplotlib.backends.backend_pdf import PdfPages

SIZE = 7
ROW84 = (1549, 1140, 2254, 1232)
ROW114 = (1834, 1106, 2545, 1189)
ROW107 = (1808, 514, 2423, 624)
FOUR_Y = ((1807, 546, 2367, 1106), (2072, 1553, 2632, 2113), (1117, 1795, 1677, 2355), (769, 919, 1329, 1479))
DIGITS = ("o", "k", "e", "y", "d", "t", "ch", "l")


def page(n, kind, title=""):
    p = Sheet()
    p.text(14, 11, "F57V    /    KDY MUSÍ PŘIJÍT Q", 8, TEAL, bold=True)
    p.text(196, 11, f"{kind}     /     {n} ZE {SIZE}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    if title:
        p.text(14, 29, title, 21.5, INK, SERIF, True)
    return p


def strip(p, y, folio, rect, which):
    p.text(14, y, which, 9.3, TEAL, MONO, True)
    p.text(196, y, STRIPS[which], 10, INK, MONO, True, "right")
    window(p, folio, rect, 14, y + 4.4, 182)


def attempt(p, y, cut, sequence, blocked, rest, label_text):
    p.rect(14, y, 182, 23, CREAM)
    p.text(18, y + 6, "Vezmi " + cut, 9.25, TEAL, bold=True)
    p.text(192, y + 6, label_text, 9.0, GRAY, align="right")
    step = 12.4 * 0.352778 * 0.60205
    x = 18
    for part, col, bold in (
        (cut + "  ", TEAL, True),
        (sequence, INK, False),
        (blocked, RUST, True),
        (rest, GRAY, False),
    ):
        if col == RUST:
            p.rect(x - 0.35, y + 11.2, len(part) * step + 0.7, 8.5, PALE)
            p.bar(x - 0.25, y + 19.5, x + len(part) * step + 0.25, y + 19.5, RUST, 1.3)
        p.text(x, y + 15.2, part, 12.4, col, MONO, bold)
        x += step * len(part)


def opening():
    p = page(1, "DVA POKUSY", "Dvakrát mě zastavilo k")
    prose(
        p,
        41,
        "Představ si, že při psaní každého písmene najdeš na kolečku jeho značku. Když je",
        "zrovna pod šipkou, místo ní musíš začít znakem q. Čtenář se na stejném místě",
        "může zarazit. V rukopisu vidí k, ale kolečko tam dovoluje už jen q.",
    )
    strip(p, 63, "f84v", ROW84, "f84v.13")
    sub(p, 103, "Kde skončil první tah")
    prose(
        p,
        113,
        "Na kolečku A nastav pod šipku d. První tah už máš za sebou. Zkus dvě možnosti,",
        "kolik jsi jím napsal. Podtržené k je první místo, kde čtení selže.",
    )
    attempt(p, 127, "q", "otedy do", "k", "edy dol lkeey", "Ve druhém slově")
    attempt(p, 153, "qo", "tedy dokedy dol l", "k", "eey", "Ve čtvrtém slově")
    prose(
        p,
        186,
        "Tím jsou možnosti vyčerpané. Na vnějším okruhu f57v je u q napsané qokar.",
        "Tady začíná text qot, takže qok ani qokar vzít nejde.",
    )
    sub(p, 207, "Proč záleží zrovna na kolečku A")
    prose(
        p,
        217,
        "Dovolila jsem osmi běžným značkám libovolná různá místa. Nejdřív jsem četla",
        "nejvýš tři slova od každého vybraného qo. I po vynechání obou ukázkových řádků",
        "zbylo jediné rozmístění až na volbu velikosti kroku. Právě to je na kolečku A.",
    )
    p.rect(14, 239, 182, 19, LIGHT)
    p.text(18, 245, "Zkus si to bez počítání", 10.2, TEAL, bold=True)
    p.text(18, 252, "Vytiskni listy 6 a 7. Vystřihni A. Pokyny jsou dole na podložce.", 9.6, INK)
    footer(
        p,
        "Beinecke MS 408, f84v.13, slova 6 až 9. Přepisy ZL a IT se zde shodují.",
        "Testuju jednu konkrétní povinnost při psaní. Význam písmen předlohy k tomu není potřeba znát.",
    )
    return p


def marks():
    p = page(2, "PŘEDPOKLADY", "Které tahy musí být na kole")
    prose(
        p,
        40,
        "Zkouším sedmnáct písmen předlohy. Každé má stálý opis z okruhu 3 nebo 4.",
        "Začíná na zasaženém znaku a jde vpřed. Poloha proti vnější 53 má přednost a píše q,",
        "qo, qok nebo qokar. Čtenář musí dokázat rozlišit i zápisy spojené bez mezer.",
    )
    sub(p, 65, "Šest krátkých svědků")
    data = (
        ("okaiin", "o · k · aiin", "o   k", 139),
        ("otaiin", "o · t · aiin", "t", 100),
        ("cheey", "che · e · y", "e   y", 106),
        ("chdy", "ch · dy", "ch", 105),
        ("dol", "d · ol", "d", 64),
        ("lchedy", "l · che · dy", "l", 83),
    )
    table(p, 71, (37, 81, 132, 174), ("Slovo", "Příklad dělení", "Nutný tah", "Míst v přepisu"), data, 8.2)
    prose(
        p,
        139,
        "Ve třetím sloupci jsou vybrané tahy přítomné při každém možném dělení. Třeba",
        "v cheey můžeš vzít che nebo ch, ale vždy zbude aspoň jedno e a poslední y.",
        "Počítám jen místa, kde ani tah přes mezeru nemůže změnit začátek či konec slova.",
    )
    sub(p, 163, "Proč k nim nejde přidat ještě třeba ke")
    p.rect(14, 170, 182, 23, CREAM)
    p.text(19, 177, "k · e · ke", 12.7, INK, MONO, True)
    p.text(19, 187, "ke · k · e", 12.7, INK, MONO, True)
    p.text(67, 182, "→", 14, GRAY, bold=True)
    p.text(81, 182, "keke", 14.4, RUST, MONO, True)
    p.text(192, 182, "stejný zápis i konečná poloha", 9.1, GRAY, align="right")
    prose(
        p,
        204,
        "Představ si, že ke patří jinému písmenu. Prohoď oba způsoby psaní. Tři otočky",
        "uděláš v jiném pořadí a skončíš stejně. Čtenář už nemůže poznat původní pořadí.",
    )
    prose(
        p,
        219,
        "Co kdyby cestou zasáhlo q? Pro každý plánovaný tah je jen jeden špatný začátek",
        "ze sedmnácti. Obě cesty dohromady vyloučí nejvýš šest začátků. U všech 38 delších",
        "opisů sestavitelných z těch osmi značek zbude pro takovou záměnu místo.",
    )
    prose(
        p,
        242,
        "Dál beru ch jako jeden tah a každé e zvlášť. Za každé běžné písmeno se kolečko",
        "otočí o jeho stálý kus. Po q se vrátí do stejné výchozí polohy, aspoň mezi 17 místy.",
    )
    footer(
        p,
        "Zdrojem je geometrie VM2 a shoda ZL a IT. Seznam všech kontrolovaných míst je v eight_anchors.tsv.",
        "Jiný opis pro totéž písmeno podle polohy, další informace mezi slovy nebo vypouštění tahů mění předpoklady.",
    )
    return p


def counting():
    p = page(3, "VÝBĚR A KONTROLA", "Stačí přidat čtvrté slovo")
    prose(
        p,
        40,
        "Vybrala jsem 1 585 míst na 174 stranách. Každý úsek začíná qo a vystačí s osmi",
        "značkami. Bez mezer je to 453 různých zápisů. Při každém q si můžu znovu vybrat",
        "mezi q, qo a případně qok. Písmena ani jazyk předlohy neomezuju.",
    )
    table(
        p,
        62,
        (47, 92, 155),
        ("Čtu nejvýš", "Různých zápisů", "Možností rozmístění"),
        (("1 slovo", 157, "5 346 742"), ("2 slova", 436, "800"), ("3 slova", 453, "1"), ("4 slova", 453, "0")),
        8.7,
        (3,),
    )
    p.text(14, 116, "Zbývající posuny po třech slovech", 10.1, INK, bold=True)
    for i, (u, value) in enumerate(zip(DIGITS, (1, 8, 7, 13, 0, 4, 14, 3), strict=True)):
        x = 14 + 22.75 * i
        p.rect(x, 122, 22.05, 16, PALE if u == "k" else LIGHT)
        p.text(x + 11, 126.4, u, 10.7, INK, MONO, True, "center")
        p.text(x + 11, 133.7, value, 11.3, RUST if u == "k" else TEAL, MONO, True, "center")
    prose(
        p,
        148,
        "Přičítej posuny po každém běžném tahu. Při násobku 17 už mělo přijít další q.",
        "Na f84v dojdeš k 34 nebo 68. Obojí na k. Velikost kroku měřím podle o. Posun o",
        "nemůže být nulový, protože v qoo musí po prvním tahu zbýt aspoň jedno o.",
    )
    strip(p, 170, "f114v", ROW114, "f114v.15")
    prose(
        p,
        205,
        "Tady se po q dostaneš až na poslední y ve slově ldy. Součet by byl 102. Když vezmeš",
        "qo najednou, nedostaneš se přes první k třetího slova. Součet by byl 51.",
    )
    sub(p, 222, "Jak moc záleží na výběru")
    prose(
        p,
        232,
        "Čtyři slova jsou hranice pro tento výběr. Pokud místo celých vybraných úseků vezmu",
        "i začátky před slovy s dalšími značkami, získám 2 300 míst. Pak zbude po dvou",
        "slovech 133 možností a po třech žádná. Rozpor zůstává i v jednotlivých přepisech",
        "a při postupném vynechání kterékoli jedné ze 174 stran původního výběru.",
    )
    footer(
        p,
        "Počet slov zahrnuje první slovo s qo. U kratších úseků se čte jen to, co je k dispozici. Jednou shodou rozumím",
        "možnost vyhnout se předčasnému q. Jak přesně by si čtenář vybral délku prvního tahu, test ještě neřeší.",
    )
    return p


def second():
    p = page(4, "JINÝ NÁVRAT", "Po q přivez k prstu dvojku")
    prose(
        p,
        40,
        "Vezmi kolečko B. Po q nebo qo dej pod šipku 2. U každé běžné značky přivez",
        "k prstu 9. Zkus řádek z prvního listu. Po krátkém q teď obě k přečteš bez potíží.",
    )
    sub(p, 59, "Co s dvojitým e")
    prose(
        p,
        69,
        "Na devítce stojí e. Když k ní dáš prst, devítka už tam je. Ani se nepohneš. Další e",
        "můžeš přidat se stejným výsledkem. Po platném tahu devítka nikdy není pod šipkou,",
        "takže e tenhle postup nezastaví. Čtenář přesto dostane za každé e jedno písmeno.",
    )
    strip(p, 94, "f107v", ROW107, "f107v.8")
    sub(p, 143, "Na obou cestách totéž o")
    attempt(p, 150, "q", "otedy lted", "y", " otedam", "Zastaví tě y na konci druhého slova.")
    attempt(p, 176, "qo", "tedy ltedy ", "o", "tedam", "Zastaví tě o na začátku třetího slova.")
    prose(
        p,
        210,
        "Od q musíš zkusit o · t · e · d · y · l · t · e · d · y. Od qo se první o přesune na konec.",
        "Jsou to stejné otočky v jiném pořadí. V obou případech by poslední přivedla",
        "devítku pod šipku. Před tímto tahem tedy potřebná značka stojí pod šipkou a musí přijít q.",
    )
    p.rect(14, 231, 182, 26, CREAM)
    p.text(18, 238, "Co kdyby bylo špatně přečtené jediné místo", 10.4, RUST, SERIF, True)
    p.lines(
        18,
        246,
        [
            "Na začátcích složených z osmi tahů je to jediný spor v 3 441 zkouškách.",
            "Když přidám sh, je jich 12. Se čtrnácti značkami už 130.",
        ],
        5.2,
        9.5,
    )
    footer(
        p,
        "Na f107v se ZL a IT shodují v celém řádku 8. Při omezení na osm tahů se zastavím před a v otedam.",
        "Číslování B vychází z pozic f57v. V režimu A jsou čísla orientační. Podložka je pro obě stejná.",
    )
    return p


def fifteenth():
    p = page(5, "SROVNÁNÍ S F57V", "Co zbývá pro patnácté místo")
    prose(
        p,
        40,
        "Na f57v se druhý okruh skládá ze čtyř sedmnáctic. V každé je na patnáctém místě",
        "značka y. Podívej se směrem ke středu, tedy na třetí a čtvrtý okruh.",
    )
    for i, rect in enumerate(FOUR_Y):
        x = 14 + 46 * i
        window(p, "f57v", rect, x, 54, 44)
        p.rect(x, 98, 44, 20, CREAM if i in (0, 3) else LIGHT)
        p.text(x + 22, 103.5, 15 + 17 * i, 10, INK, MONO, True, "center")
        p.text(x + 22, 112, ("–", "t", "todal", "–")[i], 11.2, TEAL, MONO, True, "center")
    prose(
        p,
        128,
        "Výřezy jsou ve směru skenu. Popisky ukazují, co lze podle změřeného paprsku číst",
        "vpřed od místa zásahu. Na 49 začínám až u t ve slově otodal. Poslední al beru",
        "podle členění kola vcelku. Na 15 a 66 nemám zasaženou vnitřní značku.",
    )
    sub(p, 152, "Je potřeba obsadit každé místo")
    prose(
        p,
        162,
        "Pokud má všech sedmnáct písmen vlastní běžnou značku, patnácté místo nemůže",
        "zůstat volné. Vybírat můžu jen z t, to, tod a todal. Samotné t je povinné ze slova",
        "otaiin. Značky o, d a l už máme. Samostatné a vyžaduje třeba dam, tedy d · a · m.",
    )
    p.rect(14, 183, 182, 23, PALE)
    p.text(105, 190, "t · o · d · a · l    nebo    todal", 11.6, RUST, MONO, True, "center")
    p.text(105, 200, "Kdyby šlo obojí, prohození obou zápisů by nešlo přečíst.", 9.35, INK, align="center")
    prose(
        p,
        216,
        "Totéž platí pro to a tod. Zbývá jediná možnost. Běžné t musí patřit patnáctému",
        "místu. Na kolečku B je ale u trojky. I bez hledání italské věty tu něco chybí.",
    )
    sub(p, 235, "Pomohla by otočka při každé mezeře")
    prose(
        p,
        245,
        "Povolila jsem současně jiný návrat po q i libovolný stálý krok na mezeře. Na 2 300",
        "místech se na f57v vejdou dvě rozmístění osmi značek. Druhé má t na jedničce.",
        "Při přidání delších začátků s dalšími značkami selžou i oba ústupky dohromady.",
    )
    footer(
        p,
        "Sken f57v. Popisky vycházejí z VM2, běžné opisy beru jen z vnitřních okruhů. Prázdné místo tu vadí pouze",
        "u úplné abecedy. Pokud má písmeno více různých opisů nebo se může vybírat z dalších míst, důkaz se změní.",
    )
    return p


def disc(p, cy, card, name):
    col = TEAL if card is A else RUST
    p.circle(105, cy, RADIUS, "white", INK, 0.95)
    for r in (59, 40, 30):
        p.circle(105, cy, r, edge=FINE, width=0.6)
    for i, w in enumerate(card.rim):
        a = (i - card.after + 1) * 360 / 17
        edge = a - 180 / 17
        p.bar(*point(cy, 30, edge), *point(cy, RADIUS, edge), FINE, 0.75)
        special = i + 1 in (card.home, card.after)
        p.bar(*point(cy, 64.4, a), *point(cy, RADIUS, a), col if special else GRAY, 1.3)
        if special:
            p.circle(*point(cy, 61.7, a), 2.73, col, "none")
        label(p, cy, 61.7, a, i + 1, 9.3, "white" if special else GRAY, MONO, True)
        if w:
            p.circle(*point(cy, 49.75, a), 7.14, col if i + 1 == card.home else INK, "none")
            label(p, cy, 49.75, a, w, 12.25 if len(w) > 2 else 16.4, "white", MONO, True)
            label(p, cy, 34.9, a, "+" + str((i + 1 - card.home) % 17), 9.2, GRAY, MONO, True)
        else:
            label(p, cy, 49.75, a, "·", 16, GRAY, MONO)
    p.cross(105, cy)
    p.text(105, cy - 18, name, 18, col, SERIF, True, "center")
    p.text(105, cy - 9.6, "PO Q ZAČNI NA " + str(card.after), 8.75, INK, SANS, True, "center")
    p.text(105, cy + 10, "K prstu přivez " + str(card.home) + ".", 10.3, INK, SANS, True, "center")
    p.text(105, cy + 18, "Pod šipkou jen q.", 9.3, col, SANS, True, "center")


def cutouts():
    p = Sheet()
    p.text(11, 12, "06   /   7", 8, GRAY, bold=True)
    p.text(199, 12, "VYSTŘIHNI", 8, GRAY, bold=True, align="right")
    disc(p, 76, A, "A")
    p.text(105, 147.2, "Vždy nasaď jen jedno kolečko.", 8.2, GRAY, bold=True, align="center")
    disc(p, 218.5, B, "B")
    p.text(11, 282, "TISKNI", 7.5, GRAY, bold=True)
    p.text(11, 287, "JEDNOSTRANNĚ", 7.5, GRAY, bold=True)
    return p


def base():
    p = page(7, "PODLOŽKA")
    p.text(105, 23.5, "TADY MUSÍ PŘIJÍT Q", 8.7, RUST, bold=True, align="center")
    cy = 101.5
    p.circle(105, cy, RADIUS + 0.1, edge=FINE, width=0.9)
    for i in range(1, 17):
        angle = i * 360 / 17
        p.bar(*point(cy, RADIUS + 0.2, angle), *point(cy, 72, angle), TEAL, 1.4)
    arrow(p, 105, cy - RADIUS - 0.25, RUST)
    p.cross(105, cy)
    p.text(105, cy - 16, "Spoj středy nýtkem.", 11.3, INK, SERIF, True, "center")
    p.text(105, cy + 15, "Prst zůstává na podložce vedle kolečka.", 10, GRAY, align="center")
    p.text(105, cy + 22, "Čárky ukazují přesné polohy prstu.", 9.5, GRAY, align="center")
    for j, (head, u, v, w) in enumerate(
        (
            (
                "A   /   f84v.13",
                "qotedy dokedy dol lkeey",
                "Nastav 1 a k prstu přivážej 1.",
                "Poprvé škrtej q, podruhé qo.",
            ),
            (
                "B   /   f107v.8",
                "qotedy ltedy otedam",
                "Nastav 2 a k prstu přivážej 9.",
                "Při každém pokusu začni na 2.",
            ),
        )
    ):
        x = 14 + j * 92
        p.rect(x, 180, 90, 35, LIGHT if not j else PALE)
        p.text(x + 4, 186, head, 10.6, TEAL if not j else RUST, SERIF, True)
        p.text(x + 4, 194, u, 10.2, INK, MONO, True)
        p.text(x + 4, 201.5, v, 9.3, INK)
        p.text(x + 4, 208.3, w, 9.3, INK)
    sub(p, 228, "Zkus přečíst, co zbylo po prvním tahu")
    prose(
        p,
        238,
        "Na začátku přeškrtni q nebo qo. Najdi další značku na kolečku. Je zrovna pod šipkou?",
        "Pak končíš. Písař by už musel začít další q. Jinak dej nehet na podložku vedle značky",
        "a otoč kolečkem až k nehtu příslušným číslem. Značku škrtni a pokračuj. Mezeru",
        "přejdi bez pohybu. Značku ch čti vcelku. Čísla s plus uvnitř nepotřebuješ.",
    )
    p.bar(14, 268, 64, 268, INK, 1.3)
    p.bar(14, 266.5, 14, 269.5, INK, 1.3)
    p.bar(64, 266.5, 64, 269.5, INK, 1.3)
    p.text(39, 275, "Kontrola 50 mm", 8.5, GRAY, align="center")
    p.text(196, 273, "Listy 6 a 7 tiskni ve stejném měřítku.", 9.25, TEAL, bold=True, align="right")
    return p


def check(folder):
    counts = list(read_tsv(folder / "eight_counts.tsv"))
    assert [int(r["passes"]) for r in counts if r["group"] == "selected"] == [0, 0, 1, 800, 5346742]
    assert [int(r["passes"]) for r in counts if r["group"] == "front"] == [0, 0, 133, 4275879]
    assert [int(r["passes"]) for r in counts if r["group"] in ("zl", "it", "drop_two")] == [1, 0, 0]
    assert len(list(read_tsv(folder / "eight_long.tsv"))) == 38
    assert len(list(read_tsv(folder / "eight_slots.tsv"))) == 2
    assert [int(r["miss"]) for r in read_tsv(folder / "eight_extensions.tsv")] == [1, 12, 26, 68, 109, 127, 130]
    omissions = list(read_tsv(folder / "eight_omit.tsv"))
    assert len(omissions) == 174 + 189 and all(r["left"] == "0" for r in omissions)
    assert all(r["passes"] == "0" for r in read_tsv(folder / "eight_joint.tsv") if r["panel"] == "expanded")
    for q in ("q", "qo"):
        assert not A.works(STRIPS["f84v.13"], q)
        assert not A.works(STRIPS["f114v.15"], q)
        assert not B.works(STRIPS["f107v.8"], q)
    assert B.works(STRIPS["f84v.13"], "q")
    assert tuple(A.rim.index(w) for w in DIGITS) == (1, 8, 7, 13, 0, 4, 14, 3)


def run(folder):
    check(folder)
    with PdfPages(
        folder / "kdy-prijde-q.pdf", metadata={"Title": "Kdy musí přijít q", "CreationDate": None, "ModDate": None}
    ) as pdf:
        for sheet in (opening(), marks(), counting(), second(), fifteenth(), cutouts(), base()):
            pdf.savefig(sheet.fig)
        assert pdf.get_pagecount() == SIZE


if __name__ == "__main__":
    run(output(__doc__))
