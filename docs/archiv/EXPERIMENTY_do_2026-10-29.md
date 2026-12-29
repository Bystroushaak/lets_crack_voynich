# Experimenty — všechno, co se zkoušelo

Zápisy jsou zkrácené na data (výsledek, čísla, meze, soubory). Plné znění každého zápisu je pod stejným nadpisem v [archivu](docs/archiv/EXPERIMENTY_2026-10-13.md).

Pokusy od 28. 9. do 3. 10. 2026. Stav: **platí**, **slabé**, **staženo**, **otevřené**. Čísla z `docs/FACTS.md` (platí) a `docs/archiv/log_08.md`. Přehled v `docs/archiv/KARTA_2026-10-29.md`.

## 1. Znaky a stavba slova

### Stojí `q` jen na začátku slova?
**Výsledek:** **platí.** `q` je na začátku slova v 5326 z 5359 výskytů (99,4 %); za ním `o` v 97,6 %.
**Soubory:** `scripts/q_marker.py`, FAKTA A1

### Je `q` skrytá mezera mezi slovy?
**Výsledek:** **platí** (není). Po q-slově přijde q-slovo častěji (A 13,3 % proti 9,3 %, B 21,4 % proti 18,6 %); četnost q-slov se mezi A a B liší dvakrát.
**Soubory:** `scripts/q_marker.py`, `docs/archiv/log_08.md`

### Mají znaky pevné místo ve slově?
**Výsledek:** **platí.** Na konci `n` 98,8 %, `m` 96,2 %; uprostřed `i` 99,8 %, `e` 99,0 %. Pevnost pozic 0,80; běžné texty 0,58–0,71, čínština po slabikách 0,96.
**Soubory:** `scripts/q_marker.py`, `scripts/forward.py`, `scripts/archive/sieve_scan.py`, FAKTA A1, A3, N11

### Jsou slova psaná pozpátku?
**Výsledek:** **platí** pro jazyky s jednotvárnými koncovkami. Rozdíl pestrosti začátku a konce: latina +0,76, Voynich A +0,76, B +1,00, tedy stejný směr jako čtené normálně.
**Soubory:** `docs/archiv/log_08.md`

### Kolik informace nese jeden znak?
**Výsledek:** **platí.** Voynich B 2,12 bitu na znak (po sloučení variant 1,89–1,95); z 503 textů podobně málo jen tři texty klasické čínštiny v pinyinu (2,11–2,15), ostatní od 2,69.
**Soubory:** `scripts/variants.py`, `scripts/archive/sieve_scan.py`, FAKTA A2, N11

### Je nízká informace na znak způsobená výplní po jednotlivých znacích?
**Výsledek:** **platí** (není). Skoro jistých znaků je 8 % (`q→o` 98 %, `i→n` 86 %), v jazycích 0–3 %; na úroveň jazyka by jich muselo být asi 40 %.
**Soubory:** `docs/archiv/log_08.md`

### Výplň typu „la/ma“: které části slova nesou informaci?
**Výsledek:** **platí.** Kontrola: výplň 0,00 bitu, obsah 0,70. Po odstranění `qo-` a `-ey` stoupne informace na znak jen z 1,95 na 2,08 (čistá výplň by dala asi 2,24), takže to čistá výplň není.
**Soubory:** `scripts/archive/analysis/padding.py`, `scripts/archive/analysis/slot_info.py`, FAKTA A10

### Má slovo stavbu předpona + jádro + koncovka?
**Výsledek:** **platí.** 7 předpon, 16 koncovek; rozklad informace slova (B): předpona 1,41 + jádro 5,26 + koncovka 2,24 bitu.
**Soubory:** `scripts/word_parts.py`, FAKTA A4, A11

### Katalog částí slova: je slovo políčko v mřížce?
**Výsledek:** **platí.** 34 315 slov, 2 219 jader; polovinu slov pokryjí čtyři jádra, 80 % slov 51 jader; u jádra `k` je obsazeno 74 ze 112 políček.
**Soubory:** `scripts/archive/part_catalog.py`, `docs/gramatika/KATALOG.md`, FAKTA G11

### Jsou slova skoro stejně dlouhá?
**Výsledek:** **platí.** 4,38 ± 1,54 glyfu (rozptyl/průměr 0,35); zápisy přirozených slov 0,5–0,6.
**Soubory:** `scripts/forward.py`, FAKTA A6

### Je vysoký znak (gallows) obyčejné písmeno?
**Výsledek:** **platí** (není). Dvakrát ve slově jen v 1 % (latina `e` 15 %); rytmus mezi sousedy žádný (0,541 proti zamíchanému 0,526).
**Soubory:** `docs/archiv/log_08.md`, FAKTA A7

### Které znaky jsou samohlásky? (Suchotinův algoritmus)
**Výsledek:** **platí.** Samohlásky `o e a y (n)`; kontrola na italštině a latině prošla.
**Soubory:** `docs/archiv/log_08.md`, FAKTA A9

### Zdvojené souhlásky a souhláskové shluky
**Výsledek:** **platí.** Zdvojení 0,3 % slov (jazyky 4,0–12,6 %); shluky 0,09 (jazyky 0,11–0,17).
**Soubory:** `docs/archiv/log_08.md`, FAKTA A8

### `p` a `f` před `e`
**Výsledek:** **platí.** Po `k` následuje `e` v 39 %, po `t` ve 28 %, po `p` pod 1 %; po `p` je `ch` v 54 %, po `f` ve 49 %. V literatuře známé. Viz [slepé srovnání rukopisu s návodem](#slepe-srovnani-rukopis-navod).
**Soubory:** `docs/archiv/log_08.md`, FAKTA A12

### Jsou „písmena“ ve skutečnosti skupiny glyfů? (rozvláčná záměna)
**Výsledek:** **platí** (není). Kontrola prošla (3,11 proti 3,14 bitu na jednotku); Voynich zůstane daleko (30 jednotek 2,27 bitu, 3,28 jednotky na slovo).
**Soubory:** `scripts/archive/analysis/chunks.py`, FAKTA L, K

### Skrývá jeden znak dvě písmena? (jen ze statistiky okolí)
**Výsledek:** **slabé.** Metoda selhala na kontrole: slitá dvojice nemá vyšší zisk (352–1324 mbit) než skutečné písmeno (512–2238).
**Soubory:** `scripts/archive/analysis/split_test.py`, FAKTA K

### Jsou koncové znaky jen koncové tvary písmen?
**Výsledek:** **platí** (nejsou). Skoro každý znak ze středu slova má jako „koncový tvar“ totéž `y`; koncovky jsou malá společná sada zakončení.
**Soubory:** `scripts/archive/analysis/posforms.py`, `docs/archiv/log_08.md`

### Slepená slova: je slovo nejmenší jednotka?
**Výsledek:** **platí** (není). Slova s jediným výskytem jdou rozříznout ve 33,5 % (A) a 41,2 % (B), zamíchaná písmena 4,9 % a 4,1 %, texty medián 5,7 %.
**Soubory:** `docs/archiv/log_08.md`, `PROPERTIES.md`

### Písařské opravy v přepisu
**Výsledek:** **otevřené.** Přepis značí asi 20 míst na 38 tisíc slov; bez [prohlídky skenů](docs/pozorovani/opravy.md) to nerozhoduje.
**Soubory:** `docs/archiv/log_08.md`, `docs/archiv/KARTA_2026-10-29.md`

### Je slovo řada malých kroužků, z nichž každý má pár poloh?
**Výsledek:** **kroužky neplatí, tři části platí jako popis tvaru, ne jako doklad pomůcky.** Deset míst by dalo 12,5 až 13,1 bitu na slovo, text má 7,8 až 8,5; přední a zadní kus sdílejí 0,56 až 0,74 bitu; počty `e` a `i` nekrokují. [Značka na okraji](docs/pozorovani/rada_znacek.md) f49v místo slova neurčuje (−0,038).
**Soubory:** `scripts/archive/analysis/slot_rings.py`, `data/results/2026-10-02_slot_rings/slot_rings_run.txt`, `data/results/2026-10-02_slot_pieces/slot_pieces_run.txt`, `docs/pozorovani/krouzky.md`, `images/mechanismus/m7_krouzky.svg`, FAKTA A13–A15

## 2. Volné varianty (dva tvary, jedno písmeno)

### Které dvojice znaků jsou zaměnitelné?
**Výsledek:** **platí.** `ch/sh` 0,989, `k/t` 0,983, `ckh/cth` 0,969, `p/f` 0,965; nejlepší dvojice v češtině 0,937, v latině 0,920.
**Soubory:** `scripts/archive/analysis/glyph_pairs.py`, FAKTA B1

### Co rozhoduje mezi `k` a `t`?
**Výsledek:** **platí** (nic). Nic nepředpoví líp než „vždycky `k`“ (62,7 %): rám slova 7 %, sousedé 2–3 %, [písař](SCRIBES.md) 0 %; u českého `é/ý` 42 %.
**Soubory:** `scripts/kt_rule.py`, FAKTA B2

### Volí se `k/t` kostkou, nebo rukou?
**Výsledek:** **platí.** Opakování 62,5 % proti 57,5 % náhody, slábne se vzdáleností; setrvačnost ruky.
**Soubory:** `scripts/archive/analysis/coin_test.py`, FAKTA B3

### Je počet čárek `i` (`ain/aiin`) zvyk písaře?
**Výsledek:** **platí.** Písař 1 píše `ii` v 76 %, písaři 2 a 3 v 55 %; jádro nepředpoví.
**Soubory:** `scripts/archive/analysis/coin_test.py`, FAKTA B4

### Je i počet `e` a volba `a/o` v koncovce volná?
**Výsledek:** **platí** (není volná). Jádro odstraní chyb: `e/ee` +23 %, `al/ol` +37 %, `ey/eey` +35 %, `ar/or` +10 % (B).
**Soubory:** `docs/archiv/log_08.md`, FAKTA B5

### Sloučení volných variant a testy znovu
**Výsledek:** **platí** jen zčásti. Různých slov 7202 → 5635, informace na znak 2,13 → 1,95. Že sloučení přiblíží Voynich jazyku, je **staženo** (šum metody ±10–20 bodů).
**Soubory:** `scripts/variants.py`, FAKTA N5

### Jsou všechna slova na `qok-` jedna jednotka?
**Výsledek:** **staženo.** První běh 46 % proti 30 %, druhý opak (38 % proti 42 %); šum optimalizátoru.
**Soubory:** `scripts/merge_test.py`, `scripts/archive/analysis/hop_match.py`, FAKTA N5

### Detektor variant na úrovni slov
**Výsledek:** **slabé.** Na kontrole je správně jen polovina sloučení; jediná silná dvojice je `qokedy ↔ qokeedy`.
**Soubory:** `scripts/archive/analysis/agglutinative.py`, `scripts/archive/analysis/strict_variants.py`

## 3. Hranice slov (šev)

### Závisí začátek slova na konci předchozího?
**Výsledek:** **platí.** B 0,24 bitu (245 mbit), A 0,13; jazyky kolem 0,10. Po `-y` přijde `qo-` v 31 %, jinak v 5–9 %. Jev je publikovaný.
**Soubory:** `scripts/lines.py`, `scripts/archive/analysis/padding.py`, FAKTA D1

### Je to jen mezera na špatném místě u „…y qo…“?
**Výsledek:** **platí** (není). Vazba klesne jen z 0,24 na 0,20, rozptyl délky slov vyskočí z 1,54 na 3,27; u slov s jediným výskytem `qo` po `-y` 14 % proti 7 %.
**Soubory:** `scripts/archive/analysis/spaces_test.py`, FAKTA D7

### Soustava střídání začátku slova uvnitř téhož jádra
**Výsledek:** **platí.** B: po `-y` `qo-` 1,69×, `ch-` 0,64×; po `-n` `ch-` 1,63×, `qo-` 0,39×; kontrola přes konec řádku je plochá.
**Soubory:** `docs/archiv/log_08.md`, `docs/pozorovani/hranice_slov.md`, FAKTA D4

### Tři podoby jader na `k`; jádra na `ch` bez předpony
**Výsledek:** **platí.** `k… / ok… / qok…` v B po `-y` 12/29/59 %, po `-n` 3/74/23, po `-o` 53/16/31; jádra na `ch` jsou v 99–100 % bez předpony.
**Soubory:** `docs/archiv/log_08.md`, FAKTA D2, D3

### Rozhoduje poslední znak, nebo to, jaké slovo předchází?
**Výsledek:** **platí.** Poměr „poslední znak / celé slovo“: Voynich B 1,38, A 1,26; jazyky 0,28–0,58; řečtina 1,37. Rozhoduje znak.
**Soubory:** `docs/archiv/log_08.md`, FAKTA D5

### Který směr: mění se začátek dalšího slova, nebo konec předchozího?
**Výsledek:** **platí.** V B má totéž slovo `qo-` po `-y` v 52 %, jinak v 17 %; směr je dopředný. Kalibrace na řečtině správně.
**Soubory:** `scripts/archive/analysis/boundary_direction.py`, FAKTA D6

### Je šev stejný u všech písařů?
**Výsledek:** **platí** s upřesněním. Písaři 2 a 3 mají tabulku skoro totožnou; síla švu je věc ruky (viz oddíl 8).
**Soubory:** `docs/archiv/log_08.md`, FAKTA D8, H11

### Jaký tvar má slovo o samotě? (popisky)
**Výsledek:** **platí.** V [jednoslovných popiscích](docs/popisky/PREHLED.md) jádra na `k`: `ok` 92 %, `qok` 2 %, holé `k` 6 % (zodiak 99 % `ok`); `o-` není obecná značka jména.
**Soubory:** `docs/archiv/log_08.md`, FAKTA D9

### Nepovinné mezery u krátkých kousků
**Výsledek:** **platí.** `sain` 142× proti `s ain` 41×; mezi slovy o 5 a více glyfech zbývá 0,121 bitu (jazyky 0,013–0,054).
**Soubory:** `docs/archiv/log_08.md`, FAKTA D10

### Drží šev i na jistých mezerách a v syrovém přepisu?
**Výsledek:** **platí.** Jen jisté mezery: `qo` po `-y` 3,88× (B). Syrový přepis: zisk slova B 0,001, A 0,002.
**Soubory:** `docs/archiv/log_08.md`, FAKTA C8

### Co přesně spouští `qok`, `ok` a holé `k`?
**Výsledek:** **platí.** `qok` po `-edy` 66 %, `-chey` 59 %, `-ody` 58 %; `ok` po `-ain` 74 %; holé `k` po `-ol` 64 %. V A se koncové `y` chová jinak.
**Soubory:** `docs/archiv/log_08.md`

### Co je `q`: ruší střet samohlásek, nebo otvírá úsek?
**Výsledek:** **staženo.** V popiscích je `qo-` vzácné (2 %), ale na začátku řádku ho má 39 % jader na `k` (B); ani jedna hypotéza nevysvětlí obojí.
**Soubory:** `docs/archiv/log_08.md`

### Kolik švu vysvětlí pravidlo předpon?
**Výsledek:** **platí.** Pravidlo předpon vrátí asi čtvrtinu vazby (245 → 60 mbit); zbytek je volba druhu slova: po `…n` slovo na `ch…` 1,61×, po `…y` 0,66×.
**Soubory:** `scripts/archive/analysis/order_null.py`, FAKTA D11

### Odříznutí spuštěných předpon
**Výsledek:** **slabé.** Test je kruhový: odříznutí podle předchozího slova samo vyrobí vazbu.
**Soubory:** `docs/archiv/log_08.md`

### Italská obdoba: pomocná samohláska podle souseda
**Výsledek:** **platí** jako shoda typu pravidla (`i-` po souhlásce 54,6 %, po samohlásce 9,7 %); jako doklad jazyka **staženo** (FAKTA N2): pravidlo na švu je konvence zápisu.
**Soubory:** `scripts/archive/analysis/candidate_check.py`, `docs/pozorovani/hranice_slov.md`, FAKTA D12, N2

### Jak přísný je šev?
**Výsledek:** **platí.** B: úspěšnost odhadu prvního znaku 25,4 % → 33,6 %; A 29,8 → 29,5 %. Texty: medián +1,2 bodu. Šev je sklon, ne tvrdé pravidlo.
**Soubory:** `scripts/archive/analysis/seam_rule.py`, FAKTA D14, D15

### Závisí koncovka na tom, jestli za slovem něco následuje?
**Výsledek:** **platí.** B uprostřed / konec řádku / popisek: `-y` 9,5 / 20,3 / 19,6 %; `-ey` 6,2 / 2,8 / 0,4 %; `-am` 0,5 / 15,2 / 2,9 %.
**Soubory:** `scripts/archive/analysis/pausal_endings.py`, FAKTA D16

### Dá se tvar „o samotě“ popsat jednoduchým přepisem koncovky?
**Výsledek:** **slabé.** U popisků zlepší `ey → bez koncovky` předpověď o 0,15 bitu (B); u konců řádků nic.
**Soubory:** `scripts/archive/analysis/pausal_endings.py`, FAKTA D17

### Vyrobí šev lidé, kteří píšou nesmysly?
**Výsledek:** **platí.** [35 dobrovolníků](docs/reserse/word_order_literature.md#3-human-gibberish-gaskell-bowern-2022-and-word-order): medián 73 mbit, Voynich B 207; úroveň B mají 3 z 35, každý svým trikem.
**Soubory:** `data/gibberish/`, FAKTA L

### Vyrobí šev některý publikovaný generátor?
**Výsledek:** **platí** (ne). Generátory 0,006–0,05 bitu proti 0,20–0,24 ([Naibbe](docs/archiv/hypotezy_agenti/kralyk.md#the-naibbe-cipher), Timm–Schinner).
**Soubory:** `scripts/self_citation.py`, `docs/reserse/anchors.md`, FAKTA D13

### Kde ve slově sedí vazba na souseda?
**Výsledek:** **staženo.** Že vazbu nesou jádra (100–113 mbit), dalo první měření; přísnější dalo zisk slova na jádrech 0,001, jediná vazba vede z konce slova do začátku dalšího (FAKTA F2, F17).
**Soubory:** `docs/archiv/log_08.md`

### Je skutečná mezera až před jádrem dalšího slova?
**Výsledek:** **ne. Začátek patří ke svému slovu.** Začátek ~ vlastní jádro 0,571 (B), začátek ~ koncovka předchozího slova 0,116 (B), tedy třikrát až patnáctkrát slabší; koncovka říká o jádru dalšího slova stejně nebo víc než o jeho začátku.
**Soubory:** `scripts/archive/analysis/word_joints.py`, `data/results/2026-10-04_word_joints/word_joints_run.txt`, FAKTA D19

### Tabulka švu v abecedě kola (I145)

Otázka: drží tabulka švu (I90, D18, počítaná v EVA se sloučeným `t`/`k` a `sh`/`ch`), když se rukopis čte v abecedě kola? Řádek = poslední jednotka slova, sloupec = první jednotka, začátek a koncovka dalšího slova v řádku; čtení po výskytu přes `canon_alphabet.unit_readings` (rodina `a` jedna jednotka, `ee`, lavice `e`+X+`e` ve třech pořadích, lavice s `s`/`r`/`d`, `k` ≠ `t`, `p` ≠ `f`), slovo váží 1 a jeho čtení se o váhu dělí; nula = slova přeházená v řádku; všech šest podob, ruce zvlášť; bez háčku `r`/`s` a s ním.

**Výsledek: platí.** Poslední rozdělení, ruce 1 až 3: první jednotka nese 0,212 bitu, nula 0,021, nad nulou 0,190. Nejsilnější `-s`>`aiin` 7,53× (z 16,2), dál `-air`>`al` 5,88×, `-ar`>`am` 5,28×, `-e`>`k` 4,87×, `-o`>`r` 3,66×, `-o`>`l` 2,95×. Ruce 2 a 3: z 15 nejsilnějších švů v EVA drží 13 (pryč `-d`>`a`, `-y`>`r`), sloučené buňky se rozpadnou a zostří (`-s`>`a` 4,72 → `-s`>`aiin` 9,57, `-r`>`a` 3,28 → `-r`>`aiin` 5,84, `-e`>`k` 4,48 → 5,32, `-l`>`k` 2,61 → 4,07); v ruce 1 nově `-o`>`l` 6,54× a `-o`>`r` 4,42×. Skupiny značek prstenců 1 a 3 (I90) sedí 12 ze 14 (ruka 1 12 ze 13), s háčkem 13 z 15 (ruka 1 10 z 12).

**Meze:** popis textu, ne zasazená kontrola (proti náhodě jen z vůči přeházení v řádku). Háček `r`/`s` srovná řádky `-r` a `-s` (`-s`>`aiin` 7,53 → 4,99, `-r`>`aiin` 4,16 → 4,99), rozdíl mezi nimi tedy stojí na přepisu. Kolo i prstence v našem čtení.

**Soubory:** `scripts/seam_table_canon.py`, `data/results/2026-10-21_seam_table_canon/seam_table_canon_run.txt`, `images/teorie/sev_jako_tabulka_kanon.png`, `images/teorie/sev_jako_tabulka_kanon_rs.png`, FAKTA I145.

### Krok +1 po řadě sedmnácti mezi začátky sousedních slov (I146)

Otázka (RemoteFox a Claude 21. 10., z prstence 3: `okeeod` → `lkeeol` → `dkedar` → `rkedam`, přední rámy `o l d r` = místa 1 až 4 řady): stojí první jednotka slova na řadě sedmnácti o k míst za první jednotkou slova před ním v řádku častěji, než dají šev, místo v řádku a stránka? Přímo: podíl kroku d mezi sousedy na řadě proti nulám (a) přeházení v kusu řádku, (b) drží šev, (c) drží místo v řádku a stránku; nález jen nad (b) i (c), z ≥ 3. Skrytá poloha na řadě s krokem k (EM) proti volnému modelu. Kontrola: zasazený krok +1 s písařskými chybami v řádcích rukopisu. Abeceda kola, všech šest podob, ruce zvlášť, s háčkem `r`/`s` i bez.

**Výsledek: ne.** Kontrola najde zasazený krok přímo od 2 % slov (z nad (b) 1,8 až 7,3, ruka 1 nejvýš 3,4; od 5 % 6,6 až 13,6), skrytou polohou od 5 % (z +37,3). Rukopis nemá d = 1 nad (b) i (c) v žádné ruce ani podobě, s háčkem ani bez (např. ruka 3, standing: 5,4 %, z 3,8 / 3,3 / 1,5 nad (a) / (b) / (c)). Začátek řádku: od znaku navíc k první jednotce d = 1 v ruce 3 24 % proti 19 % (z +5,1), v ruce 2 14 % proti 10 %, nese ho hlavně znak navíc `y` před lavicí. Skrytá poloha bere ve všech rukou a podobách k = 13 (standing ruka 2: +0,0158 bitu na slovo, z 14,7 / 17,9 nad (b) / (c)), **nerozhodnuto**.

**Meze:** nuly (b) a (c) míchají slova mezi řádky stránky, takže u skryté polohy trhají i podobnost slov v řádku a nad nimi získá každé k; k = 13 potřebuje nulu, která drží šev i řádek. `r` jen na místě 4, `q` jako první jednotka.

**Soubory:** `scripts/seam_row_step.py`, `data/results/2026-10-21_seam_row_step/seam_row_step_run.txt`, `data/results/2026-10-21_seam_row_step_hmm_hook/seam_row_step_hmm_hook.txt`, FAKTA I146.

### Měkký solver nad kolem: krok k po slově (I147)

Otázka (RemoteFox 21. 10.: co je v textu, popsat jako omezení nad kolem a nechat konfiguraci vypadnout): stojí pod každým slovem řádku poloha na prstenci 2, která se posouvá o k míst za slovo, na řádku začíná znovu a rámy slov ukazují, co na kole v té poloze stojí? HMM po kusech řádku, 68 stavů, skluzy písaře (k ± 1, vynechané slovo, skok) a emise vázané na kolo (řada, prstenec 1, ve stupni 2 prstence 3 a 4 po otočení r); hlavy F (první jednotka předního rámu), S (znak navíc), ve variantě Bs navíc L (poslední jednotka zadního rámu, šev jako otisk kola). Míra = zisk v bitech na slovo proti volnému modelu, nejlepší přes k (stupeň 1) a k × otočení (stupeň 2). Nález = pravé kolo nad všemi 19 zamíchanými koly a rukopis nad všemi losy nul šev a místo v řádku; čtení v abecedě kola po výskytu, šest podob, ruce 1 až 3.

**Výsledek: ne pro krok k po slově; stopa v ruce 2 nejspíš náhoda.** Kontrola: zasazený krok (rám, F 0,5, přepsáno 0,357 slov) najde stupeň 2 (k 1, otočení o čtvrtinu vedle, kolo 19/19 nad zamíchanými), při F 0,3 (0,216 slov) ne. Varianta B: ruka 2 nález v 6 z 6 podob ve stupni 1 i 2 (pravé kolo nad 19 zamíchanými i nad nulami), zisk 0,028 až 0,048 bitu ze 2,81 až 2,88, náskok nad nejlepším zamíchaným kolem jen 0,003 až 0,010; ruce 1 a 3 bez nálezu (12 z 12; otočení na stránku přejde o 0,0001 a 0,0002 v loose ruce 3 a written ruce 1). Nejlepší k 34 (jednou 17, jednou 0) a k násobek 17 vychází i zamíchaným kolům (10 z 11 úplných v dílčích výpisech), takže je to vlastnost řady sedmnácti, ne kola. Varianta Bs (+ L): no finding v 18 z 18, pravé kolo v ruce 2 na 8. až 13. místě z 20 (stupeň 2), zisky 0,031 až 0,081, ale stejné u zamíchaných kol; otočení ruky 2 z B (57 až 58 ve 4 podobách) se v Bs nezopakovalo (0, 26, 60).

**Meze:** pevný model pohybu (krok k po slově, reset na řádku); kontrolou prošlo jen F 0,5, pro řídkou šifru (F 0,3) je výsledek slabé. Šest podob je čtení téhož rukopisu, ne nezávislé opakování, a ruce jsou tři, takže 6 z 6 v jedné ruce je jeden nález s malým náskokem. Kolo i prstence v našem čtení.

**Soubory:** `scripts/archive/solver_kolo.py`, `data/results/2026-10-21_solver/2026-10-21_solver_kolo_check/solver_kolo_check_run.txt`, `data/results/2026-10-21_solverkolo/2026-10-22_solverkolo_B_summary/solverkolo_B_summary_run.txt`, `data/results/2026-10-21_solverkolo/2026-10-22_solverkolo_Bs_summary/solverkolo_Bs_summary_run.txt`, FAKTA I147.

### Verdikt s3b pro page a prevword: nic nečte (I148)

**Výsledek: ne.** Čtení proti zamíchaným slovům (A): z top 20 podle ranku v 27 buňkách rodina × jazyk 13 z 540 nad prahem a čtou běhy jednotlivých písmen; z programů nových v top 20 podle zisku 0 z 93. π-nula míst (B, 20 permutací): planty 36 z 36, rukopis 22 ze 180 a 27 z 244 (11 až 12 %, jak dá výběr programů na pravém kole), zisky 0,0005 až 0,014 proti 0,004 až 0,07 u plantů.

**Meze:** realistický plant A práh čtení A ve většině buněk nepřejde, takže A je pro řídkou šifru slabé; jen top 20 na buňku; nula s3b z jednoho losu (I141 a dál s3c).

**Soubory:** `scripts/archive/analysis/hruba_family_verdict_gain.py`, `scripts/archive/lamac_verdict.py`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_family_verdict/hruba_family_verdict_run.txt`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_family_verdict_gain/hruba_family_verdict_gain_run.txt`, FAKTA I148.

### Rám je stav, jádro je obsah, cap1 (I149)

**Výsledek: ne.** Kontrola najde zasazený klíč při 30 % výplně v 8 z 8 jazyků, při 50 % v 5 z 8, zamíchaný text nic. Rukopis: zisk −0,019 až +0,011 při rozpětí nul 0,003 až 0,011, všech 9 jazyků v rozpětí nul.

**Meze:** jen varianta `cap1`; `cap2`, `unit` a `frame` kontrolou neprošly (skóre preferuje klíč zhroucený na častá písmena). Jedna ruka (2+3).

**Soubory:** `scripts/archive/lamac_ramstav.py`, `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_check/lamac_ramstav_check_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_latin/lamac_ramstav_cap1_latin_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_castilian/lamac_ramstav_cap1_castilian_run.txt`, `data/pool/lamac_ramstav_cap1_*_run.txt`, `data/results/2026-10-21_ramstav_check/ramstav_check_0627.txt`, [rodina](distributed/rodiny/ram_stav.md), FAKTA I149.

### Rosetta f66r se substituční tabulkou, staré čtení (I150)

**Výsledek: slabé.** Kostra kola s volitelnou záměnou znaků podle 12 dvojic značek prstenců 1 a 3: 768 z 769 dílů, 5 879 328 konfigurací, rukopis složí nápis v 0, nulové tabulky v 11 785; kontroly 27 961 nalezeno, 0 minuto. Všechny znaky cíle umí napsat jen 105 z 384 zařízení (v kanonu 87), u zbytku je 0 daná abecedou kusů, ne klíčem.

**Meze:** čtení před kanonem (rodina `a` řezaná, `sh` jeden glyf); přesný CSP bez jediné chyby písaře; kontrola sází krátké cíle bez chyb. Přepočet v kanonu s tolerancí jedné chyby: `kostra_p4c`.

**Soubory:** `scripts/archive/kostra_inscription_subst.py`, `scripts/archive/kostra_inscription_canon_check.py`, `data/results/2026-10-22_kostra_p4s_canon_check/kostra_p4s_canon_check_run.txt`, FAKTA I150.

### Šev jako filtr programů bez klíče (I151)

**Výsledek: ne jako filtr.** U programu se stavem šev nese klíč, ne tabulka programu. Nosič (co smí po poslední jednotce následovat) je skoro celý inventář (medián 8,4 z 25 sloupců), závislost na otočení se kryje s `turn_matters` (100 % a 99,7 %), směs s jedním klíčem vidí zasazený program při G 0,3 jen v 1 z 6. Navíc: 38 % dvojic švu končí jednotkou mimo řadu sedmnácti a nese tři ze šesti nejsilnějších buněk I145 (`-s`>`aiin`, `-air`>`al`, `-ar`>`am`), pravidlo prevword je otočením vyrobit nemůže.

**Meze:** prototyp: ruce 2+3, podoba bucket, bez háčku `r`/`s`, 6 programů, 5 až 10 nul.

**Soubory:** `data/results/2026-10-22_navrh_sev_jako_podminka_2026-10-22/navrh_sev_jako_podminka_2026-10-22.md`, FAKTA I151.

### Síto strojů, patra 1 až 3 (I152)

**Výsledek: gramatika strojů nedosáhne podílu `q` na začátku slova ani podílu hapaxů rukopisu.** Patro 1 vyřadí 21,8 %, patro 2 72,4 % zbytku (hlavně šev M1), přežije 340 z 1 576 (21,6 %). Patro 3 nad 150 přeživšími vyřadí 150 ze 150: M20q (podíl `q` na začátku slova) padá ve všech; bez M20 60 z 60, M27x (podíl hapaxů) padá v 65 % a je jediný důvod u 30. Zjištění je o mechanismu: písař musí psát `q-` jen na začátek slova a slovník uzavřenější, než gramatika dá.

**Meze:** pilot nad jednou gramatikou, programy délky 2 a 3; kontrola: zasazené stroje projdou podmínky patra 3 v ≥ 95 % (M3a, M19, M22, M22cv vyřazeny).

**Soubory:** `scripts/archive/analysis/sieve_targets.py`, `scripts/archive/analysis/sieve_grammar.py`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_check/sieve_check_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot/sieve_pilot_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_check3/sieve_check3_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3/sieve_pilot3_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3_noM20/sieve_pilot3_noM20_run.txt`, FAKTA I152.

### Pravidlo prevring v hrubé síle (I153)

**Výsledek: nerozhodnuto.** Kontrola (latina, insert F 0,8 + 4 % chyb): 3 ze 4 plantů rank 1 (+0,243, +0,112, +0,340), čtvrtý přeskočen filtrem pokrytí (28 %). Na rukopisu (latina, jeden díl) skóre s3c změří 4 z 1 119 programů (zisk +0,002 až +0,040), ostatní jsou neměřitelné (překryv nuly > 0,25) nebo pod pokrytím.

**Meze:** jeden díl, jeden jazyk; dokud skóre rukopis neměří, celý běh nic neřekne. Zaparkováno.

**Soubory:** `scripts/archive/lamac_hruba.py`, `data/results/2026-10-19_hruba_old/2026-10-22_hruba_s3c_prevring/hruba_s3c_prevring_jobs.txt`, FAKTA I153.

### I75 a I81 v abecedě kola: místo poslední jednotky na prstenci (I154)

**Výsledek: ne.** Test B (pravidlo s klíčem: jedno rozdělení první jednotky na místo) přes 21 vstupů a ruce 23 / 1 / 123: průměrné p proti přeházeným kolům 0,20 až 0,89. Test A (I81, první jednotka položky o krok dál): p proti přeházeným prstencům 0,13 až 0,99.

**Meze:** bez zasazené kontroly (kontrola pravidla je v hrubé síle, I153); jen strana bez klíče.

**Soubory:** `scripts/archive/analysis/seam_ring_place.py`, `data/results/2026-10-22_seam_ring_place/seam_ring_place_run.txt`, FAKTA I154.

### Rosetta f66r v kanonu s jednou chybou písaře, průběžně (I155)

**Výsledek: pro zařízení `copy4proj_above` na řezu 34 ne, celek běží.** Hotovo 2 082 ze 4 005 dílů (782 sloučených), 3 774 773 konfigurací. Nápis složí 2 778, všechny na `k2c34copy4proj_above*` (176 + 484 + 484) a `k4c34copy4proj_above*` (718 + 718 + 198); s nulou chyb písaře žádná a s jednou lokální chybou (špatný nebo vynechaný kus) taky žádná. Každý zásah tedy potřebuje uklouznuté otočení, rozhozený stav, který písař udělat nesmí (chyby jen lokální). Zařízení je posuvné okno přes prstenec 3: 317 až 340 různých kusů proti ~10 u ostatních; 30 čerstvých nulových tabulek skládá stejně nebo víc s p 0,26 až 0,58 na kombinaci, součet p 0,77.

**Meze:** průběžně; ostatní zařízení s nulou zásahů jsou až po doběhnutí. Přepočet bez uklouznutí (`kostra_inscription_subst.slips` prázdné) jsem dělala nad checkpointy mimo skript; stejná funkce s uklouznutím na vzorku 40 zásahů složí 31 (zbytek nejspíš vyčerpané hledání). Tolerance jedné chyby pouští i uklouznutí stavu, takže zásah je vlastnost tolerance, ne klíče.

**Soubory:** `scripts/archive/kostra_inscription_subst.py`, `scripts/archive/kostra_p4c_candidates.py`, `data/results/2026-10-22_kostra_p4c/kostra_p4c_jobs.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates/kostra_p4c_candidates_run.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates_nulls/kostra_p4c_candidates_nulls.txt`, FAKTA I155.

### Solver s naučeným pohybem kola (I156)

**Výsledek: slabé.** Pohyb mezi slovy jednou tabulkou posunů (M1) nad zamíchanými koly i nulami švu a místa ve 3 z 18 (ruka 1 0 ze 6, ruka 2 1, ruka 3 2; zisk 0,037 až 0,040 bitu na slovo, nejbližší nula o 0,0002 až 0,0024 níž). Tabulka podle poslední jednotky předchozího slova (M2) má všechny řádky stejné jako sloučená tabulka (ruka 2 written: každý řádek nahoře posun 7, sloučená 7 při 0,70), takže konec předchozího slova pohyb neřídí; nad zamíchanými koly ruka 2 v 5 ze 6, ale nad nulou švu jen v 1, ruka 3 ve 4 ze 6 nad všemi nulami. Krok po znaku (M3a): ruka 3 nad nulami ve 3 ze 6 podob s mezerou 0,007 až 0,020 bitu při zisku ~0,8, ruce 1 a 2 nic; nahoře posun 6 (0,42 až 0,46 v ruce 3), to je dvojice `o`→`k` (I157).

**Meze:** kontrola: M1 a M2 najdou zasazený krok i tabulku při F 0,3 a 0,5 (M2 tabulku při F 0,3 v 5 z 11 řádků), M3a krok po znaku při F 0,3; M3b (tabulka po znaku) kontrolou neprošel (32 % pohybů) a na rukopisu neběžel. Pevný model emise, 6 podob není nezávislých.

**Soubory:** `scripts/archive/solver_kolo_motion.py`, `data/results/2026-10-21_solver/2026-10-22_solver_kolo_motion_check/solver_kolo_motion_check_run.txt`, `data/results/2026-10-21_solver/2026-10-22_solver_kolo_motion/solver_kolo_motion_run.txt`, FAKTA I156.

### Geometrie řady: `o l r k t` na místech 0, 1, 3, 6, 10 (I157)

**Výsledek: vlastnost kola, ne textu.** Posuny 1, 3, 6, 10, které se solver M3a naučil, nesou dvojice `ol` (90 až 98 %), `or` (91 až 99 %), `ok` (96 až 99 %), `ot` (86 až 96 %): `o` stojí v řadě na místě 0, `l`, `r`, `k`, `t` na 1, 3, 6, 10 (trojúhelníková čísla). Sada posunů {1, 3, 6, 10} na pravé řadě nevyčnívá nad 19 zamíchanými řadami (0,173 až 0,206 proti mediánu 0,148 až 0,182, z −0,1 až +0,2) a rostoucí krok od začátku slova text nemá (z −1,2 až +1,8). Otázka, zda je to záměr: [analýza kola, řada sedmnácti](../remotefox/remotefox_analyza_kola.md#second-ring-the-row-of-seventeen).

**Meze:** kontrola najde zasazený rostoucí krok (z +5,4 až +7,0); pravděpodobnost takové polohy čtyř znaků na kole se zpětně spočítat nedá.

**Soubory:** `scripts/archive/analysis/row_shift_geometry.py`, `data/results/2026-10-22_row_shift_geometry/row_shift_geometry_run.txt`, FAKTA I157.

### Čtení zpět jako podmínka síta (I158)

**Výsledek: řeže silně.** Čtenář s kolem, klíčem a nastavením rozseká text na kusy; stroj, jehož text nejde jednoznačně přečíst zpět (víc čtení na 2 jednotky dopředu nad 0,10 ve všech 3 klíčích), padá. Ze 15 přeživších pater 1 až 3 vyřízne 13, z přeživších patra 1 344 z 381 (90,3 %). Aritmetika z pilotu: zbytek gramatiky 2,42e5 až 3,32e5 strojů, ~18 až 25 dní výpočtu místo 188.

**Meze:** kontrola jen dva krajní stroje (vlastní znak řady projde, náhodný řetězec padne); ze 23 zasazených strojů kontroly síta, včetně příkladů RemoteFoxe, projde 1, takže podmínka může řezat i správné stroje s homofony; odhad dní je aritmetika, ne měření.

**Soubory:** `scripts/archive/analysis/sieve_readback.py`, `data/results/2026-10-22_sieve_readback/2026-10-22_sieve_readback_check/sieve_readback_check_run.txt`, `data/results/2026-10-22_sieve_readback/2026-10-22_sieve_readback_pilot/sieve_readback_pilot_run.txt`, FAKTA I158.

### Stav ze začátku řádku (I159)

**Výsledek: slabé.** První znak řádku nese informaci o zbytku řádku nad nulou švu, stránky i obou zároveň v rukou 1 a 2 (všechny jednotky slov 3 a dál, nad nulou švu: ruka 1 +0,0045 až +0,0057 bitu, z 3,3 až 4,4; ruka 2 +0,0069 až +0,0081, z 5,3 až 7,5), v ruce 3 ne (+0,0005 až +0,0017, z 0,4 až 1,5). Síla je zhruba pětina až třetina zasazeného indikátoru (+0,0247).

**Meze:** kontrola prošla (indikátor nalezen, zamíchaný a stroj bez nastavení ne); indikátor sázený při F 0,3 je jedna síla, ne rozsah; znak navíc (I99) nese hlavně druhé slovo.

**Soubory:** `scripts/archive/analysis/line_start_state.py`, `data/results/2026-10-22_line_start_state/line_start_state_run.txt`, FAKTA I159.

### Odkud `q` na začátku slova (I160)

**Výsledek: `q` není volná předpona.** Na pěti stránkách (f66r, f49v, f58r, f85r1, f85r2; 441 slov na `o`) `q` závisí na konci předchozího slova (0,111 bitu, p < 0,003; po `-y` 61 % slov `q o` proti 35 % slov `o`) a na jednotce za `o` (0,214 bitu; `q o k` 79, `q o t` 36, `q o p` 9 proti `o t` 97, `o l` 62, `o k` 54, `o r` 27; `q o l` a `q o r` skoro nikdy). Šev tedy jde přes `q`. Značka nastavení, pravidlo a vazba na slovo se na této velikosti rozlišit nedají.

**Meze:** jen 5 stránek; kontrola: každý plant najde svůj podpis na spojených stránkách, ale `q` vázané na slovo vypadá jako značka (0,93) a šev spouští pravidlo (0,27); na jedné stránce je většina hypotéz nerozlišitelná.

**Soubory:** `scripts/q_origin.py`, `data/results/2026-10-22_q_origin/q_origin_run.txt`, FAKTA I160.

### Popisky a šifra se stavem (I161)

**Výsledek: popisky stav nepotřebují.** Rukopis je nejblíž stroji bez stavu (vzdálenost 6,1 proti 12,3 stav po oddílu, 19,8 po stránce, 34,5 volba po výskytu; 433 dobových textů, kontrola 72 až 95 % správně). Stejné slovo u různých druhů věcí stav nedokazuje: stroj bez stavu ho dá víc (72,8 ± 12,9 slov proti 53). Stav po stránce a volba po výskytu vyvráceny (stejná slova na různých stránkách u stejného druhu 0,441 proti 0,336 a 0,335). Stav nulovaný na začátku řádku popisky vyvrátit nemohou: popisek stojí sám na řádku, takže takový stroj je pro popisky bez stavu.

**Meze:** totožnost nakreslené věci dává přepis jen u znamení zodiaku (beran a býk na dvou stránkách); druh věci z typu místa.

**Soubory:** `scripts/label_state.py`, `data/results/2026-10-22_label_state/label_state_run.txt`, FAKTA I161.

### Vazba slovo → slovo (`word_link`) jako míra čteného textu (I162)

**Výsledek: platí jako míra stavu, ne klíče.** Vzájemná informace sousedních slov v řádku (celá slova, vnitřek bez krajních jednotek, jádro bez dvou, délka, top 20 slov, předvídatelnost dalšího slova) nad nulou na témž textu: přeházení slov v řádku, nebo švová nula (každé slovo vyměněné za slovo se stejnými okraji). Pojistka třídí čtení proti pásmu 9 dobových jazyků téhož tvaru: `degenerate` (pod pásmem rozmanitosti, kaše z pár slov), `garbage` (nad pásmem, cyklus), `language`, `none`. Na 23 zasazených strojích síta klesá podíl `language` se správností čtení: plný klíč 21, polovina 9, čtvrtina 8, nic 5; klíč 0 % při pravém stavu dá zase 21 (přejmenování písmen vazbu nemění), stav 0 % při pravém klíči 5. Míra tedy pozná, že stav a otočení sedí, ale klíč ne. Přirozená slova jazyků vyjdou `language` ve 23 z 27, guláš z půlek slov (písmena přeřezaná na délky slov rukopisu) jen v 5 z 27: jazyk rozsekaný jinak než po slovech míra neprozradí. Do síta: M28 (vnitřek proti švové nule) zasazené stroje 23 z 23 ve 100 % tahů, řeže 13 ze 102 náhodných strojů (hlavně jednotka slovo) → do příští kontroly síta ano; M28c (jádro) kontrolou neprošla (30 až 100 %); M28w (celá slova) řeže 2 ze 102 jako M13, nic navíc.

**Meze:** zkušební míra, ne pravidlo (RemoteFox 23. 10.); pořadí programů nemění, je to hlášený sloupec. Od v54 ho nese každý záznam `lamac_hruba` (pole `wl_*`) a `lamac_hruba_read`. Tvar 5 stránek (1 349 slov), 4 % lokálních chyb písaře.

**Soubory:** `scripts/word_link.py`, `scripts/archive/analysis/word_link_check.py`, `data/results/2026-10-23_word_link_check/word_link_check_run.txt`, `data/results/2026-10-23_word_link_check/2026-10-23_word_link_check_machines/word_link_check_machines_run.txt`, `data/results/2026-10-23_word_link_check/2026-10-23_word_link_sieve/word_link_sieve_run.txt`, FAKTA I162.

### Vazba slovo → slovo na rukopisu a zpětně (I163)

**Výsledek: slabé.** Pět stránek (f66r, f49v, f58r, f85r1, f85r2) proti švové nule ~0 (slovo −0,034, vnitřek +0,014, jádro +0,035 bitu). Celá kniha (32 819 slov) je nad švovou nulou (slovo +0,039, z 6,4; vnitřek +0,069, z 10,1; délka +0,011, z 15,0), ale jen zlomek dobových jazyků (celá slova +0,09 až +0,65) a nese to délka slov a mělký šev: jádro bez dvou krajních jednotek spadne na +0,011, šev tedy sahá dvě jednotky do slova. Třída `language` u celé knihy stojí na nule přeházení v řádku, kterou šev rozbíjí; na stejné špatné nule stálo i Rosettino +0,087 (šifrový text proti přeházení na stránce). Zpětně: 17 čtení rukopisu lamači (15 starých, 2 nejlepší programy s3b nově přežíhané) `degenerate`, 6 dalších čtení `lamac_hruba_read` 6 z 6 `degenerate`; 18 140 záznamů hruby s3c pod v54 (1 325 checkpointů) všechny `degenerate`. Zisk dvou přežíhaných programů s3b se nezopakoval.

**Meze:** čtení přes kanon, bucket; s háčkem `r`/`s` tatáž čísla na dvě desetinná místa. `degenerate` u hruby s3c je očekávané (nic nečte), míra je zkušební.

**Soubory:** `scripts/archive/analysis/word_link_check.py`, `data/results/2026-10-23_word_link_check/word_link_check_run.txt`, `data/results/2026-10-23_word_link_check/2026-10-23_word_link_retro/word_link_retro_run.txt`, `data/results/2026-10-23_word_link_retro_reads/word_link_retro_reads.txt`, `data/try/try_lamac-hruba-read_20261023T0325*`, FAKTA I163.

### Rosetta f66r v kanonu s jednou chybou písaře, celá (I164)

**Výsledek: slabé ne / slepé.** Hotovo 4 005 ze 4 005 dílů, 5 900 544 konfigurací. Nápis složí 9 252, všechny na zařízení `copy4proj_above` na řezu 34 (`k2c34` 878 + 2 174 + 2 252, `k4c34` 3 × 1 316; 7 410 sloučených, 1 738 po slovech); s lokální chybou písaře žádná, každý zásah potřebuje uklouznuté otočení, které písař udělat nesmí. Ani 104 zásahů bez prázdných položek (8 konfigurací × 13 variant švu) nemá klíč s nulou chyb. Dešifrování pěti stránek klíči těch osmi konfigurací dá kaši: přečteno 0,646 proti nulovým tabulkám 0,606 a náhodným klíčům 0,609; jazykový model z +6,9 proti nulám +3,1 je stopa napasovaného klíče. Kontrola čtení zpět neprošla: zasazená latina zašifrovaná první konfigurací se klíčem z nápisu nepřečte (z −1,33) a ani plný klíč ji nepřečte líp než náhodný (z +0,61), takže rodina `copy4proj_above` c34 je pro čtení zpět z principu slepá.

**Meze:** kontroly 73 293 nalezeno, 1 minuto, 30 836 bez plantu; 630 sloučených dílů a 350 po slovech nemá jediný plant (zařízení nenapíše všechna tři slova), u nich je „ne“ jen slabé.

**Soubory:** `scripts/archive/kostra_inscription_subst.py`, `scripts/archive/kostra_p4c_candidates.py`, `scripts/archive/analysis/kostra_p4c_readback.py`, `data/results/2026-10-22_kostra_p4c/kostra_p4c_jobs.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback/kostra_p4c_readback_run.txt`, FAKTA I164 (průběžně I155).

### Značka nastavení, pilot (I165)

**Výsledek: žádná poloha není pseudonáhodná značka.** Značka = znak, který kolo nenapíše, jen jím písař kolo nastaví (stavová: opíše znak řady u otočení; pseudonáhodná: vybere znak a kolo podle něj nastaví). Na pěti stránkách dohromady jsou první i poslední znak slova rozlišitelné a čtou se `driven` ve 12 z 12 čtení (stav, nebo žádná značka; to se rozlišit nedá); první znak řádku kontrola nerozliší. Na jednotlivých stránkách je skoro všechno nerozlišitelné. V sítu (200 strojů, patra 1 až 3) projde bez značky 15, s některou značkou 31 (18 nových), nejvíc s pseudonáhodnou (23) a stavovou (17) značkou na začátku řádku; stavová na konci slova 0. Přeživší jdou do `scripts/archive/sieve_marker_survivors.json`.

**Meze:** jen 5 stránek (RemoteFox 22. 10.); kontrola v tvaru každé sady stránek (latina, F 0,3, 4 % chyb).

**Soubory:** `scripts/archive/analysis/marker_position.py`, `scripts/archive/analysis/sieve_grammar.py`, `data/results/2026-10-22_marker_position/marker_position_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-23_sieve_pilot_marker/sieve_pilot_marker_run.txt`, FAKTA I165.

### Automat čtvrtin (I166)

**Výsledek: ne nebo nerozlišitelné; automat zůstává osou síta.** Stav = čtvrtina řady, ze které písař píše (RemoteFox 22. 10.); místo 9 nese ve čtvrtinách 1 a 2 `f`, ve 3 a 4 `p`. f/p jako viditelná půlka stavu: 81 výskytů na pěti stránkách, nerozlišitelné všude. HMM se čtyřmi stavy vázanými na kolo: pravé kolo 7., 8. a 11. z 20 (osa jednotka, slovo, řádek; 19 zamíchaných kol). Nápisy středu jako podmínky Mealy: p 0,073, nerozlišitelné. Vysoký znak K / FP / T nese buňku nad švovou nulou (pět stránek z +12,8, f58r a f85r1 zvlášť), pořadí po řádku ne. Přítok do čtvrtiny 1 kontrolou neprošel (míra neoddělí start řádku od návratu); normovaný obsazeností dá rukopis spíš vysoko (20., 18. a 11. z 20), test uzavřen.

**Meze:** jen 5 stránek; testy vidí čtvrtinu jen přes to, co kolo píše, čtvrtina, která volí jen vstup otevřeného textu, je jim neviditelná.

**Soubory:** `scripts/archive/analysis/quarter_automaton.py`, `data/results/2026-10-22_quarter_automaton/quarter_automaton_run.txt`, FAKTA I166.

### Fyzický šev z geometrie kola (I167)

**Výsledek: ne pro paprsek a sousední položku, slabé pro čtvrtinu.** Po poslední jednotce slova stojí kolo na položce, která ji nese; další slovo začne první jednotkou položky s ní svázané (paprsek na jiný prstenec, táž čtvrtina, další nebo předchozí položka). Ze 102 pravidel (prstenec × vstup značka / konec / cokoli × vztah) na knize (8 podob a rozdělení rukou, 8 594 až 29 281 dvojic) žádné s p ≤ 0,01 proti rozdaným prstencům; na pěti stránkách jedno v podobě careful a jiné v loose (náhoda čeká 1), nad všemi 19 zamíchanými koly na obou nikde.

**Meze:** kontrola našla 2 ze 3 zasazených pravidel (paprsek z +32,1 a +58,0), pravidlo čtvrtiny ne (z +1,4), takže čtvrtina jen slabé; bez klíče.

**Soubory:** `scripts/archive/analysis/seam_physics.py`, `data/results/2026-10-22_seam_physics/seam_physics_run.txt`, FAKTA I167.

### Síto strojů v poolu: kontrola a pilot `l2` (I168)

**Výsledek: kontrola prošla, cena je známá.** Síto strojů se všemi osami (program, pravidlo otočení, pravidlo buňky, automat čtvrtin, osy písaře) po rukách 1, 2, 3. Kontrola (9 jazyků v losu, 23 zasazených strojů přes všechny hodnoty nových os): patro 1 projdou všechny, patra 2+3 drží 13 podmínek (M2 M3y M4 M6 M7 M8 M9e M9a M11 M13 M15 M27h M27x) se společnou propustností ≥ 95 %; M1 sám 95 %, ze společné sady vypadl; čtení zpět 22 z 23 (jen značka, ne patro). Pilot `l2` (240 jader): patro 1 vyřadí 14,6 %, čtení zpět by vyřízlo 91,2 % zbytku, patra 2+3 vyřadí po rukách 95,1 / 99,5 / 97,1 % (ruka 2 hlavně M11). Cena `l2`: bez řezu 139,7 jádro-s na jádro, ~50 dní poolu, pro nějakou ruku zbude 5,83 % jader; se čtením zpět jako řezem 11,0 jádro-s, ~4 dny, 1,67 %. Ve frontě (RemoteFox 23. 10.): napřed řez (`sieve_pool_l2_cut`, 17 323 úloh), za ním doplněk (`sieve_pool_l2_compl`, 143 912 úloh, jen jádra, která řez vyřízl; řez + doplněk = síto bez řezu).

**Meze:** čtení zpět je neověřená podmínka (I158), řez může vyhodit správný stroj s homofony, proto doplněk; 4 ze 672 nastavení písaře na jádro = dolní mez; indikátor jako řidič otočení v pilotu nepřežil v žádném jádře.

**Soubory:** `scripts/archive/sieve_pool.py`, `scripts/archive/sieve_axes.py`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_pilot_l2/sieve_pool_pilot_l2_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_pilot_l2_m1/sieve_pool_pilot_l2_m1_run.txt`, FAKTA I168.

### Přepočet DIVNE, PÍSAŘŮ a SIFRA v abecedě kola (I169 až I171)

**Výsledek: závěry drží kromě tří.** Funkce původních skriptů puštěné na EVA se sloučenými volnými tvary (reprodukují uložená čísla) a na kanonu ve čtyřech pevných čteních lavic a lavice s `s`/`r`/`d`. Ruka 2 bez slučování `k`/`t`, `ee`/lavice a `aiin`/`ain` nemá opakované řady slov v rozsahu skutečných textů (4 až 5 z tisíce, v EVA 29; I169); herbář A a B se délkou slova neliší (4,17 / 4,24, v EVA 3,76 / 4,21) a slova nejsou skoro stejně dlouhá (I170); „ruce 2 a 3 mají málo koncovek“ platilo jen v EVA (I171).

**Meze:** čtyři pevná čtení místo alternativ po výskytu (dočasná mez); čísla po rukách v FAKTA.

**Soubory:** `scripts/archive/analysis/canon_recount.py`, `data/results/2026-10-23_canon_recount/canon_recount_run.txt`, FAKTA I169 až I171.

### Periodický skip: Rosetta f66r a pilot síta (I172)

**Výsledek: nerozhodnuto (nevyvrácené, jen neodlišitelné).** Otočení vynechané podle pravidla (perioda N 2 až 12 písmen nebo každá k-tá hranice slova, posun ±1 nebo ±krok, fáze volná na řádek) je osa algoritmu, ne chyba písaře. Nápis f66r s 0 chybami písaře složí 64 rozvrhů skipu (perioda 56, latinka 8), všechny právě s klíči uklouznutého řešení z I164; nulové tabulky složí 269 (perioda 202, latinka 41, šifra 26), žádný s takovým klíčem. Kontrola (zasazená latina s periodickým a se slovním skipem) neprošla: plný klíč se správným rozvrhem LM z +0,68 / −0,41 proti náhodným klíčům až +2,66 (pod pevnou náhodou na stránku +1,22 / +0,35 v ZL, +1,13 / +0,43 se čteními RemoteFoxe, náhodné až +2,37). Dešifrování pěti stránek se skipem pravé klíče nad běh bez skipu nezvedne (bez skipu průměr LM z +7,35, se skipem +5,82, max +12,66; nuly a náhodné klíče se skipem průměr +1,22, max +5,57). Pilot síta (240 párů `l2`: stroj se skipem proti dvojčeti bez něj): čtení zpět se liší v 0,5 % párů, stejně jako dvojče s jiným seedem; množina přeživších rukou v patrech 2+3 o 11,8 % víc než šum, ale jen ze 17 párů a šum sám 17,6 %; čtenář bez skipu text se skipem nepřečte v 92,2 % párů.

**Meze:** zařízení Rosetty je pro čtení zpět slepé (I164), takže kontrola padá na zařízení, ne na skip; pilot síta má 17 párů v patrech 2+3, „vidí“ jen podle prahu 5 %; plné periodické vynechání v sítu zůstává otevřené.

**Soubory:** `scripts/archive/analysis/kostra_p4c_skip_readback.py`, `data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback/kostra_p4c_skip_readback_run.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control/kostra_p4c_skip_readback_control_run.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control_seeded/kostra_p4c_skip_readback_control_seeded_run.txt`, `data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox/kostra_p4c_skip_readback_control_seeded_remotefox_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_skip_pilot/sieve_pool_skip_pilot_run.txt`, FAKTA I172.

### Holá lavice (ZL `ch`) jako `ee`, nebo `e` (I173)

**Výsledek: kolo `ee` od `e` nerozliší; síto bere obojí a kontrola s tím prošla.** Pět stránek (čtení RemoteFoxe f49v a f66r, jinde ZL; 418 lavic): zisk jednotek na kus kola nad nulou A (`ee`) +0,343, B (`e`) +0,287, C (vlastní jednotka) +0,296 (z 5,2 / 5,5 / 5,8), ale kontrola míry kola neprošla: pravé čtení vyjde navrch v 9 z 18 zasazených textů (v ZL 11 z 18, pod pevnou náhodou na stránku 11 a 10). Lavice stojí na začátku běhu `e`: v knize (ZL, 34 863 slov odstavců) 9 981 na začátku proti 158 dál v běhu (63 : 1), na pěti stránkách 412 : 5 (82 : 1). Volbu lavice proti `e e` předpovídá znak před během: po začátku slova lavicí 99 %, po `p`/`f` 96 až 100 %, po `k` 21 až 60 % a po `t` 39 až 86 % podle ruky. Jestli volba nese stav, na pěti stránkách nevyjde (žádný činitel nad z 3); v knize nese hlavně stránku (z 26,2), znak za během a předchozí volbu na řádku (z 12,8). Síto (lavice čtená po slově `ee` nebo `e`, pásmo = obal obou, 29 plantů): kontrola prošla, drží 16 podmínek (M2 M3a M3y M4 M6 M7 M8 M9e M9a M11 M13 M14b M15 M27h M27x M28), nové řidiče otočení zařazeny; plant čtený s lavicí `e` projde jen obalem (nejmenší společná propustnost obal 95 %, samotné `ee` 55 %, samotné `e` 15 %).

**Meze:** pět stránek je málo na míru kola; pravidlo „po vysokém znaku zvlášť, jinde lavicí“ je kandidát z tabulky, ne test; strana stroje v sítu zůstává kanonická (`ee`).

**Soubory:** `scripts/bench_reading_axis.py`, `data/results/2026-10-23_bench_reading_axis/bench_reading_axis_run.txt`, `data/results/2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_zl/bench_reading_axis_zl_run.txt`, `data/results/2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_seeded/bench_reading_axis_seeded_run.txt`, `data/results/2026-10-23_bench_reading_axis/2026-10-23_bench_reading_axis_seeded_zl/bench_reading_axis_seeded_zl_run.txt`, `data/results/2026-10-22_sieve_targets/2026-10-23_sieve_targets_bench_e/sieve_targets_bench_e_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt` (stav v56 v historii souboru), FAKTA I173.

### Pevná náhoda na stránku a přepočet pod čteními RemoteFoxe (I174)

**Výsledek: žádný verdikt FAKTA se neobrátil.** Proudy náhody se odvozují z (seed, stránka nebo skupina, účel), ne z jednoho proudu přes stránky; los stránky se nehne s textem jiné stránky (test: f49v vyříznutá, ostatní stránky bit po bitu stejně). Analýzy pěti stránek přepočítané pod ZL i pod čteními RemoteFoxe (f49v, f66r): posuny jen na prazích kontrol. I159: zasazený indikátor +0,0207 (dřív +0,0247), ruce 1 / 2 / 3 nad nulou švu +0,0044 až +0,0056 / +0,0071 až +0,0079 / +0,0005 až +0,0017 bitu, tedy pětina až dvě pětiny plantu. I164: přečteno 0,646 proti nulovým tabulkám 0,606 a náhodným klíčům 0,611 (čtení RemoteFoxe 0,646 / 0,607 / 0,611), zasazená latina plným klíčem z −0,37 (−0,40). I165: první znak řádku je s 30 planty na pěti stránkách rozlišitelný (síla 90 / 91 %), rukopis vyjde pseudonáhodný v 8 z 12 čtení (ZL) a 7 z 12 (čtení RemoteFoxe), ale nese ho jen zbytek prvního slova, takže nejspíš stavba slova, ne značka. I166: Mealy p 0,092 (0,089), vysoký znak K/FP/T v buňce z +12,5 (+13,0); HMM čtvrtin na f66r 18., 7. a 7. z 20, na f49v 5., 9. a 3. z 20 (nerozlišitelné).

**Meze:** staré výpisy se bit po bitu nezopakují (jiný los); čtení RemoteFoxe pokrývá jen f49v a f66r; I99 tím přechází na „nerozhodnuto“.

**Soubory:** `scripts/page_seed.py`, `scripts/page_readings.py`, `data/*_seeded_run.txt`, `data/*_seeded_remotefox_run.txt`, `data/*_remotefox_run.txt`, `data/results/2026-10-22_marker_position/2026-10-23_marker_position_five_reps30_seeded/marker_position_five_reps30_seeded_run.txt`, `data/results/2026-10-22_marker_position/2026-10-23_marker_position_five_reps30_seeded_remotefox/marker_position_five_reps30_seeded_remotefox_run.txt`, FAKTA I174.

### Síto: M11 u ruky 2 jen značka (I175)

**Výsledek: rozhodnutí RemoteFoxe 23. 10.** M11 (shlukování 20 nejčastějších slov v blocích po 200) má ruka 2 vysoko (2,36; ruka 1 1,77, ruka 3 2,02; přes všechny podoby 1,66 až 2,51), a jako řez vyřízla v prvních dílech `l2x` skoro všechna jádra ruky 2. U ruky 2 proto M11 jen značí: verdikt jde přes ostatní podmínky, měření (texty, losy) zůstává stejné, ruce 1 a 3 bit po bitu beze změny; záznam nese starý verdikt, značené hodnoty a výjimku. Kontrola měření 2: plant ruky 2 projde bez M11 aspoň tak často jako s ní.

**Meze:** u ruky 3 M11 řeže dál; jestli je vysoké shlukování ruky 2 vlastnost textu, nebo obsahu stránek, neměřeno.

**Soubory:** `scripts/archive/sieve_pool.py` (`MARK_ONLY`), `data/results/2026-10-22_sieve_targets/2026-10-23_sieve_targets_bench_e/sieve_targets_bench_e_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, FAKTA I175.

### Dvoufázové síto (I176)

**Výsledek: ne.** Malý vzorek textů (1 až 24 ze 180 na ruku) by smel jádro vyříznout jen s okrajem nad nejhorší procházející rukou; na 94 jádrech (280 dvojic jádro × ruka, 105 projde plné patro 2+3) tak vyřízne nejvýš 15 ze 175 padajících (~2 % ušetřených textů, bez rezervy). Jeden písař × 3 jazyky × 1 F s okrajem 1 vyřízne 37 ze 105 procházejících. Padající ruce padají společně: jen 22 / 43 / 317 z ~2 100 až 2 300 (ruce 1 / 2 / 3) mají podmínku mimo ve všech 180 textech.

**Meze:** 94 jader z checkpointů měření 1.

**Soubory:** `scripts/archive/sieve_two_phase.py`, `data/results/2026-10-24_sieve_two_phase/sieve_two_phase_run.txt`, FAKTA I176.

### Síto zrychlené, verdikty bit po bitu (I177)

**Výsledek: platí.** (1) Jádra slepá k řidiči otočení (`sieve_axes.rule_blind`: 6 108 z 21 504 tříd program × buňka × automat, 28,4 % jader, 76 % jádro-sekund řezu `l2x`) píšou pod každým pravidlem týž text, takže se třída počítá jednou (prostor `l2xd`). (2) Patra 2+3 měří text jen do první padlé podmínky a přeskočené losy „spálí“, takže verdikt, pády a značky jsou jako plné měření; na 8 jádrech 2 258 → 958 s (−58 %). (3) Dvojčata programů (výstup obloukem na týž prstenec = paprsek, na sousední = projekce; 42 ze 192 programů délky 2) se nepouštějí, berou záznam dvojčete; přejmenování znaků jako symetrie neplatí. (4) Nativní jádro v C (chůze, čtení zpět, spálení losů, M1 M2 M3a M3y M9e M9a M14 M28; generátor = MT19937 Pythonu, `-ffp-contract=off`, `log2` z libm) pro x86_64 i aarch64, shodné s Pythonem bit po bitu; patra 2+3 221 → 28 ms na text (×7,9), přehrané úlohy ×5,7 až ×7,1. Profil v Pythonu: chůze 39 %, M1 27 %, spálení 14 %, M14 5 %.

**Meze:** čistá optimalizace, výsledky se nemění; aarch64 běží v C až po prošlém selfchecku na stroji.

**Soubory:** `scripts/archive/sieve_pool.py`, `scripts/archive/sieve_axes.py`, `scripts/archive/analysis/sieve_targets.py`, `scripts/archive/native_sieve.py`, `scripts/archive/native_sieve.c`, `scripts/archive/build_native_sieve.py`, `scripts/archive/sieve_profile.py`, `data/results/2026-10-24_sieve_profile/sieve_profile_run.txt`, `data/results/2026-10-24_sieve_profile/2026-10-24_sieve_profile_native/sieve_profile_native_run.txt`, `tests/archive/test_sieve_twins.py`, `tests/archive/test_native_sieve.py`, FAKTA I177.

### Inverzní síto bez klíče (I178)

**Výsledek: kontrola neprošla.** Text se čte zpátky strojem bez klíče (buňka = znak, skryté otočení řádku nebo stránky podle nejlepšího čtení, Viterbiho řez, výplně přeskočené); skóre = vazba slov čtení a pokrytí nad nulou s jednotkami zamíchanými ve slovech. Na 16 zasazených textech (8 strojů, latina a stará čeština, tvar ruky 2) dá vazba slov pravý stroj na první místo v 0 z 16 (první nebo shodně v 10); pokrytí ho dá první mezi náhodnými v 10 z 16, `cover_x` první v 6 z 16 (u strojů s víceznakovými kusy +0,37 až +0,47). Na rukopisu (914 přeživších síta měření 1 a 300 náhodných jader, ruce 1 až 3) přeživší nad náhodnými nevystoupí: `cover_x` přeživších nejvýš +0,063 / +0,087 / +0,071, náhodných +0,058 / +0,079 / +0,074.

**Meze:** řídká čtení cizích strojů nafukují odhad vzájemné informace; netestované záchrany: srovnání při stejném pokrytí, token odolný proti jedné chybné buňce; přeživší byli z vadného měření 1 (I180). C jádro ~0,14 s na stroj.

**Soubory:** `scripts/archive/analysis/inverse_sieve.py`, `scripts/archive/inverse_native.py`, `scripts/archive/inverse_native.c`, `scripts/archive/build_inverse_native.py`, `data/results/2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_check/inverse_sieve_check_run.txt`, `data/results/2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_check_small/inverse_sieve_check_small_run.txt`, `data/results/2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_manuscript/inverse_sieve_manuscript_run.txt`, `data/results/2026-10-24_inverse_sieve/2026-10-24_inverse_sieve_bench/inverse_sieve_bench_run.txt`, FAKTA I178.

### Přeživší `l2xd` ruky 2 (I179)

**Výsledek: žádný ruku 2 nečte.** Šest jader, která pro ruku 2 přežila i s M11 jako řezem (měření 1). Čtení zpět 0,0 u tří jader `in3sign` je na buňkách skutečné, ale slepé ke klíči: 10 buněk, každá píše jediný kus, 9 z 19 písmen latiny padne na sdílenou buňku, jádro je slepé k pravidlu otočení; v souhrnu má čtení zpět 0,0 671 z 914 přeživších, z toho 615 slepých s méně buňkami než 19 písmen. Zasazená latina se přečte jen u jader 4 a 6 (klíč 100 a 91 %), u 1 až 3 a 5 ne. Ruka 2 vyjde se ziskem +0,31 až +0,40 (náhodná jádra medián +0,164, max +0,378), ale čte opakovanou kaši (`ein nin nin en`), pod ziskem plantu (+0,669, +0,429).

**Meze:** u jader 1 až 3 a 5 kontrola neprošla, tam nerozhodnuto; zisk je nejlepší z devíti jazyků.

**Soubory:** `scripts/archive/analysis/hand2_survivor_read.py`, `data/results/2026-10-24_hand2_survivor_read/hand2_survivor_read_run.txt`, FAKTA I179.

### Dvě vady síta a měření 2 (I180)

**Výsledek: platí; měření 1 přeživší nadsazovalo.** (1) Čtení zpět porovnávalo buňky, takže klíč 19 písmen složený na méně buněk četl zpět s 0,0; čtenář teď rozlišuje písmena (víc písmen na jedné buňce je víceznačných). (2) Výplně byly slova rukou 2+3, takže při F 0,3 až 0,5 byla polovina „šifry“ rukopis; výplň je teď kus, který kolo napíše pro náhodné písmeno (pravidlo švu volí jen první symbol). Dopad na 13 856 záznamů měření 1, které došly do pater 2+3: čtení zpět na písmenech nechá z přeživších ruky 1 297 z 1 081, ruky 2 732 z 1 638, ruky 3 108 z 215. Neutrální výplně na vzorku přeživších: patra 2+3 projde dál ruka 1 0 z 31, ruka 2 8 z 31 (z toho 5 čte zpět na písmenech), ruka 3 2 ze 3 (0); z jader dřív vyříznutých u všech rukou projde nově ruka 2 11 z 60 (2 čtou zpět). Cena měření 2: řez ~0,4 dne poolu (638 jádro-hodin), doplněk ~21 dní (30 266 jádro-hodin).

**Meze:** vzorek 60 + 60 jader pro neutrální výplně; obě vady opraveny v Pythonu i v C bit po bitu, záznamy nesou verzi měření a měření se nemíchají.

**Soubory:** `scripts/archive/sieve_axes.py`, `scripts/archive/sieve_pool.py`, `scripts/archive/native_sieve.c`, `scripts/archive/analysis/sieve_fix_impact.py`, `data/results/2026-10-24_sieve_fix_impact/sieve_fix_impact_run.txt`, `data/results/2026-10-24_sieve_fix_impact_cost/sieve_fix_impact_cost_run.txt`, FAKTA I180.

### Kontrola síta, měření 2 (I181)

**Výsledek: kontrola prošla.** 29 zasazených strojů, 11 z nich na novém čitelném programu (méně buněk než 19 písmen: vstupy znakem, prstenec 2), 9 ztrátových (automat posouvá výstup, žádný program délky 2 tam 19 písmen zpět nepřečte) jen pro patra 2+3. Drží 16 podmínek: M1 M2 M4 M6 M7 M8 M9e M9a M11 M13 M15 M16 M21 M27h M27x M28 (proti měření 1 navíc M1, M16, M21, bez M3a, M3y, M14b). Čtení zpět × patra 2+3 nejméně 95 % u každého čitelného plantu; rozházený stroj padá (amb2 0,971); nové řidiče otočení zařazeny (dvojče bez osy padá ve 100 %); plant ruky 2 projde bez M11 aspoň tak často jako s ní.

**Meze:** ztrátové planty kontrolují jen patra 2+3. **Výhrada:** „ztrátové“ a „ne“ pro vstupy z řady sedmnácti a ze znaků platí jen pro čtenáře bez jazyka (amb2) a abecedu 19 písmen; čtenář s trigramem jazyka tytéž planty čte zpět ve 100 % losů (lmcer 0,008 až 0,018 proti amb2 0,124 až 0,210, [I187](#kontrola-sita-mereni-3-i187)), osa abecedy pod merge a drop taky ([I185](#osa-abecedy-sita-i185)). Řez měření 2 (fold) dojel, 2 595 z 2 595 úloh; přeživší ruka 1 263, ruka 2 891 (s M11 jen jako značkou), ruka 3 9 jader, ověření luštěním: nikdo nečte svou ruku ([I184](#overeni-prezivsich-sita-lustenim-verze-2-i184)).

**Soubory:** `scripts/archive/sieve_pool.py`, `scripts/archive/sieve_pool_check.json`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, FAKTA I181.

### Stavební kameny šifrového textu (I182)

Otázka RemoteFoxe (24. 10.): z jakých kusů se skládá šifrový text, sedí na kole a jaké kolo by je skládalo?

**Výsledek: ne pro tři míry, kontroly prošly.** Rukopis se rozloží (MDL, po rukách; ruka 2 nahoře `y`, `ol`, `qok`, `dy`, `eedy`; `qoke|dy`, `qok|eedy`), ale kusy leží na f57v souvisle stejně často jako na kole s přeházenými položkami nebo rozdanými do jiných prstenců (z −0,6 až +0,7), celými slovy kola jsou méně často než náhodná slova textu (z −4,1 až −6,4) a z přechodů se pořadí řady nevrátí (nejlepší cyklus = pořadí slova `olkeedy`). Kontroly strojů kola (celá položka, chůze po prstenci, chůze po řadě; cizí kusy F 0,3, 4 % lokálních chyb) řez i polohu najdou (z +7,8 až +11,8).

**Meze:** jen stroje, které čtou souvislý úsek prstence, celou položku nebo jdou po řadě; Albertiho krok po písmenu ne. Psát stejnou pozici znovu je zdarma, paprsek stojí krok; položky s `sh` v prvním čtení; seriace jen řady, ne prstenců 1, 3, 4.

**Soubory:** `scripts/cipher_units.py`, `data/results/2026-10-24_cipher_units/cipher_units_run.txt`, `data/results/2026-10-24_cipher_units_rs/cipher_units_rs_run.txt`, FAKTA I182.

### Ověření přeživších síta luštěním, verze 1 (I183)

**Výsledek: slabé; žádný přeživší nečte svou ruku, většina neověřitelná.** Každý přeživší řezu měření 2 (`l2xd2`, fold; ruka 1 263, ruka 2 891 s M11 jako značkou, ruka 3 9 jader; 597 skupin čtení) rozlámán na své ruce jako v I179, se zasazenou latinou a starou češtinou téhož stroje mezi blízkými a vzdálenými náhodnými stroji. Nečte 93 / 289 / 1 jader, neověřitelné 170 / 602 / 8; nejvyšší z ruky nad nulou přes 597 skupin je +2,7, maximum šumu.

**Meze:** neověřitelné hlavně tam, kde vzdálený náhodný stroj přebije zisk plantu (i při klíči 70 až 90 %): výplň měření 2 je kus náhodného písmene, půlí zisk pravého stroje a vzdálený stroj má zisk z rozsekání kusů. Nahrazeno verzí 2 (I184).

**Soubory:** `scripts/archive/sieve_survivor_read.py`, `data/results/2026-10-24_sieve_survivor_read/sieve_survivor_read_run.txt`, `data/results/2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read_probe/sieve_survivor_read_probe_run.txt`, FAKTA I183.

### Ověření přeživších síta luštěním, verze 2 (I184)

**Výsledek: ne; žádné jádro nečte svou ruku.** Stroje se srovnávají délkou popisu textu na jednotku (bity čtení + přeskočené jednotky) proti vlastnímu trigramu jednotek textu (povrch) a 12 vzdáleným strojům, zisk ruky proti ziskům plantů. 320 z 320 úloh, 597 skupin, 1 163 jader: nečte 154 / 512 / 5, neověřitelné 109 / 379 / 4; proti verzi 1 rozhodne o 248 jader víc, všechna jako „nečte“ (tabulka v1 → v2 na konci výpisu). Žádná z 597 skupin nemá dl pod povrchem (dl − povrch nejméně +0,283, medián +0,732); pod nejlepším strojem z poolu je 86.

**Meze:** kontrola na 14 skupinách (dvě kola) prošla: planty čtené 12 → 19 z 28, rozhodnutelné skupiny 3 → 9 ze 14, druhá latina téhož stroje 9 z 9, latina s přeházenými písmeny 0 z 9, náhodný stroj z poolu jako kandidát 3 z 216; výběr skupin s klíčem ≥ 85 % je záměrně zaujatý k rozhodnutelným. U 492 neověřitelných jader je „nečte“ slabé. Přeživší jsou z měření 2 (čtenář bez jazyka, abeceda 19 písmen).

**Soubory:** `scripts/archive/sieve_survivor_read.py`, `data/results/2026-10-24_sieve_survivor_read/2026-10-25_sieve_survivor_read2/sieve_survivor_read2_run.txt`, `data/results/2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read2_check/sieve_survivor_read2_check_run.txt`, `data/results/2026-10-24_sieve_survivor_read2_check1/sieve_survivor_read2_check1_run.txt`, FAKTA I184.

### Osa abecedy síta (I185)

Otázka RemoteFoxe (24. 10.): klíč s 19 písmeny na kole s méně buňkami vyřadí řadu sedmnácti a vstupy podle znaku z předpokladu, ne z rukopisu; historicky Alberti 20 písmen.

**Výsledek: platí.** Otevřená abeceda se zmenší přesně na počet buněk vstupu: merge (pevné pořadí sloučení po Albertim) nebo drop (vynechat nejvzácnější písmena). 8 z 12 vstupů gramatiky má méně buněk než 19 (řada sedmnácti 15 až 16, znaky 10 až 17). Ztrátové planty pod fold čtou zpět v 0 až 45 % losů, pod merge a drop ve 100 %, patra 2+3 všude 100 %; plant 22 (17 buněk) čte zpět ve všech třech. Fold proti měření 2 bit po bitu.

**Meze:** sloučení a pořadí vynechání doplnil agent (osa, ne pevná volba); merge vynechá 0,6 až 5,5 % písmen podle jazyka (9 jazyků), drop při 10 buňkách 17,2 až 21,6 %. Merge měření 2 nedojel celý, pokryje ho měření 3.

**Soubory:** `scripts/archive/analysis/sieve_alphabet.py`, `scripts/archive/analysis/sieve_grammar.py`, `data/results/2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_check/sieve_alphabet_check_run.txt`, `data/results/2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_letters/sieve_alphabet_letters_run.txt`, `data/results/2026-10-24_sieve_alphabet/2026-10-24_sieve_alphabet_regress/sieve_alphabet_regress_run.txt`, FAKTA I185.

### Audit čtení zpět síta (I186)

**Výsledek: zčásti artefakt.** Na vzorku 480 jader, která řez měření 2 vyřízl (40 na vstup), je víceznačnost čtení zpět skoro celá z kola (kusy různých buněk vypadají stejně; amb2 ≤ 0,1 0 z 480). Řez ale měřil čtenáře bez jazyka a tři náhodné klíče: čtenář s trigramem písmen (≤ 10 % chybných písmen) přečte 147 z 480 = 30,6 %, s navrženým klíčem 34,6 %. Vstupy z řady sedmnácti čte 12 až 19 ze 40, ze znaků prstenců 1 a 3 1 až 4 ze 40.

**Meze:** vzorek, ne celé síto; kontrola: 29 plantů projde, rozházený a slepý stroj padají. Z auditu vzniklo měření 3 (I187).

**Soubory:** `scripts/archive/analysis/sieve_readback_audit.py`, `data/results/2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_sample/sieve_readback_audit_sample_run.txt`, `data/results/2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_measure/sieve_readback_audit_measure_run.txt`, `data/results/2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_measure_designed/sieve_readback_audit_measure_designed_run.txt`, `data/results/2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_control/sieve_readback_audit_control_run.txt`, `data/results/2026-10-24_sieve_readback_audit/2026-10-24_sieve_readback_audit_control_designed/sieve_readback_audit_control_designed_run.txt`, FAKTA I186.

### Kontrola síta, měření 3 (I187)

**Výsledek: kontrola prošla.** Čtení zpět čtenářem s jazykem (lmcer ≤ 0,10, hodnota v záznamu, práh jde dolů bez přepočtu), klíč náhodný nebo navržený a abeceda fold / merge / drop jako osy. 88 variant 29 plantů: čtení zpět ve 100 % losů, tytéž texty s chybným klíčem padají ve 100 %, rozházený a slepý stroj padají; drží 15 podmínek (bez M2, která společně s ostatními nedosáhla 95 %); fold s náhodným klíčem dá text měření 2 bit po bitu. Osa výstupu vztaženého k jednotce, kterou se vstoupilo (RemoteFox: „napiš od `aiin` dál“; prostor `l2u`): 40 variant 16 plantů, čtení zpět 100 %, čtenář bez osy (celá položka) padá ve 100 %, patra 2+3 ≥ 95 %.

**Meze:** M2 vyřadil agent; směr, délka a konec položky jsou osy agenta; prostor `l2uo` (výstup na jiném prstenci) a zbytek `l2u` (navržený klíč, drop) čekají na rozhodnutí o ceně. Řez `l2u3` běží (průběžná čísla v [rodině](distributed/rodiny/sito_stroju.md)).

**Soubory:** `scripts/archive/sieve_pool.py`, `scripts/archive/analysis/sieve_lmreader.py`, `scripts/archive/analysis/sieve_grammar.py`, `scripts/archive/sieve_pool_check_m3.json`, `scripts/archive/sieve_pool_check_m3u.json`, `data/results/2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3/sieve_pool_check_m3_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3u/sieve_pool_check_m3u_run.txt`, FAKTA I187.

### Horní mez pokrytí rukopisu kolem (I188)

Otázka z auditu 25. 10.: nejlepší programy hrubé síly píšou na rukopisu 0,11 až 0,18 kusů (I140). Je to inventář kola, nebo model otočení a výstupu programů? Tady se povolí všechno: kterákoli položka, kterékoli otočení, kterýkoli souvislý podřetězec textu položky, pro každý kus znovu. Co zůstane nepokryté, nenapíše žádný program kola; co je pokryté, je jen strop.

**Výsledek: inventář jednotek kola pokryje 98 až 99 % jednotek textu; delší kusy kolo nedává líp než náhodná slova knihy.** Pět stránek / ruce 1 / 2 / 3 s libovolným podřetězcem: jednotky 98,9 / 98,3 / 98,1 / 97,4 %, celá slova 95,1 / 93,9 / 92,1 / 88,9 %; nepokryté jsou skoro jen varianty rodiny `a` (`ain`, `air`, `an`, `aiiin`; s rodinou `a` jako jedním znakem zbývá 0,2 až 0,8 %). Jednoznakové položky prstence 4 samy pokryjí 89 až 94 % jednotek, všechny jednoznakové položky 91 až 95 %, řada sedmnácti 84 až 88 %, celé položky 92 až 95 % jednotek a 67 až 81 % celých slov. Celé slovo se složí v průměru ze 2,02 / 1,82 / 1,93 / 1,96 kusů, nejdelší kus 3,06 až 3,12 jednotky. Proti kolu, kde je každá položka nahrazená náhodným slovem rukou 1 až 3 stejné délky (20 losů), kolo f57v nevyčnívá: pět stránek z +0,7 (kusů na slovo) a −0,9 (nejdelší kus), ruka 2 z +4,8 a −3,7, tedy kolo je horší (jeho slova jsou v knize vzácná, I84, I182). Nula s rozdanými jednotkami dává z −7,0 a +8,6, ale měří jen to, že položky kola jsou stavěné jako slova knihy (I88).

Co z toho plyne: číslo 0,11 až 0,18 z I140 není inventář, je to model programů (jeden druh výstupu, jedno otočení na stránku nebo slovo). Pokud kolo text píše, píše ho po jednotkách (písmeno → znak, s volbou výskytu nebo otočením po písmenu), ne opisem víceznakových kusů položek; „cizí kusy F“ hrubé síly a síta jsou pak důsledek vynuceného výstupu po kusech při pevném otočení.

**Meze:** strop, ne test: po jednotkách pokryje text každý inventář, který má abecedu (stránka textu taky). Kontrola míry: vlastní text kola (prstence 1 a 3) celými položkami 100 %; ruka 2 s přeházenými jednotkami uvnitř slov potřebuje 2,80 kusu na slovo místo 1,93. Čtení kola podle RemoteFoxe (`f57v_reading.joined`), první čtení položky; slovo bere čtení kanonu s nejmenším počtem nepokrytých jednotek; `k`/`t` a `p`/`f` zvlášť, bez háčku `r`/`s`; 24 čtení na slovo nejvýš.

**Soubory:** `scripts/wheel_coverage_bound.py`, `data/results/2026-10-25_wheel_coverage_bound/wheel_coverage_bound_run.txt`, FAKTA I188.

### Kolo otočené po každém písmenu, generátory bez luštění (I189)

Teorie `otoceni_po_pismenu` po I188: jediný tvar, při kterém kolo text píše, je po jednotkách. Napíše takový stroj text se stavbou slova rukopisu? Dva generátory: písmenový stroj (písmeno → jednotka prstence za řezem, otočení krokem nebo podle zobáčku, reset na stránce / řádku / slově, rám žádný nebo z jádra s voličem ze švu, z místa nebo z prstence 3) a stroj s počítadlem (šibenice podle písmene, běh `e` podle otočení: čtvrtina, mod 4, cyklus 3 3 2 2 1 0, `e` prstence 3 pod zobáčkem).

**Výsledek: ne.** Písmenový stroj: 0 z 13 824 textů drží bloky rukopisu (`qok` na začátku, `dy` a `ody` na konci, `daiin` jako celé slovo) spolu s entropií uvnitř slova; bez rámu ztratí `qok`, `dy`, `ody` i `daiin` (Vigenère i obecně), s rámem z jádra drží bloky rámu jen opisem a H(jednotka | před) nikdy neklesne pod 2,81 (ruce 2,25 až 2,40); varianta `oneafter` slabé. Počítadlo drží bloky, H a I v 13 809 z 36 864 textů, ale typů jader má 9 až 25 na 1 000 jader proti 58,5 až 86,0 u rukou: ne pro abecedu jader šibenice × `e`. Rám ze švu nebo z místa bloky drží.

**Meze:** generátory, ne luštění; jedna latina a jeden klíč na stroj (verdikt bez rámu na nich nevisí, verdikt s jádrem a počítadlem ano); výstup jen do inventáře knihy (`v`, `x`, 169 až 172 se nečtou). Kontrola cesty zapisovač → EVA → čtenář: ruka 2 i se zamíchanými slovy projde celá.

**Soubory:** `scripts/wheel_letter_turn.py`, `data/results/2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_blocks/wheel_letter_turn_blocks_run.txt`, `data/results/2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_counter/wheel_letter_turn_counter_run.txt`, FAKTA I189.

### Rám nebo obsah: krok 4 stavebních kamenů (I190)

Otázka RemoteFoxe (25. 10., krok 4 jeho postupu ze 6. 10.): je začátek a konec slova rám, který nastaví mechanismus, nebo obsah? Sloty slova (začátek / jádro / konec) z řezu `cipher_units`, vzájemná informace mezi sloty nad nulou a podíl začátku a konce, který vysvětlí mechanismus na odložených řádcích (šev, první kus a celé slovo před, index slova, index řádku, začátek odstavce, délka); kontroly stroji kola (rám pravidlem z řidiče, rám z jádra, otočení po slově, hybridy) a pásmo 659 textů `data/period`.

**Výsledek: zčásti, čtyři omezení.** (1) Začátek nese šev u 25 až 50 % slov, nebo jako částečný přenos: šev vysvětlí 7 až 12 % začátku, víc než kterýkoli latinský text, ale uvnitř celého pásma; index slova 2 až 5 %, index řádku nic. (2) Začátek není nezávislý na zbytku slova. (3) Konec je zčásti z jádra. (4) Úplné přemapování po slovech je vyloučené: vnitřní vazba slotů je 60 až 80 % latinské. Žádná kontrola netrefí všechny tři osy naráz (šev, začátek–konec 0,02 až 0,07 proti 0,18 až 0,23, začátek–jádro), takže pravidlo proti přenosu zůstává nerozhodnuté (směs).

**Meze:** ostatní řidiče rámu ne; stránky po jedné pod rozlišením.

**Soubory:** `scripts/cipher_units_slots.py`, `data/results/2026-10-25_cipher_units_slots/cipher_units_slots_run.txt`, `data/results/2026-10-25_cipher_units_slots_band/cipher_units_slots_band_run.txt`, FAKTA I190.

### Rám je stav, jádro čte klíč otočený po třídě rámu (I191)

Varianta I149: jeden klíč písmeno → buňka, buňky seřazené po řadě, po prstenci 3 nebo v mřížce znak × počet `e`, klíč otočený o posun podle třídy předního rámu (17 posunů); verdikt směsovým skóre (slovo je písmeno jazyka, nebo kus knihy).

**Výsledek: ne do 60 % slov výplně, nad tím je test slepý.** Kontrola: shift po řadě čte zasazený text do 60 % slov výplně, se zamíchaným pořadím buněk přečte 1 ze 16 písmen (pořadí nese); prstenec 3 a mřížka na hraně. Rukopis je ve všech 29 bězích (ruce 1 až 3, ruce 2+3 v 9 jazycích, pět stránek, stránky zvlášť) v nule. Pevný klíč bez posunu (cap1 v téže kostře): nalezený klíč čte zasazený text do 50 % slov výplně (13 ze 16, 88 % písmen, +0,215 nad nulami s rozptylem 0,014), při 70 % ne.

**Meze:** nad 60 % výplně (režim I140) informační limit, rukopis je od nuly nerozlišitelný. Zasazený klíč je pod směsovým skóre od 40 % výplně pod nulami, protože mapuje i buňky zasypané výplní (`eee`, `k`, `t`, `kee`): podmínka „zasazený klíč musí projít“ u částečné šifry přefitování neměří (zamíchaná jádra pod týmž lamačem +0,002) a směsová brána ho nevidí ze strukturálního důvodu. Rukopis v rámu pevného klíče nepuštěn (cap1 do 50 % v 9 jazycích „ne“, I149).

**Soubory:** `scripts/archive/lamac_ramstav.py`, `data/results/2026-10-21_lamac_ramstav/2026-10-26_lamac_ramstav_shift/lamac_ramstav_shift_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-25_lamac_ramstav_shift_control/lamac_ramstav_shift_control_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-26_lamac_ramstav_fixed_control/lamac_ramstav_fixed_control_run.txt`, FAKTA I191.

### Inverze substitucí a tabulka švu na kole (I90, I192 až I195)

Dvě otevřené otázky RemoteFoxe o kole. Inverze (11. 10.): kde kolo píše něco, co kniha nepíše (`v`, `x`, 169 až 172, `vs`, `vo`, slova kola mimo knihu, `d`/`r` před vysokým znakem), co píše kniha na tom místě? Tabulka švu: kolik švů I145 stojí na prstencích 1 a 3 a jak drží I90 s nulou, která mu chyběla (N1 všechny položky rozdané, N2 značky a slova mezi svými místy, N3 jen slova rozdaná znovu; 20 a 1 000 losů; zasazené kolo jako kontrola).

**Výsledek.** I90 drží s nulou: 12 ze 14 skupin proti průměru 6,2 při N3, p 0,004 (I90 → ✔). Kolo jako celé ale tabulku švu nenese: 10 švů z 34 míst proti 9,6 u rozdaného kola, p 0,52 (I192). Dvojice značek po směru hodinových ručiček jsou dvojice švu, 5 z 9 při liftu ≥ 2, p 0,007 (I193). Inverze jako záměna písmen ne: stálost náhrady 18 z 34 proti 58 ze 103, p 0,84 (I194). Na místě znaků mimo písmo kniha píše častěji nic, slabé, p 0,11 (I195).

**Meze:** čtení „poslední značka = konec slova před“ bylo vybrané ze tří po pohledu (násobnost ×3 až 4, p ≈ 0,015); směr a třída „značka → značka“ vybrané z 8 tříd míst. Test nerozliší „značka nastavuje“ od „první znak slova psaný zvlášť“ (I38). Rozdíl stálosti 14 z 31 proti 85 ze 124 z první verze byl artefakt rozepsané rodiny `a`. Text ve čtení RemoteFoxe (`corpus.use_reading("remotefox")`).

**Soubory:** `scripts/wheel_inversion_seam.py`, `data/results/2026-10-26_wheel_inversion_seam/wheel_inversion_seam_run.txt`, FAKTA I90, I192, I193, I194, I195.

### Slovník jader bez švu (I196)

Otázka RemoteFoxe (6. 10.) a krok 4 teorie `stavebni_kameny`: kolik různých slov zbude, když se odečtou pravidla okrajů? Začátky ze sloupce tabulky švu I145 (`qo o q d y s`) se sloučí jen tam, kde volbu předpoví konec slova před (podmíněná MI proti slovům zamíchaným v řádku); úrovně M0 až M3; slovník jader proti mraku zasazené latiny pod pevnou záměnou se švem pravidlem (slova W, slabiky S) a proti ostatním jazykům `data/period`.

**Výsledek: slabé; slovník velikosti slov jazyka s méně tvary než latina; latina slovo za slovo ne, slabiky ne.** Po odečtení pravidel okrajů má rukopis na M1 1 646 až 2 217 typů na 10 000 slov, zasazená latina 3 549 až 4 253, slabiky 540 až 870. Pravidla okrajů dělají asi 17 % typů (M2), horní mez asi 30 % (M3); ruka 2: 2 026 → 1 681 → 1 412. `d-` je střídání `sh`/`ch` a `daiin`/`aiin` po švu, ne předpona.

**Meze:** M1 hlavní, M2 horní mez, M3 strop; přeslučuje už M1 (`ol` → `l`, `or` → `r`). Tři úpravy nástroje po pohledu na rukopis jsou vyjmenované v hlavičce výpisu, proto slabé; slabičný plant přísně neprojde.

**Soubory:** `scripts/core_vocabulary.py`, `data/results/2026-10-26_core_vocabulary/core_vocabulary_run.txt`, FAKTA I196.

### Atlas kola: slovo → odkud na kole

RemoteFox 26. 10.: „vezmeš slova třeba z 66 a koukáš na kolo, odkud musím vzít které věci“. Nástroj, ne měření: každé slovo f66r v jeho čtení a 200 nejčastějších slov knihy složené z kusů položek f57v (celá položka, začátek, konec, vnitřek, jeden znak; prstence 1 až 4, střed, `dairal`), od nejmenšího počtu kusů, čtení po výskytu podle kanonu; zvlášť bez jednotlivých písmen, pozpátku a s `r`/`s` prohozeným. U každého kusu geometrie (úhel, čtvrtina, znak řady, sousedé, paprsek, značky, zobáček) a vztahy mezi kusy. Bez nul a skóre: složitelnost sama nic neříká (I188), nesou jen vztahy mezi kusy (I197, I198).

**Soubory:** `scripts/wheel_atlas.py`, `data/results/2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_f66r/wheel_atlas_f66r.md`, `data/results/2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_top200/wheel_atlas_top200.md`, `data/wheel_atlas_paths.jsonl`, `data/results/2026-10-26_wheel_atlas/wheel_atlas_run.txt`.

### Sdílené pravidlo skládání nad atlasem kola (I197)

Jdou slova složit z kusů f57v tak, aby každé dva sousední kusy splňovaly totéž pravidlo (stejná položka, sousední položky, stejný paprsek, stejné místo řady v jiné čtvrtině, posun po řadě ±1 až ±8, jeden prstenec, jen celé položky, rám z dvojice značek; 23 pravidel), častěji než na kole se stejnými kusy rozdanými znovu? Předpověď zapsaná předem: nic.

**Výsledek: ne.** Nejlepší z 3,1 v jedné nule ze 184 testů, žádné pravidlo nad z 3 v obou nulách (položky rozdané v prstenci; a k tomu řada v náhodném pořadí; 20 losů); rám z dvojice značek 4 až 7 slov proti 2 až 3 náhodně; hladové pokrytí v rozpětí nul.

**Meze:** platí pro tahy celá položka, část, znak a střed; počet `e` jako parametr s místem, „pod čím po otočení“ (dva disky) a směr zobáčků atlas nemá. Jediný opakující se kandidát „posun řady −8“ (≡ +9 v cyklu 17) z 2,2 až 2,8, nestavět; podívat se znovu na f49v v jeho čtení. Pro skládání z kusů podle geometrie třetí „ne“ vedle I182 a I188.

**Soubory:** `scripts/wheel_atlas_rules.py`, `data/results/2026-10-26_wheel_atlas_rules/wheel_atlas_rules_run.txt`, FAKTA I197.

### Jeden posun řady na stránku nad atlasem (I198)

„Vnější kolo nastavené po stránkách“ (RemoteFox 6. 10.) ve tvaru jednoho posunu řady na stránku: sdílejí slova jedné stránky posun mezi kusy víc, než dá jejich slovník?

**Výsledek: ne.** Podíl tokenů stránky, které sdílejí jeden posun, je 0,81 s písmeny / 0,63 bez, proti 0,80 ± 0,03 / 0,58 ± 0,02, když se posuny permutují mezi slovy a slovník stránky zůstane (z 0,6 / 2,3). Nula, která rozdává tokeny po stránkách, dá z 9,6 / 8,7, ale měří slovník stránky, ne kolo; zasazený posun u poloviny slov projde obě nuly (z 3,8 / 12,7).

**Meze:** 200 nejčastějších slov; první běh s nulou přes celou knihu dal z 17, falešný nález, proto nula s permutací mezi slovy.

**Soubory:** `scripts/wheel_atlas_page_turn.py`, `data/results/2026-10-26_wheel_atlas_page_turn/wheel_atlas_page_turn_run.txt`, FAKTA I198.

### Síla hrubé síly na částečnou šifru (I199)

Audit 25. 10., bod 3: kontroly hrubé síly procházely, protože zasazené cizí kusy se losovaly mimo tabulku programu. Najde hrubá síla po programech zasazený program v režimu rukopisu (cizí kusy, jak padnou, F 0,5 / 0,7 / 0,85, lokální chyby písaře)? Jeden úsek rodiny s3c (indikátor + krok k2, 18 stran rukou 2+3), plant `replace`.

**Výsledek: ne, hrubá síla po programech na částečnou šifru nestačí.** Filtry rodiny zasazený program od F 0,4 nežíhají (pokrytí 44 % → 37 % mezi F 0,3 a 0,4; při F 0,5 / 0,7 / 0,85 31 / 24 / 20 %). Protlačený filtry: latina F 0,5 zisk +0,094, rank 1 ze 40, klíč 5 z 19 písmen; F 0,7 a 0,85 neměřitelné (přesná nula se od seskupení programu neodlepí); stará čeština F 0,85 rank 8 z 33, 0 z 19 písmen. Rukopis pod tímto programem má pokrytí 14 %. „Ne“ z I143, I148 a I184 proto nejsou informace o kole.

**Meze:** běhy narazily na časový limit 3 600 s (soupeři neúplní, pro plant optimistické); jeden text plantu na jazyk; text ZL.

**Soubory:** `scripts/archive/analysis/hruba_replace_strength.py`, `scripts/archive/lamac_hruba.py` (volby `--plant-foreign-draw any`, `--plant-error-kind local`, `--plant-unfiltered`), `data/results/2026-10-19_hruba_old/2026-10-26_hruba_replace_strength/hruba_replace_strength_run.txt`, FAKTA I199.

### Kudy mizí návaznost slov (I200)

Mapa tezí, krok 2: zasazené texty z latiny (25 textů) a italštiny (18) v abecedě kola, pevná záměna se švem pravidlem a lokálními chybami; základna, slova přeházená v řádku / odstavci / na stránce, přepis slova stavem, režim I140 (písmeno na slovo s 85 % výplně), slovník v náhodném pořadí, seznam jmen; vedle sebe vazba slovo → slovo, stavba slova, počty tvarů, entropie uvnitř slova, barva stránky.

**Výsledek: zčásti.** Vazbu smaže jakékoli přeházení slov od řádku výš (F1 0,000 proti základně 0,070 a rukám 0,002), takže rozsah přeházení test nerozliší. Přepis slova stavem vazbu nezabije a nafoukne slovník i šev. Žádný kandidát z jazyka nevysvětlí entropii uvnitř slova (jazyky 3,1 až 3,4, ruce 2,06 až 2,22) ani barvu stránky (jazyky nejvýš 0,05, ruce 0,13 až 0,19): ty musí nést mechanismus.

**Meze:** 3 úpravy nástroje po zkušebním běhu (vyjmenované v hlavičce); F1 useknutý na 0; šev plantu silnější než rukopis; barva je míra v jednotkách textu, příbuzná I112, ne I112 doslova.

**Soubory:** `scripts/word_order_operations.py`, `data/results/2026-10-26_word_order_operations/word_order_operations_run.txt`, FAKTA I200.

### Kde bydlí barva stránky: rám, nebo jádro (I201)

Krok A po I200 (RemoteFox 6. 10.: „vnější kolo nastavené po stránkách“): leží barva stránky jen v rámu slova, jak by ji dalo nastavení volící rám, nebo i v jádru? Dělení `lamac_ramstav` (přední rám / vysoký znak s běhy `e` / zadní rám), vedlejší dělení `units2`; nula stránky 20 losů; test ozvěny: jádra přeházená mezi slovy se stejným předním rámem.

**Výsledek: platí, stránka mění jádro mimo cestu přes rám.** Barva leží v rámu i v jádru ve všech rukou; po přeházení jader mezi slovy se stejným předním rámem zůstane z barvy jádra jen 0,20 až 0,26, přesně tolik, kolik přenese kanál přední rám ↔ jádro (0,18 bitu). Stránka volí hlavně, jestli je šibenice holá, nebo s `e`, a kolik `e`. Ruce se liší: ruka 1 přední rám a jádro, ruka 2 jádro, ruka 3 zadní rám.

**Meze:** zda jako nastavení, nebo jako slovník stránky, test nerozliší (opakování slov na stránce 0,37 až 0,44 proti 0,28 u latiny). Kontrola s jádrem závislým na rámu slabá.

**Soubory:** `scripts/page_colour_slots.py`, `scripts/page_colour_core_echo.py`, `data/results/2026-10-26_page_colour_slots/page_colour_slots_run.txt`, `data/results/2026-10-26_page_colour_core_echo/page_colour_core_echo_run.txt`, FAKTA I201.

### Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)

Otázka RemoteFoxe: nastavuje se kolo na první písmeno řádku a je počet `e` nastavení? Čtyři kroky: stálost počtu `e` v jádře podél řádku a stránky (T5), podmíněná vazba na stránku u téhož slova bez `e` (T5b), skok na obrátce listu recto → verso (T5c), autokorelace po vzdálenosti stránek 1 / 2 / 4 / 8 / 16 (T5d); kontroly latinou s počtem `e` nastaveným na řádek, stránku, odstavec a slovo.

**Výsledek: počet `e` je vlastnost stránky, ne řádku; nastavení, nebo slovník, nerozlišeno.** Platí i pro totéž slovo bez `e`, posouvá různá slova stránky spolu a má paměť jen na sousední stránku; volba `k`/`t` jde s ním, stránka tedy nastavuje jádro jako celek. Obrátka listu není skok ani spojitost nad rozlišením.

**Meze:** posun přes řádky, korelace dvojic slov a autokorelace jsou míry dodatečné (bez pravidla předem); bloky po 3 řádcích kontroly neprošly; ruce 2 a 3 mají na obrátku málo folií. Pod pracovní hypotézou (text je výstup šifry, písaři patří jen lokální chyby opisu) je to otisk nastavení šifry na stránku s malým krokem mezi stránkami (RemoteFox 6. 10.: „otáčeli stránkovým kolem o moc malý počet, jakože sudá, lichá, o jednu, o dvě doprava“; 26. 10.: „něco nám to říká o šifře, minimálně to, že pro tu konkrétní stránku produkuje nějaké artefakty“).

**Soubory:** `scripts/gallows_e_setting.py`, `scripts/page_e_given_skeleton.py`, `scripts/page_turn_jump.py`, `scripts/page_autocorrelation.py`, `data/results/2026-10-26_gallows_e_setting/gallows_e_setting_run.txt`, `data/page_e_given_skeleton_run.txt`, `data/results/2026-10-26_page_turn_jump/page_turn_jump_run.txt`, `data/results/2026-10-26_page_autocorrelation/page_autocorrelation_run.txt`, FAKTA I202.

### Záměna po písmenech proti entropii uvnitř slova (I203, I204)

Krok B po I200: umí záměna písmen latiny s pevným vzorem snížit entropii uvnitř slova o ~1,1 bitu a udržet délku slova a slovník? Pět tvarů (písmeno → jednotka + `e`, lepidlo `e` před souhláskou, samohláska → běh `e`, slabika → jednotka, koncovka → koncový znak + samohlásky, koncovka + kostra souhlásek), záporná kontrola písmeno → jednotka; latina 25 textů, italština 18; ruce 1 až 3 týmž kódem. Druhý běh přidal entropii typu slova (Witten–Bell jako I119) a poměr hláskovací cena / H typu s kontrolou slovy z bigramu jednotek rukou.

**Výsledek.** Žádný tvar netrefí zároveň H uvnitř, délku a typy (I203). Slova rukopisu nesou jako typy 9,1 až 10,0 bitu jako slova jazyka, ale hláskují se skoro beze zbytku: poměr 1,22 až 1,25 leží přesně na stropu slov z bigramu jednotek (1,216); záměny po písmenech 1,8 až 2,5 (I204).

**Meze:** šev plantu silnější než u rukou (osa plantu); koncovkové tvary mají 16 jednotek na 18 až 20 souhlásek (sdílení je další ztráta). Bity nad H typu na přechod nejsou sloupec výpisu, jsou dopočtené z jeho mediánů.

**Soubory:** `scripts/low_entropy_substitution.py`, `data/results/2026-10-26_low_entropy_substitution/low_entropy_substitution_run.txt`, FAKTA I203, I204.

### Síto měření 4: osa F do režimu rukopisu (I205)

Audit 25. 10.: síto bralo podíl cizích kusů F jen do 0,5, rukopis jich má podle I140 82 až 89 %. Měření 4 = měření 3 na mřížce F 0,14 / 0,32 / 0,5 / 0,7 / 0,82 / 0,89, pásma ze čtení RemoteFoxe, planty ve tvaru rukopisu, kept set odvozený znovu, nově negativní kontrola (rozházený, slepý a substituční stroj, šum) v rámci rukopisu i v rámci plantů.

**Výsledek: kontrola neprošla.** V rámci rukopisu ano (plant projde, negativní stroje padají u všech tří rukou, rukopis leží v pásmech); v rámci plantů ne: rozházený stroj projde 9 z 23, substituce 8 z 23, slepý 3 z 23, cizí planty se stejným písařem 43,5 % dvojic, s vylosovanými písaři projde plant jen 10 z 23. Kept set (13 podmínek) je vybraný jen podle úspěšnosti plantů téhož modelu písaře, takže vypadly právě rozlišující podmínky: síto písaře, ne mechanismu.

**Meze:** lék je kept set vybraný i podle specifity (nová práce). M22 (délka slova) jako pevná brána zahozena; buňky `inside` × F 0,82 / 0,89 vynechané (délka slova analyticky mimo pásmo). Rodiny `lamac_sito` čtou mimo kanon (`t` → `k`, `f` → `p`, `sh` jako glyf, ZL).

**Soubory:** `scripts/archive/sieve_pool.py`, `scripts/archive/analysis/sieve_grammar.py`, `scripts/archive/sieve_axes.py`, `scripts/archive/native_sieve.py`, `scripts/archive/analysis/sieve_targets.py`, `scripts/archive/sieve_pool_check_m4.json`, `data/results/2026-10-23_sieve_pool/2026-10-26_sieve_pool_check_m4/sieve_pool_check_m4_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-26_sieve_pool_negative_m4/sieve_pool_negative_m4_run.txt`, `data/results/2026-10-26_sieve_word_length_gate/sieve_word_length_gate_run.txt`, FAKTA I205.

### Kódová slova z poziční gramatiky: kódový plant (I206)

Po I204: umí kód latiny, jehož kódová slova staví poziční gramatika, která z rukopisu nevychází, napsat text se stavbou rukopisu? (i) Latinský typ → kódové slovo z gramatiky rámů kola (vpředu `o l d r`, jádro `k t p f` + běh `e`, vzadu `d l r m y dy aiin`; RemoteFox `remotefox/remotefox_analyza_kola.md` ř. 305–345) proti náhodné gramatice stejné velikosti, × slovník (všechny typy, top 2000, top 800 + zbytek nejbližším) × začátek švu (tabulka švu rukopisu, vlastní přední volby gramatiky) = 12 bodů; (ii) slabika → strukturovaná jednotka (znak nástupu + běh `e` + znak kody) × šev = 2 body. Pevně PHI 0,25, 4 % chyb, přeházení v řádku, přiřazení Zipfem podle délky. Celý profil 11 sloupců proti rukám 1 až 3 týmž kódem, pravidlo úspěchu a mřížka zapsané předem: bod sedí, jen když se pásmo 25 latinských textů překryje s pásmem rukou v každém sloupci.

**Výsledek: ne.** Žádný bod mřížky nesedí ve všech 11 sloupcích (barva stránky padá z konstrukce, zapsáno předem). Gramatičnost 0,33 až 0,47 bitu nad H typu na přechod jako ruce (0,40 až 0,42; záměny po písmenech 0,86 až 1,75) dá každá poziční gramatika: rámy kola a náhodná gramatika se shodují v 7 až 10 sloupcích z 11, takže geometrie kola nic nenese. Při přiřazení Zipfem podle délky vyjdou kódová slova krátká (2,8 až 3,4 jednotky proti 4,3 až 4,5), s H uvnitř 2,8 (ruce 2,06 až 2,22) a nezávislým rámem (s-e 0,09 až 0,11 proti 0,18 až 0,23); slabika bezztrátově 3 724 typů, H typu 10,9, 9 jednotek. Rozhoduje přiřazení (délka ↔ četnost) a rám jako pár, ne skladba z kola.

**Oponentura (voynich-24):** ✖ drží. (1) Geometrie kola do stavby kódových slov nepřidává nic nad „nějaká poziční gramatika“: čtvrté „ne“ pro kolo jako materiál (I182, I188, šablony nad atlasem I197, kódová slova). (2) Planty padají tam, kde jsou častá slova rukopisu dlouhá s celým rámem; s-e 0,09 až 0,11 proti 0,18 až 0,23 znamená, že rukopis volí přední a zadní rám spolu (krok 4, omezení 2 z I190; RemoteFoxovo čtení rámu jako dvojice, `o d` → `o…od`): kódová slova by musela mít rám volený jako pár (poznámka, ne nový plant). (3) Další krok: zákon zkratky na rukopisu bez plantu (I207). Předpověď voynich-24 pro slabiku (typy a H typu nad latinou) sedí.

**Meze:** jen přiřazení Zipfem podle délky; přiřazení jinak (častý typ → plný rám, rám podle jádra) je nová osa, předem. Lemmata vynechána (chybí lematizátor). Barva stránky nemůže vyjít z konstrukce. Italianmed vedle, ne ve verdiktu.

**Soubory:** `scripts/codeword_grammar.py`, `data/results/2026-10-26_codeword_grammar/codeword_grammar_run.txt`, FAKTA I206.

### Zákon zkratky na rukopisu (I207)

Po I206, bez plantu: kupuje si četnost slova v rukopisu krátkost? Kód s kódovými slovy pevného tvaru častým slovům kratší zápis nedá; jazyk a každá záměna po písmenech nebo slabikách ano. Spearman mezi log četnosti typu a jeho délkou (ruce 1 až 3 v jednotkách MDL čtení, latina 25 textů a italianmed 18 v písmenech a ve slabikách, prvních 10 000 slov), nula = délky permutované mezi typy; vedle sd / průměr délky a podíl předního, zadního a plného rámu (řez `lamac_ramstav`) po decilech tokenů podle četnosti typu.

Předpověď voynich-24 (zapsaná před během): latina zřetelně záporná (ρ −0,3 až −0,5); ruce blízko 0 nebo slabě záporné; rozptyl délky užší; plný rám stejný ve všech decilech → „četnost si v rukopisu nekupuje krátkost“ (podpis kódu s pevným tvarem slova); opak mluví proti kódovému modelu.

**Výsledek: platí, předpověď voynich-24 nesplněna; pro jazyk to nesvědčí.** Rukopis má zákon zkratky jako latina: ρ ruce −0,308 / −0,244 / −0,273 (z −16,1 / −10,7 / −13,6), latina v písmenech −0,277 [−0,366 −0,175], ve slabikách −0,256 [−0,337 −0,140], italianmed −0,257 / −0,244. Častá slova jsou krátká a bez zadního rámu (`daiin` a `ol` po 2 jednotkách, `aiin` 1), vzácná dlouhá s plným rámem (decil 1: 0,000 / 0,167 / 0,310; decil 10: 0,49 až 0,56). Bez hapaxů je zkratka slabší (ruce −0,18 až −0,20 proti latině −0,23 až −0,42); sd / průměr délky 0,44 až 0,45 proti latině 0,49 [0,38 0,55]. S rodinou `a` po glyfech (`--a-glyphs`, `aiin` = 4, `daiin` 5) ρ zesílí na −0,335 / −0,294 / −0,334, bez hapaxů −0,230 / −0,231 / −0,217 (na hraně latiny): zákon zkratky je vlastnost textu, ne kanonu.

**Post hoc vedle pravidla** (`box.control`, ukázka `examples/abbreviation_law`, 1295bdf9; plant W a dva texty bez obsahu v rámu plantu nad každým pátým latinským textem, 4 texty; ne součást verdiktu): zákon zkratky mají i generátory bez obsahu. ρ záměna latiny (garbled) −0,292 [−0,314 −0,273], bigram jednotek −0,420 [−0,422 −0,415], jednotky plantu rozdané po textu −0,348 [−0,370 −0,242], plant sám (base) −0,283. Dává ho každý produktový generátor: krátké řetězce jsou pravděpodobnější, proto vyjdou častá slova krátká. Co rukopis sdílí s jazykem a s opicí ne, je tvar rozdělení délek: sd / průměr délky tokenů ruce 0,44 / 0,44 / 0,45, latina 0,49 [0,38 0,55], garbled 0,496 [0,405 0,555], bigram jednotek 0,815 [0,809 0,832]; rozdané jednotky délky dědí (0,477 = base). Průměrná délka base 5,69, bigram 4,45, garbled 9,05 (sd 2,69 / 3,63 / 4,29).

**Oponentura (voynich-24, po `box.control`):** platí, zúžené. Zákon zkratky vylučuje jen kód, kde délka kódového slova s četností nesouvisí (pevný tvar); pro jazyk nesvědčí. Tvar rozdělení délek sám vylučuje jen opici. Dohromady: délky zděděné z jazyka (záměna, nebo převod slovo → slovo, který délku sleduje), nebo generátor s produktovou stavbou a úzkým rozdělením délek, který zkoušen nebyl. Hypotéza autorky: krátká funkční slova a slova s rámem stavěná zvlášť.

**Meze:** latina 20 z 25 textů (≥ 10 000 slov), italianmed 6 z 18; decily po tokenech, ne po typech; nese to hrstka krátkých častých slov. Post hoc řádky jen nad 4 latinskými texty a mimo pravidlo. *Co by to shodilo:* generátor bez obsahu s délkou slova z rozdělení latiny a vnitřkem z bigramu jednotek by zřejmě trefil ρ i sd / průměr; pak by nediagnostický byl i tvar rozdělení délek (jeden negativ v `box.control`, nespuštěno).

**Soubory:** `scripts/abbreviation_law.py`, `scripts/box/control/examples/abbreviation_law.py`, `data/abbreviation_law_run.txt`, `data/results/2026-10-26_abbreviation_law_a_glyphs/abbreviation_law_a_glyphs_run.txt`, `data/results/2026-10-26_box_control_abbreviation_law/box_control_abbreviation_law_run.txt` (post hoc řádky), FAKTA I207.

## 4. Mezera a oddělovače


### Vazba slov proti mezi šifry s pevným stavem (I208)

Ranní mez (voynich-24): čitelná šifra s pevným stavem nechá mezi slovy aspoň vazbu písmen latiny (0,44 bitu na 17 místech), rukopis má F1 0,005, takže stav se musí měnit aspoň po slově. Test: táž měřidla (`lm` F1, `wl in` = vazba celých slov bez prvního a posledního slova řádku) na 10 000 tokenech rukopisu (každá ruka) a na latině zašifrované s pevným stavem, homofony ze slovníku ruky, výstup z řady nebo z 68 míst; pravda = plug-in MI míst na dlouhém vzorku.

**Výsledek: mez s rukopisem srovnávala odhad s pravdou; „kdy se kolo točí“ z vazby slov nevyplývá nic.** Rukopis `wl in` 0,071 / 0,130 / 0,067, pevný stav s homofony a výstupem z řady 0,069 (pravda 0,439), s výstupem z 68 míst 0,176, s 5 homofony 0,301. F1 vrátí z pravdy ~0,5 %, `wl in` ~16 %. Pevný stav na řádek, blok nebo stránku vazbou slov vyloučit nejde, žije ale jen s desítkami výstupů na písmeno. Běžící klíč z délek prstence 1 vazbu při výstupu z 68 míst nesmaže (1,106). Okrajová slova řádku dělají exces celých slov záporný (−0,16 / −0,12 / −0,22), i ve starém `word_link_check`.

**Meze:** verdikt pravidla „vazba je vidět“ (holds) registrovaný až po pohledu na rukopis (čtyři přeregistrace, v hlavičce); kalibrační čísla na tom nestojí. Oponentura voynich-24: souhlas, „musí se točit po slově“ staženo.

**Soubory:** `scripts/word_link_bound.py`, `data/word_link_bound_run.txt`.

### Paměť stránky po dvojlistech (I209)

I202 měřila paměť na sousední stránku v dnešní foliaci; listy byly volné dvojlisty a dnešní pořadí není původní. Test: jsou si nesousedící strany téhož dvojlistu (složení podle ZL `$Q $B $F`, 51 dvojlistů, bez rozkládací složky N) v počtu `e` u vysokého znaku podobnější než páry jiných dvojlistů ve stejné vzdálenosti v dnešním pořadí? Nula: průměry stránek přeházené v ruce, 500 losů.

**Výsledek: ne pro ruce 1 a 2, ruka 3 nerozhodnuto.** z +0,5 / +1,3 / +0,1, síla 1,00 (kontrola: plant po dvojlistu 19 a 18 z 20, stránka a drift 0 z 20); ruka 3 kontrolou neprošla (12 z 20, 16 párů). Jednotka nastavení je stránka nebo pořadí psaní, ne list; podpora driftu v pořadí psaní (RemoteFox 6. 10.: „otáčeli stránkovým kolem o malý počet“). Předpověď voynich-24 (strany dvojlistu podobné jako sousední stránky) nesplněna.

**Meze:** složení dvojlistů z ZL, ze skenů neověřené.

**Soubory:** `scripts/bifolio_page_memory.py`, `data/results/2026-10-26_bifolio_page_memory/bifolio_page_memory_run.txt`.

### Znak před řádkem jako nastavení a popisky od čáry začátku (I210)

Předtesty 1 a 2 vlny 1 z [RemoteFoxovy teorie](remotefox/remotefox_teorie.md#how-it-is-to-be-tried). (1) Nese znak navíc před řádkem (A23, 508 řádků ve 174 odstavcích, glyfy oddělené pravidlem `corpus`) informaci o slovech řádku od druhého dál, když první slovo známe? I(znak; rys slova k) pro první jednotku, přední rám, zadní rám a jádro, S přes slova 2..n, S3 přes 3..n; nuly znaky permutované mezi řádky téže stránky, téže ruky a téže ruky × třídy prvního slova (první a poslední jednotka), 1 000 permutací; kontrola zasazené nastavení „znak táhne přední rám / jádro slov 2..n“ síly 0,05 až 0,20. (2) Pokračují popisky za `o` místy řady 1 až 3, 6 a 10 (`l d r k t`) víc než text? Nula: slova v `o` stejné délky z téže stránky. Text přes `box.sources` (čtení RemoteFoxe na f49v a f66r, jinde ZL).

**Výsledek: znak před řádkem nerozlišitelný za švem, s náznakem u první jednotky 2. slova (+3,2 sd); popisky od čáry začátku nepodporuje, slabé.** Rámy 2. slova a od 3. slova dál nic. Pod nulou (4) stránka × poslední jednotka prvního slova (drží šev i stránku): S +0,055 bitu, +3,5 sd, p 0,002; S3 +1,4 sd, p 0,089; nadbytek nese jen první jednotka 2. slova (+0,042 bitu, +3,2 sd), přední rám 2. slova klesl z +3,5 sd (nula stránky) na +1,2, zbytek profilu ≤ +1,6. Kontrola proti nule (4) prošla (síla 0,10 přední rám S +4,5, S3 +3,0; jádro S +3,4, S3 +3,5; síla 0,05 S3 +2,8 / +1,9). Pod slabšími nulami: S +5,1 sd (stránka), +3,9 sd (ruka × třída prvního slova). Otevřené: náznak nejlevněji vysvětlí cesta znak → začátek 1. slova (A23, 0,45 bitu) → začátek 2. slova (žvatlání, 17 až 21 % blízkých sousedních dvojic), kterou nula stránka × poslední jednotka nedrží; nula stránka × první × poslední jednotka by ji zavřela, ale s 508 řádky by skoro nic nepohnula; plochý zbytek (+1 až +1,6) nečíst. Stroj vlny 1 s nastavením ze znaku nesmí dát víc: když obarví celý řádek, znak není jeho nastavení, nebo krok řídí text. f66r (32 řádků, plant 0,20 nenalezen) a f49v (26 řádků) samy pod rozlišením. Popisky: nepodporuje, slabé; podíl `l d r k t` za `o` popisky 0,765, slova v `o` uprostřed řádku 0,767, nula 0,838 ± 0,014 (leží nad obojím).

**Meze:** znaky A23 jsou glyfy oddělené pravidlem `corpus`, ne vizuální sloupec; podmíněná míra I(znak; X | C) nahrazená permutačními nulami (plug-in nad 43 × 5 řídkými buňkami vyšel 9 sd pod nulou a ztratil i plant 0,20); nula (4) pohne jen 257 z 508 řádků (307 buněk); plant není kalibrovaný na mechanismus. Popisky bez plantu; srovnání se začátky řádků (0,327) je jiná veličina; ruka 2 má po `o` víc `k` (41 % proti 21 %), jen popisně. Oponentura Fable: popisky „nepodporuje, slabé“; rozhodující nula stránka × poslední jednotka doplněná (5e5d90c9).

**Soubory:** `scripts/column_char_line_info.py`, `tests/test_column_char_line_info.py`, `data/results/2026-10-26_column_char_line_info/column_char_line_info_run.txt`, FAKTA I210.

### Výstupní prstenec jako skrytý stav a graf postav (I211, I212)

RemoteFox 26. 10.: písař vybírá prstenec, ze kterého opisuje, někdy algoritmem (graf čtyř postav středu). HMM nad slovy řádku: stav = výstupní prstenec, čtvrtina, obojí, nebo vstupní → výstupní prstenec; emise = kusy položek té části kola; přechody volné nebo po grafu rukou či pohledů. Nuly: položky rozdané znovu mezi prstence, slova zamíchaná v řádku.

**Výsledek:** emise **platí** (z +4,1 / +5,3 / +6,9, f66r +7,9; nejlíp vstupní → výstupní prstenec, výstup hlavně prstence 1 a 3, řada nikde); graf postav **ne** pro ruce (z +0,3 / +0,6 / −3,1, síla 1,00), f66r slabé (−2,3, síla 0,12).

**Meze:** emisi projde i plant se stavem losovaným po slově (z 3,6 / 9,3), měří skladbu z jednoho prstence, ne sled stavů; bez otáčení disku. Zápis pro RemoteFoxe: [pokusy v2](../remotefox/remotefox_analyza_kola_pokusy_v2.md).

**Soubory:** `scripts/wheel_ring_state.py`, `data/results/2026-10-26_wheel_ring_state/wheel_ring_state_run.txt`, FAKTA I211, I212.

### Žvatlání jako krok na kole (I213)

RemoteFox 26. 10.: „`qokeey qokey qokeed okedy` … hodně umělá slova“. Jsou malé změny mezi skoro stejnými sousedními slovy řádku sousední nebo protější položky kola víc, než dá kolo s položkami přeházenými? Vedle: slova přeházená ve stránce, Timmovy libovolné změny.

**Výsledek:** **slabé**, kontrola neprošla (plant 2 z 5). Žvatlání je místní (blízké sousední dvojice 0,18 až 0,21, f66r 0,17, nad slovy přeházenými ve stránce z +3,4 až +11,1); geometrie kola v nich ne (z −0,7 až −1,5); záměna šibenic proti libovolným změnám z +19 až +30. „Naproti“ stojí jen na dvojici `okeey`/`okey`.

**Meze:** kontroly obou pojmenovaných hypotéz neprošly (34 a 35 ze 40). Zápis pro RemoteFoxe: [pokusy v2](../remotefox/remotefox_analyza_kola_pokusy_v2.md).

**Soubory:** `scripts/neighbour_wheel_steps.py`, `data/results/2026-10-26_neighbour_wheel_steps/neighbour_wheel_steps_run.txt`, FAKTA I213.
### Šev bez stavu (I214)

RemoteFox 26. 10.: „mi přijde že ten šev dostaneš i když neotočíš ne? a jen postupuješ podle stejných pravidel dál“. Je šev rukopisu (vazba poslední jednotka slova → první jednotka dalšího, měřidlo `edge` z I208, řádky bez okrajových slov, minus nula s přeházenými slovy v řádku, 10 000 tokenů) silnější, než projde z latiny šifrou bez stavu po písmenech? Strop registrovaný předem: každá šifra bez stavu pod 0,15 bitu ve všech 20 latinských textech (≥ 10 000 slov).

**Výsledek: platí pro ruce 2 a 3, ruka 1 nerozhodnuto.** Šev rukou 0,106 / 0,221 / 0,240 bitu. Latina 17 písmen 0,031 [0,008 0,110], záměna na místo řady 0,024, s nastavením po stránce 0,008, homofony z kola 0,024, celé položky 0,002; nejvyšší latina syrová 0,145. Ruce 2 a 3 jsou nad vším včetně veršů a glosáře (1,5× až 1,7× nejvyšší latina, 7× až 10× medián): žádná šifra bez stavu po písmenech šev nevyrobí. Ruka 1 je pod veršovaným Macerem floridem (0,111), těsně nad glosářem Alphita (0,099, z ~2), nad ostatní prózou. Kontrola prošla: stroj s polohou přenesenou přes slovo 0,282 [0,224 0,392], tentýž s resetem na slově 0,011; jeho axiom „šev = stav kola z konce předchozího slova“ v číslech. Celé položky bez stavu šev smažou (0,002): „celá slova“ žijí jen se stavem přeneseným přes hranici slova.

**Meze:** šifra bez stavu se slabičnou nebo kódovou jednotkou šev unese (konce 3 písmen latiny 0,231), model slabika / kód → znak bez stavu zůstává otevřený. Strop jen z latiny. Strop z prózy bez glosářů je spočítaný po pohledu (RemoteFox: veršovaný herbář „typicky fakt ne, speciálně ne u popisků“), proto jen vedlejší řádek, ne pravidlo. Proč je ruka 1 nižší (jiné zařízení, nebo menší vzorek), je otázka na vlnu 2. Síto pro vlnu 1: stroj s okrajovou vazbou vlastního výstupu pod 0,15 nepíše ruce 2 a 3.

**Soubory:** `scripts/seam_without_state.py`, `data/results/2026-10-26_seam_without_state/seam_without_state_run.txt`.

### Lavice a její sousedé (I215)

RemoteFox 26. 10.: „co na kole by tě donutilo napsat znak do lavice?“; jeho čtení: „první písmeno, co opisuju najednou z kruhu 2/4, dám do lavice, abych to zdůraznil … protože to není opsané slovo, je to opsané písmeno“. Testy T3 a T4 (Fable): co stojí za vysokým znakem v lavici proti holému (jen znaky řady, nebo kus), jestli první znak za ním leží na krajích řady u čáry nuly (`y e o`, místa 15, 16, 1), jestli za lavicí jde krok o 4 místa řady (jeho mřížka `d k t y` 3/7/11/15), a jestli lavice s chocholem (`sh`, `s`/`r`/`d`) je táž lavice. Registrace přes `box.control` před během; nula = lavice rozdané znovu mezi výskyty téhož znaku v ruce (20 losů; přeházení slov stránky by hodnoty nechalo, žijí uvnitř slova); plant = lavice přidané podle pokračování v síle 0,2 a 0,4, negativ náhodně.

**Výsledek: platí ve všech třech rukách, kontrola prošla (čtení podle kanonu, `ch` = `ee`).** Za lavicí chybí rodina `a`, `q`, `n`, `i` o 0,099 / 0,345 / 0,375 častěji než za holým vysokým znakem (z 5,8 / 15,1 / 10,8; popisně 87 % proti 63 %); první znak za lavicí z krajů řady o 0,38 / 0,37 / 0,43 častěji (z 20,7 / 16,0 / 15,7). `sh` proti holým `s r d` 0,59 / 0,38 / 0,38. Krok +4 jen slabě (0,057 / 0,016 / 0,039). První běh v EVA čtení (`ch` jako kus) dal 0,41 / 0,48 / 0,53; je v `changes` registrace, ruka 1 je podle kanonu o dost slabší.

**Co to znamená (Fable, popis bez nuly):** „za lavicí jen znaky řady“ je vlastnost `e` za vysokým znakem, ne lavice. Podle kanonu: `ckh` 91 % ≈ `k` + `e`/`ee`/`ch` 92 %, holé `k` bez `e` 32 %; `cth` 86 % ≈ `t` + `e` 89 %, `t` bez 40 % (první popis v EVA čtení dával 90 / 83 / 92 / 22 %). Lavice je tedy tvar běhu `e` u vysokého znaku (ten je po stránkách, I202), ne značka přechodu; RemoteFoxovo „první písmeno opsané zvlášť dám do lavice“ tím ztrácí podpis v datech. Otevřené: proč se tytéž `e` jednou kreslí jako lavice (`ckhy`) a jindy rozepíšou (`keey`, `kedy`), po stránkách, nebo podle pokračování (test `bench_written_out`).

**Meze:** T1b (přechod proti poloze) nerozlišitelný (I216). U chocholu číst hodnotu proti negativu (≤ 0,025), ne z (nulové sd malé). Mřížka žije jen slabě.

**Soubory:** `scripts/bench_neighbours.py`, `data/results/2026-10-26_bench_neighbours/bench_neighbours_run.txt` (Fable).

**T1b, přechod proti poloze (I216):** I(lavice ano/ne; stránka | jádro, počet `e`, třída pokračování) z 1,0 / 1,5 / 2,6, s prvním znakem za 1,3 / 1,3 / 2,9; kontrola neprošla ani na síle 0,4 (třída hned za znakem z velké části opakuje tvar: `kchy` → kus, `ckhy` → znaky řady; ponechaných slov 318 až 703), takže nerozlišitelné. Tvar vysokého znaku nad počet `e` po stránkách z 5,8 / 8,7 / 6,3 (kontrola 0,4 prošla, 0,2 ne), nese ho spojené `ch` proti rozepsanému `ee`. `scripts/bench_shape_page.py`, `data/results/2026-10-26_bench_shape_page/bench_shape_page_run.txt`.

### Lavice jako událost na kole (I217)

RemoteFox 26. 10.: lavice znamená „v tuhle chvíli jsem otočil kolo“, nebo „přešel jsem do dalšího kvadrantu, nebo skočil jsem na druhou půlku přes střed“. Test T2: trojice (slovo před, slovo s lavicí, slovo za) proti trojicím kolem slova se stejným jádrem bez lavice na téže stránce, ruce 1–3 spojené (376 lavicových a 484 holých trojic ve 220 vrstvách stránka × jádro), kusy z atlasu kola a jejich úhly (`box.sources.wheel`); lavice přes `bench_neighbours.occurrences()`. Registrace přes `box.control` před během; planty: text, ve kterém lavice opravdu otočí kolo o 5° / 90° / 180° / kamkoli.

**Výsledek: slabé, žádná událost.** Skok o 90° (okno 75–105°) by se ukázal (plant z 6,2), rukopis +0,24; o 180° (plant 7,3) rukopis −0,21; otočení vůbec (plant −5,5) rukopis +1,56. Síla 0,38 až 0,54, proto „slabé“, ne „ne“: plný skok po každé lavici kniha nemá, skok jen u části lavic test nevidí. Otočení o 5°, změna prstence a podobnost sousedů jsou pod rozlišením (plant nenalezen). Mimo pravidlo: sousedé kolem lavice jsou si podobnější (skoro stejné dvojice 0,242 proti 0,184, z +2,66, hlavně ruka 2), opak předpovědi výkladů 3 a 4; měřidlo kontrolou neprošlo, není to nález.

**Meze:** párování „stejné jádro na téže stránce“ nechá jen ~380 lavicových trojic; kus kola je široký až ~15°, otočení o 5° tím nerozliší; okna laděná na plantech před měřením rukopisu (`changes` v registraci).

**Soubory:** `scripts/bench_event.py`, `data/results/2026-10-26_bench_event/bench_event_run.txt`.

### Lavice, nebo rozepsané `e` u téhož slova (I218)

Po I215 (lavice = tvar běhu `e` za vysokým znakem): proč se tytéž `e` jednou kreslí jako lavice (`ckhy`) a jindy rozepíšou (`keey`)? Po stránkách (konfigurace kola), nebo podle pokračování (`y` / `dy`)? Slovo = (předpona, vysoký znak, počet `e`, pokračování), výskyty přes `bench_neighbours.occurrences()`; slov s oběma podobami na ≥ 2 stránkách 51 / 31 / 37 (616 / 629 / 708 výskytů). Registrace přes `box.control` před během, stroj T1(b) (I202, I216).

**Výsledek: po stránkách slabě platí, pokračování podobu nevolí.** Mezislovní korelace stránky (podoba téhož slova se na stránce posouvá spolu s jinými slovy): z +4,86 / +2,46 / +3,86, kontrola prošla (plant 0,2 z 4,2; 0,4 z 15,2), síla na polovině plantu 0,2 jen 0,19. Vzájemná informace podoby se stránkou při daném slově z +2,5 / +2,3 / +2,7, kontrola neprošla. Pokračování (bez stránky v klíči): z −0,01 / +2,37 / +1,61, kontrola prošla, ne / slabé / ne.

**Předpona (druhý registrovaný běh, planty 0,6 a 0,8):** podobu nejsilněji volí předpona, z +3,5 / +20,4 / +24,5 při drženém znaku, počtu `e`, pokračování a stránce (kontrola prošla). Nese ji místo lavicového tahu (`ee`, `sh`) v předponě, odstupňovaně: podíl lavic po tahu na konci předpony 0,88 / 0,96 / 0,95, po tahu dřív (`cho`, `sho`) 0,81 / 0,50 / 0,49, bez tahu 0,32 / 0,08 / 0,05, na začátku slova 0,91 / 0,50 / 0,28. Pravidlo „pero proti šifře“ bylo registrované binárně (šifra = rozdíly uvnitř skupin) a formálně vrátilo „šifru“; rozdíly ale nese táž osa (kde stojí tah), a ve skupině bez tahu (`qo`, `o`, `y`, `l`), kde by stav šifry byl nejvidět, předpona v rukách 1 a 2 nevolí nic (síla 0,99 / 1,00). Čteno zčásti: vazba na předponu platí, „předpona = stav šifry“ se nepotvrdilo. Lavici na začátku slova spojení tahu nevysvětlí.

**Meze:** pravidlo pro stránku mělo dva pokusy (MI nebo korelace), stránku nese jen korelace; grafickou podobu od konfigurace kola test nerozliší.

**Soubory:** `scripts/bench_written_out.py`, `data/results/2026-10-26_bench_written_out/bench_written_out_run.txt`.

### `e` jako značka stavu (I219) a počet `i` (I220)

RemoteFox 26. 10.: „ch je divné. je tam relativně často, ale na kole skoro není … chtělo by to vysvětlit, kde se v ciphertextu bere ch, když na kole je ho málo.“ Hypotéza, jak byla zadaná (jeho I202 + Fable): `e`-materiál (`e`, `ee` = `ch`, lavice) není materiál kola, ale značka stavu; tvar „psaná rukou“ potom vyřadil jeho axiom („písař rozhodně random nepřidává nic. ani i, ani e“), zbývá `e` z kola přes algoritmus při kole nastaveném pro stránku. Předpověď: počet `e` po stránkách všude ve slově, bez vazby na sousedy; „materiál kola“ jen u vysokého znaku. K tomu jeho druhá teze: „počet i může značit něco, skoky nebo něco takového; vezme se to z aiin, ze kterého utrhneš půlku.“ Stroj I202; nula = počet `e` (`i`) rozdaný uvnitř kostry slova v ruce; planty podle stránky 0,2 / 0,4 proti podle slova; registrace přes `box.control`, obě předpovědi v hlavičce. Text přes `box.sources`, ruce 1–3.

**Výsledek `e`: počet `e` se mění se stránkou všude ve slově.** Počet `e` při dané kostře slova jde po stránkách ve všech slovech: z 9,9 / 11,0 / 10,3 (kontrola prošla); mezislovní korelace stránky z 23,8 / 31,6 / 32,1, tedy nastavení stránky, ne slovník typů. Platí i mimo vysoký znak: slova bez vysokého znaku z 8,0 / 12,3 / 6,3, začátek slova z 9,7 / 9,2 / 7,3; u vysokého znaku 3,5 / 5,8 / 6,2. Na sousedy nad stránku se počet `e` neváže (z −1,3 / −0,4 / −0,3, síla 0,85 až 0,98). Předpověď „materiál kola jen u vysokého znaku“ nesedí. Co to neříká (RemoteFox): „stránka nic nenastavuje, kolo je možná nějak specificky nastaveno na stránku“; a `e` může jít z kola (řada místo 16, prstenec 4) přes algoritmus a slovo otevřeného textu, „kdyby ho psal z kola 2/4, tak závisí na použitém algoritmu a slově cleartextu“. Čtení „`e` = značka psaná mimo kusy“ i „`e` z kola při nastavení po stránce“ dávají totéž; rozhodne čtení zpět.

**Výsledek `i` (rodina `a` výslovně rozložená na počet `i`): věcně po stránkách v rukou 2 a 3, formálně nerozhodnuto.** Mezislovní korelace stránky z 3,1 / 31,8 / 49,1 (kontrola prošla); hlavní míra z 1,8 / 11,8 / 12,8, ale kontrola na plantu 0,2 neprošla (0,4 ano), proto pod rozlišením. Normovaný efekt `i` v rukou 2 a 3 0,137 / 0,119, u `e` 0,036 / 0,051: počet `i` jde po stránkách relativně silněji než `e`. Vazba na sousedy ne. `ain` / `aiin` / `aiiin` 229 / 1 235 / 24, 594 / 915 / 45, 774 / 1 384 / 41.

**Přeběh `i` (K1 na 0,4 po pohledu):** platí u rukou 2 a 3 (z 11,8 / 12,8), ruka 1 slabé (1,84). **Přepis čárek:** ZL proti jeho čtení f49v a f66r 2 rozdíly z 415 kusů (0,5 %), v rodině `a` 0 z 41; obě stránky ale jsou ruka 1 a 5. **Jedno nastavení, nebo dva knoflíky (I222):** korelace posunu `e` (mimo rodinu `a`) a posunu `i` po stránkách ruce 2+3 r +0,16 (z 1,38, síla 0,61); plant jednoho stavu 0,4 dává r 0,64 až 0,86. Plně sdílený stav tam není, částečné sdílení test nevyloučí. `scripts/e_i_one_knob.py`, `scripts/minim_agreement.py`.

**Sloupec f66r proti počtu `e` / `i` v řádku:** pod rozlišením (`e` z −0,41, `i` neměřitelné, na f66r je jen `aiin`); plant v síle stránkového efektu (σ = 0,16 `e` na slovo) měřidlo na 24 řádcích v 8 znacích nenajde, najde až od 6×σ. Na f66r to rozhodnout nejde; leda spojit s f49v nebo hledat přes stroj s nastavením ze sloupce. `scripts/f66r_column_e.py`, `data/f66r_column_e_run.txt`.

**Meze:** kolo nastavené pro stránku od posunu v pořadí psaní neodliší (otevřené od I202); u `i` může stránkový efekt dělat i počítání minim při přepisu ZL nebo kvalita skenu. Agentka viděla čísla ruky 3 při časové sondě před registrací (předpověď byla zapsaná dřív), plant řádku kalibrovaný na rozdaném textu; v hlavičce.

**Soubory:** `scripts/e_state_mark.py`, `scripts/i_state_mark.py`, `data/results/2026-10-26_e_state_mark/e_state_mark_run.txt`, `data/results/2026-10-26_i_state_mark/i_state_mark_run.txt`.

### Tři grafické podoby: `ckhy`, `kchy`, `keey` (I221)

RemoteFox 26. 10.: „ta lavice tam imho skoro určitě není jen pro ozdobu … napsat dvě e za sebou je jednodušší než napsat e spojené … kdybych to dělal já, tak tím něco značím.“ Předpověď (jeho, zapsaná v registraci): tři podoby NEJSOU jedno slovo; Fable: spíš jedno slovo. Tvar ∈ {lavice, znak + `ch`, znak + rozepsané `ee`/`eee`, holý} při drženém jádru a pokračování; (a) stránka, (b) sousedé; planty podle stránky a podle pokračování; totéž pro `sh`. Slov s ≥ 2 podobami 149 / 78 / 128 (1 721 / 1 214 / 1 698 výskytů).

**Výsledek: zčásti. Podle registrovaného pravidla „nejsou jedno slovo“, věcně slabší.** Rozdělení podob po stránkách se liší nad nulou (korelace stránky z 25,5 / 18,2 / 25,6, kontrola prošla), nese to ale hlavně spojené `ch` proti rozepsanému `ee` (z 24,5 / 17,8 / 25,3), lavice proti `ee` jen 5,0 / 2,3 / 4,8. Stejně silně jdou po stránkách i podle kanonu opravdu různá slova (počet `e`: 17,0 / 14,8 / 28,0), takže stránka „jiné slovo“ od „téhož slova jinou podobou pera nebo nastavení“ neodliší. Sousedé se v rukách 2 a 3 neliší (síla 1,0), v ruce 1 ano (z 3,4); měřidlo sousedů ale neodliší ani známě různá slova. `sh` nerozhodnuto (kontroly neprošly, 36 / 22 / 14 slov).

**Meze:** otázka měřená přes stránku je slabá (se stránkou se mění grafická podoba, konfigurace kola i různá slova); šifra smazala vazbu mezi slovy, sousedé o totožnosti slova skoro nic neřeknou. Plant sousedů laděný před registrací jen na rozdaném textu (`changes`).

**Soubory:** `scripts/bench_three_forms.py`, `data/results/2026-10-26_bench_three_forms/bench_three_forms_run.txt`.

### Geometrické hledání se čtením zpět, vlna 1 na f66r (I223)

RemoteFoxova teorie (`remotefox/remotefox_teorie.md`, „Jak se to má vyzkoušet“): klíč čtený ze sloupce f66r jedním pravidlem, kolo jako geometrické buffery, čtení zpět latinským LM po třídách řady; tři rodiny nul (přeházené kolo, znaky sloupce, řádky) po 20 tazích; plant latiny ve tvaru rukopisu (F 0,1, 4 % chyb) s vlastním sloupcem; Timmův text bez obsahu jako podlaha. Statistika přebytek v bitech nad průměrem tahů, stroje s kusem „jeden znak“ mimo maximum (čtou cokoli ze slovníku stránky, zpět nečtou ani čistý plant); obojí po pohledu na kontroly (`geo_readback_floor`).

**Výsledek: slabé, stránka nepřečtena.** Vlna 1 (`geo_readback`, 10 368 strojů: jednotka písmeno / písmeno → slovo, nit / pravítko / bez čáry, kus celá / půlka před / půlka za (kus znak vyřazen z verdiktu: nečitelný), krok 9 hodnot, nastavení na řádek / blok, pravidlo znak → nastavení 3, disky 12|34 a 1|2|34, směr 2) na f66r v jeho čtení s klíčem ze sloupce: pravé kolo nečte stránku líp než přeházená kola (G 830 proti maximu nul 925), přeházené znaky (170 / 215) ani přeházené řádky (138 / 201); excess −94, pod podlahou Timma (−147). Plant téhož tvaru +1 855 a +1 395, pravý stroj první, čte zpět 0,43 / 0,36; Timm +2,9. Síla nedeklarovaná, proto „slabé“, ne „ne“. Jeho sázka (12|34, vstup řada, celá položka nebo půlka, krok o místo) byla uvnitř prostoru a stránku nepřečetla.

**Meze:** nevylučuje teorii, vylučuje kombinace os vlny 1 v rozsahu, který plant vidí (F ≤ 0,1; krok po písmenu rozlišitelný jen o místo a běžící klíč, autoklíč nerozlišitelný). Varianta „jeden znak z kola“ neposouzena. Podlaha z jednoho Timmova textu (slabá). Zbývá: jednotka slabika / slovo, 6 rozdělení disků, sčítané otáčení, výstupní prstenec 1 / 2 / střídání, V2 / V3, graf postav, nápisy středu, zobáček jako skok, abeceda na prstenci 4, 17 začátků u nastavení na řádek, nastavení po stránce, slova sloupce, místo 16 jako znak lavice, `e` a počet `i` z kola (I219, I220).

**Soubory:** `scripts/geo_readback.py` (5e41c79a), `scripts/geo_readback_floor.py`, `data/results/2026-10-26_geo_readback/2026-10-26_geo_readback_controls/geo_readback_controls_run.txt`, `data/results/2026-10-26_geo_readback_floor/geo_readback_floor_run.txt`.

### Geometrické hledání se čtením zpět, vlna 2 na f66r (fáze B, B2, C2; I238)

Vlna 2 (`geo_readback2`, prostor 2a: rozdělení disků × nezávislé / sčítané otáčení, výstup 3 / 1 / střídání, tři zobáčky prstence 1; fáze A dala sílu po třídách, podlahu Timma a síto) zúžená RemoteFoxovou podmínkou P-C (26. 10.: „qo leze z jednoho místa, jinde na kole q není“) na stroje, které umí napsat `q` výběrem `qokar`: 2aq, 307 152 z 734 832; prostor 2b `q` nenapíše, bez verdiktu. Fáze B brala P-C jako pravděpodobnost nula ve skóre: slova s `q`, která stroj nenapíše, nechala 68 % strojů 2aq na −inf na pravém kole a až 92 % na rozdaném, průměr přes tahy vyšel inf − inf, kontrola nan. RemoteFox 27. 10.: „beru q jako úkon teď, 66 jako tabulku zatím ne“; „podstatný je, že to chce vyřadit ty rodiny, co neumí napsat slova na q výběrem qokaru“. Fáze B2 a C2 proto s kotvou (tvar doplnil controller): `q` = skok na `qokar` (prstenec 1, 222,30 až 231,45°), zbytek slova od toho stavu pravidlem stroje; rozdaná kola jen ta, na kterých dávka `qokar` vybrat umí (10, u f66r 20); podlaha z pěti Timmů pod kotvou.

**Výsledek: ne v 86 z 306 tříd 2aq (pro skoro úplnou šifru), jinde slabé; stránka nepřečtena.** Pod kanonem `sh`+`y` (registrace 4c5f5ad4) kontrola 5 z 5: planty nad svou podlahou + 50 (+1 947 / +1 743 / +1 092), čtou zpět nejhůř 0,35, Timm vynechaný pod podlahou ostatních semínek (nejvýš −266,4). f66r: pravé kolo 336 proti maximu přeházených kol 1 043 (poslední z 21), znaky sloupce 307 / 298, řádky 216 / 288; excess −707, nad podlahou −757, kandidát žádný; nejlepší stroj (`letter beak after step cipherclass T34 out alt31`) vysvětlí 0,71 slov. Síla pod kotvou (3 060 plantů 2aq, každý čtený jako f66r): „ne“ 86 z 306 tříd, 220 pod rozlišením; stejně 86 pro obě hodnoty osy qonly (kus, který je jen `q`, písař opíše jako `q`, nebo jako kus o glyf dál; RemoteFox 28. 10.: „buď opíše q, nebo opíše kus“), tabulky se liší v jednotlivých buňkách o 0,1.

**Přepočet:** pod starým čtením `sh` (s/r/d, registrace 5ad18b1c) f66r 332 proti 997, excess −665, nad podlahou −715 a síla jen z fáze A bez kotvy (105 „ne“ z 540 tříd, smělo stát jen jako „ne pod sílou fáze A“). Pod kanonem `sh`+`y` excess −707, nad podlahou −757 a síla pod kotvou 86 z 306 (`data/geo_readback2c_run.txt`, qonly `data/results/2026-10-27_geo_readback2/2026-10-28_geo_readback2d/geo_readback2d_run.txt`); verdikt f66r se nezměnil, „ne“ teď stojí na síle pod kotvou.

**Meze:** vstup jen latinkou na řadě prstence 2 (vstup na 4 je osa další vlny, T120). Pravítko píše čáru niti: zapisovač bere `psis[0]`, čtečka pravítka čte všechny čáry (nadmnožina), proto pod první registrací B2 (d0e4b037) padla kontrola u plantA2 (vyhrál týž stroj s nití) a síla tříd s pravítkem je dolní mez (pravítko po × kus: 0,00 / 0,01 / 0,26); pravítko jako samostatný písař = TODO vlny 3. Kus s `q` delší než samotné `q` písař píše bez `q`, čtečka ho čte s `q`, takže nevysvětlí žádné slovo: síla dávek s výstupem z prstence 1 je dolní mez. Pod qonly `q` vznikají slova „q q“ (skok i kus píšou `q`). Sílu qonly porovnává s f66r a Timmem čtenými starou čtečkou; nová čtečka je posune nejvýš o 37 bitů (f66r) / 65 bitů (podlaha), f66r leží 757 bitů pod svou podlahou + 50, verdikt nedotčen. Kotva `q` (úkon „vyber `qokar`“) je pracovní volba, ne zjištění (RemoteFox 28. 10., T123). U plantA1 (T234, zobáček 195) kotva skoro neváže (62 z 68 stavů vybere `qokar` i bez skoku). „Ne“ jen pro skoro úplnou šifru (F 0,1, 4 % chyb). Spouštěč skoku jen `q` v textu (`-y`, D4, nepostaveno); 2b bez verdiktu (P-C).

**Soubory:** `scripts/geo_readback2.py`, `scripts/geo_readback2_floor.py`, `scripts/q_anchor_sieve.py`, `scripts/geo_readback_qonly_probe.py`, `data/results/2026-10-27_geo_readback2/geo_readback2_run.txt` (B), `data/results/2026-10-27_geo_readback2/2026-10-27_geo_readback2b2/geo_readback2b2_run.txt` (B2, d0e4b037), `data/results/2026-10-27_geo_readback2/2026-10-27_geo_readback2b2_floor2/geo_readback2b2_floor2_run.txt` (B2, 5ad18b1c), `data/results/2026-10-27_geo_readback2c2/geo_readback2c2_run.txt` (C2), `data/results/2026-10-27_geo_readback2/2026-10-28_geo_readback2c_controls/geo_readback2c_controls_run.txt`, `data/geo_readback2c_run.txt` (kanon `sh`+`y`, síla A2), `data/results/2026-10-27_geo_readback2/2026-10-28_geo_readback2d/geo_readback2d_run.txt` (síla qonly).

### Geometrické hledání se čtením zpět, vlna 3 na f66r (krok o počet i nebo e; I244)

RemoteFox 27. 10.: „souhlasím s agentkou a otočením o počet i, právě tohle mě mate [`ain` proti `aiin`], tak by to chtělo prověřit. nevím jestli vztáhnout to samý i na počet e“. Vlna 3 (`geo_readback3`, prostor 3aq: bloky 2aq × krok po slově, 478 656 strojů; tvar doplnila agentka): po slově se kolo pootočí o počet `i` posledního kusu rodiny `a` (`icount`), se směrem podle koncovky `n` / `r` v obou přiřazeních (`icount_nr`), nebo o všechna `e` slova (`ecount`, lavice počítá svá dvě `e`); počet vyrábí písař z kusu kola (`aiin` → `a` + k `i` + `n`), k ze stavu nebo z místa písmene, klik 1 nebo 17; kotva `q`, Timm × 5, čtyři planty, síla po třídách a rozlišení proti témuž klíči bez kroku. Kanon `sh`+`y`.

**Výsledek: ne v 231 z 272 tříd (pro skoro úplnou šifru), jinde slabé; stránka nepřečtena.** Kontrola 5 z 5 (registrace a2ab5bf4): planty C1–C4 nad podlahou +2 254 / +2 839 / +2 082 / +2 529, čtou zpět nejhůř 0,48, Timm vynechaný nejvýš −197,3. f66r: pravé kolo 366 proti maximu přeházených kol 918 (poslední z 21), znaky sloupce 268 / 320, řádky 290 / 395; excess −551,8, nad podlahou −601,8, kandidát žádný; nejlepší stroj `letter beak after step icount [i from state x1] T34 out alt31` vysvětlí 0,67 slov a čtečka struktury to není (na plantech, které nepsal, nejvýš +997 proti T + 50 = 1 611). Síla (2 720 plantů): „ne“ 231 z 272 tříd pod qonly `q`, 232 pod `piece` (bez qonly 233); krok je od téhož klíče bez kroku rozlišen v 271 z 272 tříd.

**Meze:** i-krok na f66r je slabý test: v jeho čtení f66r je `ain` jen 1× (rodina `a` skoro jen `aiin`), stránka počet `i` skoro nemění; pravý test `ain` / `aiin` jsou ruce 2–3. `ecount` počítá všechna `e` slova (běh `e` pod otevřeným pořadím lavice čitelný není); `iecount` nepostaven. Platí meze vlny 2: vstup na 2 (T120), pravítko = nit, kus s `q` delší než `q` čtený s `q`, kotva `q` pracovní volba (T123), f66r a Timm čtené starou čtečkou (verdikt nedotčen). Jedna stránka.

**Soubory:** `scripts/geo_readback3.py`, `scripts/geo_readback3_floor.py`, `data/results/2026-10-27_geo_readback3/2026-10-28_geo_readback3b_controls/geo_readback3b_controls_run.txt`, `data/results/2026-10-27_geo_readback3/2026-10-28_geo_readback3b/geo_readback3b_run.txt`, `data/results/2026-10-27_geo_readback3/2026-10-28_geo_readback3c/geo_readback3c_run.txt` (síla qonly).

### Geometrické hledání se čtením zpět, vlna 2 na f66r se vstupem na prstenci 4 (I246)

RemoteFox 26. 10. k řadě prstence 2: „4× se opakuje a možná, jak přepisuješ slovo, jdeš do dalších kvadrantů“, prstenec 4 „taky má abecedu“; 28. 10.: „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“ (T120). Vlna 2 s kotvou `q` (jako I238) s písmenem na abecedě prstence 4 místo řady prstence 2: prostor 2aq4, 291 600 strojů v 1 674 dávkách; abeceda = 17 jednoznakových znaků prstence 4 na 30 položkách, homofony všechny položky znaku, protiznak z řady. Kanon `sh`+`y`, jeho čtení f66r, Timm × 5 pod kotvou jako podlaha, tři plné planty, síla po třídách. Předpověď před během: f66r uvnitř nul.

**Výsledek: slabé, stránka nepřečtena; „ne“ pro skoro úplnou šifru jen v 11 z 252 tříd, 241 pod rozlišením.** Kontrola 5 z 5 (`box.control` geo_readback2_floor 2aq4, pravidlo 57d4336c): planty nad svou podlahou + 50 +571 / +153 / +719, čtou zpět nejhůř 0,365, Timm vynechaný nejvýš −275,5. f66r: pravé kolo 238 proti maximu přeházených kol 755 (poslední z 21), znaky sloupce 220 / 290, řádky 195 / 271; excess −517, nad podlahou −567, kandidát žádný; předpověď sedí. Síla pod kotvou (2 520 plantů, T + 50 = 1 379,3 bitu) dává tytéž počty pro qonly `q` i `piece`; z 11 tříd „ne“ je 10 s jednotkou `verbose`; vstup 4 je od vstupu 2 rozlišen v 248 z 252 tříd. Proti vstupu na řadě prstence 2 (I238: −707 / −757, „ne“ v 86 z 306) leží f66r stejně v nulách, planty jsou ale slabší (+153 až +719 proti +1 092 až +1 947) a „ne“ pokrývá jen 11 tříd.

**Meze:** 241 z 252 tříd pod rozlišením, vstup na prstenci 4 tím vyloučený není. „Ne“ jen pro skoro úplnou šifru (F 0,1, 4 % chyb). Platí meze I238: pravítko píše čáru niti (síla pravítka po / před / celé 0,00 / 0,00 / 0,14 = dolní mez), kus s `q` delší než `q` čtený s `q`, kotva `q` pracovní volba (T123). Nejlepší stroj na f66r (`letter ruler after step cipherclass T4 in 4 out alt31`) vysvětlí 0,95 slov, přeházená kola ale čtou stránku líp. Vlna 3 se vstupem na prstenci 4: I247. Jedna stránka.

**Soubory:** `scripts/geo_readback2.py` (`--space 2aq4`), `scripts/geo_readback2_floor.py`, `data/results/2026-10-29_geo_readback2e_controls/geo_readback2e_controls_run.txt`, `data/results/2026-10-29_geo_readback2e/geo_readback2e_run.txt`.

### Geometrické hledání se čtením zpět, vlna 3 na f66r se vstupem na prstenci 4 (I247)

RemoteFox 26. 10. k řadě prstence 2: „4× se opakuje a možná, jak přepisuješ slovo, jdeš do dalších kvadrantů“, prstenec 4 „taky má abecedu“; 28. 10.: „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“ (T120). Vlna 3 (krok kola po slově o počet `i` posledního kusu rodiny `a`, se směrem podle `n` / `r`, nebo o všechna `e` slova; I244) s písmenem na abecedě prstence 4: prostor 3aq4 = bloky 2aq4 × 16 kroků, 516 672 strojů v 2 968 dávkách; místo písmene pro počet = jeho místo v abecedě prstence 4. Kotva `q`, kanon `sh`+`y`, jeho čtení f66r, Timm × 5 pod kotvou jako podlaha, čtyři plné planty (C1–C3 přesazené na geometrii, která na 4 `qokar` vybere), síla po třídách, vedle rozlišení od vstupu 2. Předpověď před během: f66r uvnitř nul ve většině tříd.

**Výsledek: slabé, stránka nepřečtena; „ne“ pro skoro úplnou šifru v 67 z 224 tříd, 157 pod rozlišením.** Kontrola 5 z 5 (`box.control` geo_readback3_floor 3aq4, pravidlo bd3ea022): planty C1–C4 nad podlahou + 50 +1 444,6 / +1 413,7 / +1 628,6 / +1 645,5, čtou zpět nejhůř 0,729, Timm vynechaný nejvýš −408,9. f66r: pravé kolo 307,3 proti maximu přeházených kol 805,9 (poslední z 21), znaky sloupce 200,8 / 288,2, řádky 214,5 / 336,5; excess −498,6, nad podlahou −548,6, kandidát žádný; předpověď sedí. Síla pod kotvou (2 240 plantů, T + 50 = 1 280,1 bitu) dává tytéž počty pro qonly `q` i `piece`; z 67 tříd „ne“ je 52 s jednotkou `verbose`; vstup 4 je od vstupu 2 rozlišen ve 224 z 224 tříd (planty 2 240 z 2 240), krok od klíče bez kroku ve všech třídách (told apart 0,8 až 1,0). Proti vlně 2 se vstupem 4 (I246: −517 / −567, „ne“ 11 z 252) má vlna 3 planty silnější a „ne“ v 67 třídách; proti vlně 3 se vstupem na řadě (I244: −551,8 / −601,8, „ne“ 231 z 272) leží f66r stejně v nulách, „ne“ ale pokrývá menší část prostoru.

**Meze:** 157 z 224 tříd pod rozlišením, vstup na prstenci 4 ve vlně 3 tím vyloučený není. „Ne“ jen pro skoro úplnou šifru (F 0,1, 4 % chyb). Pravítko píše čáru niti a má slabou sílu (klik 1 po / před / celé 0,12 / 0,07 / 0,69, klik 17 0,14 / 0,10 / 0,65; nit 0,99 až 1,00); read back medián 0,74. Nejlepší stroj na f66r (`letter beak after step ecount [e from place x17] T34 in 4 out alt13`) vysvětlí 0,88 slov, přeházená kola ale čtou stránku líp a od téhož klíče bez kroku se na f66r neliší (odstup −20,8 bitu). Platí meze I244 (i-krok na f66r slabý test, `ain` 1×; `ecount` počítá všechna `e` slova) a I238 (kus s `q` delší než `q` čtený s `q`, kotva `q` pracovní volba, T123). Krabička bez deklarované síly vrací jen „weak“. Jedna stránka.

**Soubory:** `scripts/geo_readback3.py` (`--space 3aq4`), `scripts/geo_readback3_floor.py` (`--space 3aq4`), `data/geo_readback3d_controls_run.txt`, `data/results/2026-10-29_geo_readback3d/geo_readback3d_run.txt`.

### Které použití kola vyrobí stránkový počet `e` a `i` (I224)

RemoteFox 26. 10.: „jak by muselo být kolo nastaveno či používáno, aby se tohle objevovalo“ (k I219, I220). Pro 544 různě píšících strojů vlny 1 a každé nastavení na stránku: kolik `e` a `i` vzhledem ke kostře slova vydají, a jestli se to mezi nastaveními mění tolik, jako se v rukopisu mění mezi stránkami (σ_e 0,143 / 0,164, σ_i 0,155 / 0,149, ruce 2 / 3). Pak obrácení: nastavení stránky z jejího přebytku `e`.

**Výsledek: žádný stroj vlny 1 to nezopakuje (0 z 544 pro `e` i `i`); opis kusů kola počet `i` měnit nemůže.** Kolo zná rodinu `a` s `n` jen jako `aiin` (`opaiin`, `saiin`, `aiin`, `chedaiin`, `daiin`), takže opis nikdy nedá `ain` ani `aiiin`: σ_i = 0 u všech strojů ze stavby kola. Počet `e` vzhledem ke kostře opis celé položky taky nemění (σ_e = 0 přesně); nenulové jen při useknuté půlce, jednom znaku nebo `e` z prstence 4 (v pásmu rukopisu 36 strojů, hlavně krok „žádný“). Obrácení na nastavení po stránkách je pod rozlišením (kontrola neprošla: jedno číslo na stránku nastavení neurčí).

**Co z toho plyne (hypotéza):** počet `i` (a nejspíš `e`) písař nepíše opisem z kola, ale krokem podle stavu (třeba počet čárek), což sedí na RemoteFoxovo „počet i může značit … skoky“. Osa pro vlnu 2 a hrubou sílu.

**Meze:** nastavení drženo celou stránku; psaní bez cizích kusů (s podílem F by efekt zeslábl na 1 − F).

**Soubory:** `scripts/wheel_e_inverse.py`, `data/results/2026-10-26_wheel_e_inverse/wheel_e_inverse_run.txt`.

### Loupání stránkové vrstvy a vazba slov (I226)

RemoteFox 26. 10.: „máme nějakou možnost nějak odloupnout kus šifry, nebo slupky … jsem čekal, že po měsíci … nám z toho leze něco, co má aspoň vazby slov mezi sebou (v cleartextu)“. Vrstvy loupané v pevném pořadí (čárky `i`, běhy `e`, podoby lavice, `k`/`t`, `p`/`f`, rámy pryč = jádro, barva stránky); po každé vazba slovo → slovo (`wl in`, I208) proti náhodnému sloučení typů do bloků stejné velikosti (past kolizí) a bez dvojic se stejnou kostrou. Kontrola: latina s vazbou, oblečená vrstvami v síle I219 / I220, loupání ji musí vrátit; negativy (přeházená písmena, `e` jako obsah, Timm, přeházená slova). Registrace přes `box.control`, 8 vrstev.

**Výsledek: zčásti. Sloupnutí běhů `e` vazbu vrátí (ruce 2, 3), ale vazba otevřeného textu to není.** Po L2 `jump` z 1,4 / 3,8 / 5,0 (do L5 až 2,5 / 5,7 / 8,5), kontrola prošla od L2. Nejsilnější dvojice jsou šev (`-dy` → `qok-`, I145) a slova rozdělená mezerou před `ain` (`or` → `ain`, `s` → `ain`, `r` → `ain`). Jádro → jádro (L6, L7) „ne“ ve všech rukách při síle 1,00: co se váže, sedí v rámech a ve švu, ne v jádru. Délka běhu `e` a počet `i` se k sousedovi chovají jako šum navíc (sedí na „vrstva nese nastavení, ne obsah“). Ruka 1 „ne“.

**Meze:** kontrola dokazuje, že míra uvidí vrstvu tohoto typu, ne že vrstva rukopisu je tahle; vrstva `i` (L1) pod rozlišením. Post hoc bez slov ≤ 2 symboly drží ruka 2, ruka 3 ne. Číslo ruky 2 na L3 agentka viděla před registrací (v `changes`). Další krok: týž test bez slov před `ain`, registrovaný předem; `or ain` jako jeden celek (RemoteFoxovo samostatné `or`).

**Soubory:** `scripts/peel_page_layer.py`, `data/results/2026-10-26_peel_page_layer/peel_page_layer_run.txt`.

### Popisky jako druhé svědectví vlny 1 (I227)

RemoteFox 26. 10.: „první písmeno popisku diktuje nastavení kola, nebo část nastavení; popisek stojí standalone … u popisku musíš nastavit podle prvního písmena, jako kdyby to byl samostatný řádek“. Stroje vlny 1 (10 368, glyph stroje mimo maximum) s klíčem z prvního glyfu každého popisku čtou zbytek popisku zpět; nuly: první glyfy rozdané mezi popisky a přeházené kolo; plant latiny ve tvaru popisků; Timm. Vyhodnocení podlahovým merge (`geo_readback_floor --one-word-lines`, jedna registrace 371decbf).

**Výsledek: ruce 1 a 4 i mapa růžic uvnitř nul (slabé); planty rukou 1 a 4 prošly, na mapě kontrola neprošla.** Ruka 1 (270 popisků): G kola 474 proti maximu nul 555 (excess −81), znaky 107 / 181; nad podlahou −131. Ruka 4 (669 popisků): 1 195 proti 1 608 (−413), nad podlahou −463. Plant ruky 1 +1 241 (pravý stroj první ve své třídě, zpět 0,44), ruky 4 +2 870. Mapa růžic (fRos, 137 popisků, jeho čtení ze skenu `data/fRos_remotefox_readings.tsv`, jinde ZL): 238 proti 341 (−104), nad podlahou −154, přes všechny stroje −306; plant +711, ale jeho stroj o 1,3 bitu za dvojčetem `step one | block place`: kontrola padá na identitě vnořených strojů, 137 popisků stroj nerozliší. Popisky rukou 1 a 4 vlna 1 nepřečetla stejně jako f66r (I223); mapa je slabší svědectví.

**Meze:** síla nedeklarovaná (slabé, ne ne); jedna oprava kontrol po pohledu (na jednoslovných řádcích krok po slově a osa `lone o` nepůsobí, dvojčata pravého stroje jsou jedna třída); druhý pohled (mapa): řádek a blok se nesloučí, blok nese místo zobáčku přes popisky bloku, je to osa. Timm na popiscích −204 / −332 / −28, podlaha tedy 0. Ruka 2 vynechaná (pod rozlišením).

**Soubory:** `scripts/label_readback.py`, `scripts/geo_readback_floor.py`, `data/results/2026-10-26_label_readback/2026-10-26_label_readback_floor/label_readback_floor_run.txt`, `data/results/2026-10-26_label_readback/2026-10-26_label_readback_fRos_floor/label_readback_fRos_floor_run.txt`, `data/results/2026-10-26_label_readback/2026-10-26_label_readback_fRos/label_readback_fRos_run.txt`.

### Útok se známým textem na mapu růžic (I229)

Mapa růžic jako kotva nastavení (RemoteFox 26. 10.), jeho čtení popisků ze skenu. Tři útoky: (1) jedno nastavení kola pro celou mapu (σ × krok × počátek abecedy × směr, 11 560 nastavení): kolik popisků napíše jako latinská slova, proti nulám mapa × náhodná latinská slova a popisky jiných stránek; tři stroje (tolerance 1, tolerance 0, přísný: znak, který řada má, jen jako svůj prvek řady); `ddss{sh}x` (fRos.14) jako projekce, ručičky ciferníku jako nastavení (post hoc); (2) obrácené hledání cesty `ytedar` → `ddss{sh}x` → `daldas` s volnými prvky a latinským bigramem; (3) `ddss{sh}x` jako římské číslo pod přísným strojem a mapa přečtená pod těmi nastaveními pro oči.

**Výsledek: uvnitř nul; teorii netestuje.** Mapa 61 popisků proti maximu nul 62 / 68 (excess −7), s prvním znakem jako klíčem 48 proti 56 / 59 (−11); tolerance 0 −5 / −1, přísný stroj −3 / 0. `ddss{sh}x` jde napsat při 340 z 340 (σ, krok) jako každý šestijednotkový popisek; ručičky ciferníku nic nezvednou (nejlépe 56 proti nulám 63). Obrácené hledání excess −7,4 / −12,2 / −7,4, celá cesta −12,6 (z 0,77 / −0,44 / 0,86 / 0,56). Římské číslo při 2 z 340 nastavení (`ccsssu`, `ccccsu`), u šestijednotkových popisků jiných stránek 0 až 330; mapa pod nimi je kaše. Všechny tři stroje jsou záměna jednoho znaku přiloženým kolem (najdi znak, přiřaď písmeno, opiš) bez kroku přes jiný prstenec: podmínka `program_jiny_prstenec` (RemoteFox 26. 10. večer) je vyškrtává, takže „nic“ postup nezkouší.

**Zastaveno:** substituce tříd řady po kroku kola (`rosette_subst_after_wheel`, větev bez sloučení) po kouřovém běhu: 597 ze 713 kusů dlouhých popisků (84 %) je znak řady a přísný stroj čte vlastní místo znaku, tedy opět záměna bez kroku přes jiný prstenec.

**Meze:** síla nedeklarovaná; po prvním běhu přidané přísnější stroje (registrovaný napíše 4+ popisky při každém nastavení, pod ním test sílu nemá); kolo rozseká 142 ze 160 popisků.

**Soubory:** `scripts/rosette_known_text.py`, `scripts/rosette_path_reverse.py`, `scripts/rosette_roman_read.py`, `data/results/2026-10-26_rosette_known_text/rosette_known_text_run.txt`, `data/results/2026-10-26_rosette_path_reverse_free/rosette_path_reverse_free_run.txt`, `data/results/2026-10-26_rosette_roman_read/rosette_roman_read_run.txt`.

### Interpret `wheel_vm` se známou odpovědí (I230)

Kolo jako bytecode pro interpret v C (`wheel_vm`, prostor os podle RemoteFoxe: fáze A bez kroku, B krok o písmeno nebo slovo, C zarovnání). Test: Pater noster a Jan 1 zašifrované vylosovaným programem každé fáze ve tvaru f66r, hledání zpět přes omezený prostor (120 / 80 / 80 programů × 17 počátků abecedy); pořadí podle přebytku nad náhodnými slovy stránky; nuly přeházené kolo a náhodná slova.

**Výsledek: dvě vady opravené, přeměření slabé.** (1) Přetečení hlavičky: blok stránky přepisoval registry prstenců 2 a 3; po opravě čte fáze A při vylosovaném nastavení zpět 0,70 písmen místo 0,37. (2) Díry prstence 4: prstenec 4 nemá znak pro místa 10 a 17 řady (`169v`, `172`); šifrování tam tiše psalo kus předchozího písmene, čtení to zakazovalo, takže plant fáze C byl z 20 % vadný a jeho „selhání“ byla vada plantu. Interpret takové písmeno teď odmítne a `find` na prstenci je ven (žádný prstenec nemá všech 17 znaků řady, I236): 132 192 z 347 004 živých programů patra 1 (38,1 %). Přeměření s platnými planty na jednom losu: pravý program podle přebytku A 3., B 7., C 4.; čte zpět 0,44 / 0,30 / 0,11 (náhoda 0,07 / 0,05 / 0,10); počátek abecedy A a B správně, C ne. Nuly prošly (přeházené kolo: pravý program 5. až 7., náhodná slova 9. až 35.).

**Meze:** jeden los na fázi, síla nedeklarovaná; nahoře jsou dvojčata o osu vedle s volnějším čtením. Písařské chyby (`wheel_vm_known_scribe`) změřené jen na staré fázi C se vstupem z prstence 4, bez verdiktu. Přeměření na víc losech běží.

**Soubory:** `scripts/wheel_vm.py`, `scripts/wheel_vm_known.py`, `scripts/wheel_vm_known_scribe.py`, `data/wheel_vm_known_run.txt`, `data/results/2026-10-26_wheel_vm_known_scribe/wheel_vm_known_scribe_run.txt`, `data/results/2026-10-26_wheel_vm_known_overlap/wheel_vm_known_overlap_run.txt`.

### Zobáčky prstence 1 jako výstupní sekce knihy (I231)

RemoteFox 26. 10.: zobáčky možná oddělují výstupní sekce, proto v lázních leze tak nezvykle moc `qo`. Tři `v` prstence 1 na 308,25°, 332,35° a 195,5° dělí kolo na úseky U1 (`v saly soeos`), U2 (`vs ar okees … karody`) a U3 (`v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin`). Pro sekci knihy a úsek: podíl slov složených z 1 až 2 kusů úseku minus podíl ostatních sekcí na tomtéž oblouku; nuly oblouk téže šířky posunutý po kole a slova rozdaná mezi sekce; plant herbář B s 15 % slov z kusů U3. Dvě podoby: kusy (běh aspoň 3 jednotek položky) a celé položky.

**Výsledek: nerozhodnuto, kontrola neprošla v žádné podobě.** Kusy: plant z 1,95 (rank 2), lázně U3 z 1,41, recepty U3 z 1,51. Celé položky: plant z 2,63, první ze 73 posunů (práh z 3); recepty U3 z 2,24 (rank 1), lázně U3 z 0,94. Vedle: slova `qo-` lázní (bez `q`) z celých položek U3 0,21 proti 0,12 ± 0,04 posunů, první ze 73 (z +2,06); ostatní slova lázní z +0,85. Sedí na RemoteFoxovo „`qo` z U3“, pod neprošlou kontrolou to ale nic neváží.

**Meze:** tři pohledy a změna míry po každém (`changes` ve výpisu); test nemá sílu pod ~25 % slov sekce; oblouky stejné šířky nabízejí různě moc (sd podílu 0,09 až 0,11).

**Soubory:** `scripts/beak_window_words.py` (`--pieces whole`), `data/results/2026-10-26_beak_window_words/beak_window_words_run.txt`, `data/results/2026-10-26_beak_window_words/2026-10-26_beak_window_items/beak_window_items_run.txt`, pohledy `data/results/2026-10-26_beak_window_words/2026-10-26_beak_window_words_look1/beak_window_words_look1_run.txt`, `data/results/2026-10-26_beak_window_words/2026-10-26_beak_window_words_look2/beak_window_words_look2_run.txt`.

### `q` jako přechod do další čtvrtiny řady (I232)

Hypotéza controllera 26. 10.: jediné `q` kola (`qokar`, prstenec 1) stojí na začátku čtvrté čtvrtiny řady, hned za `172`; píše se `q`, když zobáček přejde do další čtvrtiny? Tři ruční odečty: (a) po `qo` jdou jednotky po řadě dopředu (1 až 8 míst) víc než po `o`; (b) vzdálenosti mezi začátky `q`-slov v řádku leží na jedné fázi mod 17 (Rayleighovo R); (c) `qo-` po konci čtvrtiny: po `-y` (místo 15) a `-e` (místo 16). Nuly: jednotky rozdané uvnitř slova, slova rozdaná uvnitř řádku; plant pro (b): `q` před slovem, kde počet písmen překročí násobek 17.

**Výsledek: nepodpořeno.** (a) po `qo` jdou jednotky dopředu méně než po `o`: z −1,6 / −6,5 / −7,7 (síla 1,00, „ne“). (b) v písmenech perioda 17 není: z 1,4 / 0,6 / 0,5 (ruce 2 a 3 „ne“ při síle 0,98 a 0,99); plant R 0,64, z 32,4. (c) `qo-` po `-y` 1,59 / 1,68 / 1,78× (z 11,6 / 28,8 / 24,8), po `-e` 0,72 / 0,50 / 0,46× na 32 / 21 / 25 párech: vazba je hláska `y` (D4), ne konec čtvrtiny.

**Meze:** v jednotkách místo písmen je R u rukou 2 a 3 nad nulou (z 4,7 / 4,2), nevyložené; `-e` na konci slova je vzácné, síla (c) pro `-e` 0.

**Soubory:** `scripts/q_quarter_sign.py`, `data/results/2026-10-26_q_quarter_sign/q_quarter_sign_run.txt`.

### Začátky slov z prstence 1 a zobáčky jako teleporty (I233)

RemoteFox 26. 10. (přes controllera): začátek slova (první půlka) jde vždy z prstence 1, zbytek odjinud; vysvětlilo by to `qo`, hustotu `ok` a tři `qo-` za sebou na f76r.3. Dál: zobáčky jako teleporty (vlezeš do zobáčku, vylezeš u zobáčku u `qo`, nebo vezmeš `ok` z `okeey`, `da` z `daram`). Tři míry: (1) podíl slov, jejichž první dvě jednotky jsou začátkem položky prstence 1, minus prstence 3 a 4 (nula: začátky položek rozdané mezi prstence); (2) bity na slovo, když ukazatel dopadá rovnoměrně na položku prstence 1 / 3 / 4 / úseku; (3) okna za třemi zobáčky (3 položky, 30° přes prstence 1, 3, 4) proti náhodným oknům. `q` jako značka i jako kus.

**Výsledek: slabé, spíš proti.** (1) prstenec 1 proti 3+4 −0,06 / −0,05 / −0,10 (z −1,8 / −1,3 / −2,0, `q` jako značka). (2) prstenec 3 je stejně dobrý jako 1: ruka 1 −7,67 proti −7,74 bitu na slovo, ruka 2 −7,41 / −7,28, ruka 3 −7,46 / −7,43. (3) okna za zobáčky z −0,24 až +1,51 proti náhodným oknům. Kontrola neprošla: plant (30 % slov se začátkem položky prstence 1) z 1,21 a 1,37, práh 3.

**Meze:** statistika přes ruku, ne čtení zpět; bez prošlé kontroly „ne“ není „ne“. Neruší podmínku `q_jen_z_qokar` (ta se týká jen `q`-slov).

**Soubory:** `scripts/word_start_ring.py`, `scripts/word_start_likelihood.py`, `scripts/word_start_beaks.py`, `data/results/2026-10-26_word_start_ring/word_start_ring_run.txt`, `data/results/2026-10-26_word_start_likelihood/word_start_likelihood_run.txt`, `data/results/2026-10-26_word_start_beaks/word_start_beaks_run.txt`.

### Vazba konce `y` a začátku `qo` po stránkách (I234)

RemoteFox 26. 10.: vazba `-y` → `qo-` říká něco o konfiguraci; v nakreslené poloze kola stojí pod `qokar` (prstenec 1) na tomtéž paprsku `sheky` prstence 4, takže `-y` → `qo` je krok z prstence 4 na prstenec 1. Je-li vazba stopa natočení prstence 4 proti 1, mění se se stránkou (konfigurace kola). Míra: vážený rozptyl poměru P(`qo-` | `-y`) / P(`qo-`) po stránkách ruky; nula binomické vzorkování při stejné vazbě všude; plant ruka 2 se slovy každé druhé stránky rozdanými (vazba tam zmizí).

**Výsledek: slabé; vazba je po stránkách stejná v mezích vzorkování, kontrola ale neprošla.** Poměr ruky 1,58 / 1,68 / 1,78×; rozptyl stránek z −2,2 / −0,46 / −0,28 (105 / 46 / 31 stránek, 2 666 / 4 732 / 4 293 párů na `-y`); po rozdání slov uvnitř stránek poměr 1,06 / 1,00 / 1,01. Plant z 0,98 (práh 3): test nevidí ani vazbu vypnutou na polovině stránek.

**Meze:** síla 0 až 0,01; f66r má na slovo málo párů.

**Soubory:** `scripts/qo_after_y_pages.py`, `data/results/2026-10-26_qo_after_y_pages/qo_after_y_pages_run.txt`.

### Počet `i` a koncovka `n` / `r` jako instrukce kola (I239, I240)

RemoteFox 26. 10.: počet `i` = „počet kroků kola, kdy točíš doprava/doleva, nebo z jakého kola čteš“; „co následuje za i? … musí se měřit per stránku“. Navazuje na I225 (`a` + 1 až 3 `i` + `n`/`r`, dva údaje) a I220. Část 1 po stránkách: E = jde koncovka po stránkách při drženém kmeni a počtu `i` (stroj I220); K = posouvají se počet `i` a koncovka po stránkách spolu (vážené r, nula přehazuje stránky mezi tokeny uvnitř kmene). Část 2 na kole (`box.wheel`, disky 12|34, nit, nejmenší krok mezi umístěním slova a dalšího slova): počet `i` proti prstenci dalšího slova a proti úhlovému posunu mod 17; nula drží stránku, koncovku a šev. Planty vlnou 2 ve tvaru rukopisu (krok, prstenec, negativ), 4 % chyb, F 0,1; registrace `box.control` před měřením. Text přes `box.sources`, ruce 1 až 3: jeho čtení f49v, jinde ZL přes kanon; f66r (ruka 5) v testu není.

**Výsledek: zčásti.** Koncovka po stránkách z 1,8 / 4,2 / 10,9 (`rs_hook` 1,7 / 5,3 / 9,6), kontrola na plantu 0,2 neprošla (0,4 ano): slabé, jako I220. Spolu, nebo zvlášť: ruce 2+3 spíš jedním nastavením (r 0,72 proti nule 0,27, z 4,3; plant jednoho knoflíku 0,4 r 0,58, dvou 0,23; kontrola prošla), ruce zvlášť z 2,8 / 3,0 slabé, ruka 1 −1,4: nerozhodnuto (I239). Na kole počet `i` prstenec dalšího slova v rukou 1 a 2 neurčuje (z −1,05 / −0,50, síla 0,90 / 0,93, kontrola prošla); ruka 3 z 3,68, přebytek 0,013 bitu proti 0,058 u plantu (čtvrtina), slabé. Posun mod 17: plant kroku neprošel (z 0,27), rukopis −1,8 / −1,1 / 1,6, slabé (I240). Přepočteno 28. 10. pod kanonem `sh` = s/r/d/y (344b63a8): I239 beze změny, I240 nová čísla, verdikty stejné. Předpověď agentky („dva knoflíky“, K pod 3) nesedí, vyšel spíš jeden.

**Meze:** krok o počet `i` žije ve švu (první jednotka dalšího slova), nula šev drží, takže krok tenhle test principiálně nevidí; rozliší ho jen stroj (osa „krok kola o počet `i` posledního kusu“ do vlny 3 / interpretu). Směr `n`/`r` (doprava / doleva) bez plantu, z 0,6 / 0,8 / −0,2, bez verdiktu. Nula ze zadání (počet `i` přeházený uvnitř stránky) na „spolu, nebo zvlášť“ neodpoví (drží rozdělení obou na stránce; z 14,9 / 17,5 / 43,6 říká jen, že `i` a koncovka jsou svázané uvnitř jednotky), rozhoduje nula, která přehazuje stránky uvnitř kmene. Síla K pro ruce 2+3 0,29.

**Soubory:** `scripts/icount_instruction.py`, `data/results/2026-10-27_icount_instruction/icount_instruction_run.txt`.

### Lavice jako značka přechodu mezi prstenci (I241)

RemoteFox 26. 10. (TODO): „první písmeno, co opisuju najednou z kruhu 2/4, dám do lavice, abych to zdůraznil“; „tohle prostě potřebujeme ověřit“. Navazuje na I215 až I218. Slova na kole `box.wheel` (napasování `icount_instruction.Fit`: disky 12|34, nit, 1–2 kusy jedné čáry, nejméně kusů), řetěz řádku nejmenším krokem; přepnutí = kus z jiného prstence než kus před ním. Míra: podíl lavic na přepnutí, pravidlo any (jakékoli přepnutí) a 24 (přepnutí do prstence 2 nebo 4, jeho přesná varianta). Lavice čtená dvakrát: canon (`e X e`, tři pořadí) a mark (jeho věta doslova: lavice = znak X, `e` jsou značka). Nula: štítek lavice přeházený mezi místy téže stránky, třídy znaku a znaku před a za. Planty zapisovačem vlny 2 (verbose, nit, T34, out alt13 / alt31) s lavicí na přepnutí, negativ a rozdaný rukopis; registrace `box.control` před měřením. Text přes `box.sources`, ruce 1 až 3 (jeho čtení f49v, jinde ZL přes kanon); f66r z jeho papírových bloků vedle.

**Výsledek: ne.** Přesná varianta (mark 24) z 0,57 / 1,05 / 0,16, síla 1,00 všude; obecná (mark any) z 0,23 / 1,26 / −1,36, síla 0,98 / 0,96 / 0,87; kontroly prošly (plant medián z 7,5 a 5,2). Surový podíl lavic na přepnutí je vysoký (0,65 / 0,56 / 0,56), nula ale stejný (0,65 / 0,55 / 0,57): lavice stojí na místech (začátek slova, za předponou, I218), kde se prstenec mění tak jako tak. Kanonické čtení: any z 0,66 / 1,07 / −1,64, síla 0,44 / 0,78 / 0,19 → slabé (před kanonem `sh`+`y` nerozhodnuto); canon 24 kontrola neprošla (zapisovač vlny 2 tu variantu nevyrobí, plant 0 míst). Pro hrubou sílu: lavice není kotva stavu (na rozdíl od `q`, I235).

**Meze:** napasování `box.wheel` přes `icount_instruction.Fit` (disky 12|34, nit); při přehození se další slovo nehýbe (přiblížení). Nula je konzervativní (vrstvy stránka, třída znaku, znak před a za): efekt nesený jen těmi vrstvami nevidí. Čtení mark bere jeho větu doslova (písař lavici přidá = proti axiomu „písař nic nepřidává“), proto dvě čtení. Přepočteno 28. 10. pod kanonem `sh` = s/r/d/y z `box.sources` (32c3bd06; registrace s otiskem zdrojů 2ad16b87; přepočet 344b63a8). `rs_hook` vedle verdikt nemění. f66r (jeho bloky, ruka 5, 39 lavic) vedle bez verdiktu: mark any z −0,52, mark 24 −0,23.

**Soubory:** `scripts/bench_switch.py`, `data/results/2026-10-27_bench_switch/bench_switch_run.txt`, `tests/test_bench_switch.py`.

### Gramatika tahů na q-řádcích f66r (I242)

RemoteFox 28. 10.: na f66r jsou řádky se třemi a více `q`-slovy, nastavení kola může být známé, protože stojí před řádkem; „napříč tady, kus tohohle a skok nad to“, ne „třikrát tohle a dva zpátky“; `q` = vyber `qokar` (27. 10.). Stav = položka kola; tahy: napříč (nit od středu, nebo pravítko přes střed, jako osa), kus (souvislý běh písmen položky v abecedě kola, bez tahu), skok (±2 položky po prstenci, osa ±1|2); slovo = 1 až 3 kusy, nejvýš 3 tahy; každé `q`-slovo vrací stav na `qokar`. Všechny řetězy vyčíslené přesně. Míra: zisk pravého `qokar` = skóre jednoduchosti na pravém kole minus průměr přes kola s `qokar` prohozeným s 19 slovními položkami prstence 1 dál než 30° (nula a); nula zisku = 20 negativních textů stejného tvaru. 8 q-řádků f66r v jeho čtení (papírové bloky). Registrace `box.control` před pohledem na rukopis.

**Výsledek: slabé.** Gramatika „obojí, skok 2“ (verdikt): zisk +60,3 proti negativům +38,2 ± 11,6, z +1,91, síla 0,17 (z a +1,59; vysvětleno 66 ze 75 slov). Kontrola prošla: plant (latina na 17 písmen, 4 % chyb) z ≥ 3 v 10 z 10, negativ v 1 z 10. Vedle: napříč jen nití z +3,23 (skok 1|2 +3,13), pravítkem +0,51: „napříč = nit“ je kandidát z 6 gramatik bez korekce. Znak u řádku: start z `qokar` u řádků se znakem `y` ztrácí 8 / 10 / 8 bodů (jiné znaky průměr 6,44), `y` jako skok na `qokar` nesedí; start z položek, které čtou jako znak řádku, nepomůže nikde.

**Meze:** jeden list, 75 slov, síla 0,17; skóre nasytí (skoro každé slovo se vysvětlí na libovolném kole), proto jednoduchost; kolo jak je nakreslené (bez otočení disku podle znaku u řádku, což je další krok, TODO T122). Nula b (řádky f66r bez `q`) dává q-řádkům z +3,95 při volném startu, s restartem na každém `q` +1,31: tu převahu nese reset na `qokar`, ne tahy. Výklad tahů „napříč“ (nit / pravítko) a „skok“ (±2) je agentky.

**Soubory:** `scripts/qline_moves.py`, `data/results/2026-10-28_qline_moves/qline_moves_run.txt`; pozorování [f66r ř. 5 a paprsek `qokar`](pozorovani/f66r_radek5_qokar.md).

### Střed kola jako mapa skoků (I243)

Výklad controllera z RemoteFoxových paprsků nápisů středu (TODO T121; RemoteFox 28. 10.: „tak tohle určitě do todo na ověření“): nápis psaný paprskem = pojmenovaný skok, paprsek míří na cíl (`ocfhor okear` → `qokar`, `aralarar` → `sh` prstence 1 na 57°, `arkaldy` → `soeos`, `okeely` → `dkals` / `oty` / `pchchy`). Předpověď: slova začínající jiným cílem se chovají jako slova na `q`. Skupiny podle začátku kanonického čtení (`q`, `sh`, `so`, `dk`, `ot`, `pch`), ruce 1 až 3 (jeho čtení f49v, jinde ZL přes kanon), f66r vedle. Tři části: (1) opakování za sebou proti nulám volné / stránka / stránka a šev; (2) skok: další slovo blíž cíli na kole (`box.wheel`) než nula, plant vlnou 2 s cílem skoku, registrace na skupinu; (3) spouštěč: P(skupina | třída švu předchozího slova).

**Výsledek: text skok nepotvrzuje; `sh` se jako `q` nechová.** Spouštěč: `q` po `-y` 1,58 / 1,68 / 1,77×, `sh` po `-y` 0,70 / 0,54 / 0,65×, lifty `sh` proti `q` přes třídy švu r −0,52 / −0,48 / −0,30 (opačný profil). Opakování: totéž q-slovo za sebou proti volné nule 4,3 / 2,7 / 3,4×, proti stránce 0,40 / 1,19 / 1,51×, proti stránce a švu 0,35 / 1,16 / 1,19×: většinu nese stránka a šev. `sh` nad stránkou neopakuje (0,68 / 0,49 / 0,57×). Skok: `q` z 0,64 / 0,31 / −0,05 (síla 0,04 / 0,13 / 0,09), `sh` −0,40 / −1,46 / −3,06, obojí slabé při prošlé kontrole (plant medián z 4,2 / 4,4); `so`, `dk`, `ot`, `pch` pod rozlišením (plant neprošel). `q` zůstává kotvou výběru kusu (I235, I238), ne posunem stavu pro další slovo.

**Meze:** síla skoku pod 0,15, „slabé“, ne „ne“; `dk` má 5 / 6 / 6 slov, `so` 116 / 123 / 49; skupiny `so` a `dk` rozšířené na první dvě jednotky cíle (agentka). Části 1 a 3 popisné (nula, bez plantu). Výklad paprsků jako skoků je controllera, ne RemoteFoxe.

**Soubory:** `scripts/jump_map.py`, `data/results/2026-10-28_jump_map/jump_map_run.txt`.

### Otočení disku podle znaku u řádku f66r (I245)

RemoteFox 28. 10. (TODO T122): „u jiných řádků to možná nevychází, protože jiný písmeno před řádkem otočí kolo jinak“. Gramatika nit + skok 2 z `qline_moves` (I242), vnitřní disk otočený o δ · 360/68 (δ 0 až 67; rozvržení 12|34 hlavní, 1|234 a 123|4 vedle), matice skóre řádek × δ pro 32 řádků f66r v jeho čtení (papírové bloky). Verdikt: δ předpovězené místem znaku na řadě (δ = ±(místo − místo `y`) + 17k, 8 modelů) proti znakům permutovaným mezi řádky, týž kód; vedle konzistence „stejný znak → stejné δ“ bez modelu a kola s `qokar` jinde. Registrace `box.control` před měřením; konzistence jako verdikt neprošla sondou plantů (síla), proto model polohy.

**Výsledek: slabé, v praxi ne.** f66r 12|34 z −0,23 (síla 0,05), 1|234 +0,09, 123|4 +1,44. Kontrola prošla: plant (latina, mapa znak → δ, 4 % lokálních chyb) z ≥ 3 v 10 z 10 (medián 5,58), negativ (δ znovu na každý řádek) v 0 z 10. Čtyři řádky se znakem `y` nemají společné otočení (nejlepší δ 49 / 64 / 58 / 0); ř. 5 (f66r.54) sedí nejlíp při δ 64 = −21°, to je artefakt skórování (`oteeody` pod `qokar`). RemoteFox 29. 10. k tomu: „čtyři řádky se znakem y chtějí čtyři různá otočení; tohle jsou data … velmi zajímavý je, co jsou ty slova na 66 před těma znakama“ → slovo sloupce jako nastavení bloku: řádky s `y` leží ve čtyřech blocích (`qor`, `rary`, `salf`, `fary`); nejlepší δ řádků téhož bloku jsou si blíž než při blocích rozdaných jen náznakem (průměrná vzdálenost 10,9 proti 12,8 ± 2,0 místa, z −0,95 až −0,98 podle losu nuly; dopočet z tabulky po řádcích, ne registrované měření).

**Meze:** jedna stránka, 32 řádků, 287 slov; otáčen jen vnitřní disk (RemoteFox 29. 10.: „pořád je možný, že jeden nastavuje řádek a druhej stránku“; na f66r je stránková část konstantní); míra je stažená k δ 60 až 67 (`oteeody` pod `qokar`), blokový test chce míru bez toho artefaktu; mapa „stejný znak → stejné δ“ bez modelu na jedné stránce sílu nemá.

**Soubory:** `scripts/line_sign_turn.py`, `data/results/2026-10-28_line_sign_turn/line_sign_turn_run.txt`, `tests/test_line_sign_turn.py`; pozorování [f66r ř. 5 a paprsek `qokar`](pozorovani/f66r_radek5_qokar.md).

### Je mezera daná okolními znaky?
**Výsledek:** **platí.** Přesnost 94–96 %; texty medián 58 %, víc než Voynich B jen čínština v pinyinu (88–89 %) a kastilské tabulky (83 %). [V literatuře známé](docs/reserse/literatura_2026-10-01.md#5-predictability-of-spaces-from-surrounding-glyphs).
**Soubory:** `scripts/archive/analysis/space_info.py`, `data/results/2026-10-01_space_info/space_info.tsv`, FAKTA E11

### Je vysoký znak skutečný oddělovač slov?
**Výsledek:** **platí** (není). Zisk kusu B 0,000, A 0,001; řez před `ch` nebo `d` vyjde stejně.
**Soubory:** `scripts/archive/analysis/gallows_split.py`, `data/results/2026-10-01_gallows_split/gallows_split.tsv`, FAKTA I9

### Gallows jako hranice slabik: vyjde po rozdělení jazyk?
**Výsledek:** **staženo.** Okcitánština 14,1 % zásahů, kontrola se zamíchanými slovy 14,2 %; tři častá slova dělala 47 % zásahů.
**Soubory:** `scripts/archive/analysis/split_gallows.py`, `docs/archiv/log_08.md`

### Mezery srovnané podle okolních znaků
**Výsledek:** **platí.** Změní se 3,4 % (A) a 2,8 % (B) mezer; opakované trojice B stoupnou z 35,9 na 64,2 z tisíce.
**Soubory:** `scripts/archive/analysis/agent_tests.py`, `docs/archiv/log_08.md`

## 5. Řádek, odstavec, stránka

### Je řádek zalomená próza?
**Výsledek:** **platí** (není). Uvnitř / přes konec řádku: B 247 / 5 mbit, A 138 / 4; zalomená italština 67 / 44.
**Soubory:** `scripts/lines.py`, FAKTA E1

### Je řádek verš?
**Výsledek:** **platí** (není). Rým 1,06–1,21 (Dalimil 3,5–6,3); poslední řádek odstavce je kratší (0,56–0,71).
**Soubory:** `scripts/lines.py`, FAKTA E6

### Vyplňují řádky šířku stránky?
**Výsledek:** **platí.** 61,2 ± 6,4 glyfu (kolísání 0,10); úsek věty na řádek 0,61.
**Meze:** Zda je řádek samostatný obsah, test nerozhodl.
**Soubory:** `scripts/archive/analysis/line_shape.py`, FAKTA E2

### Má první slovo řádku znak navíc?
**Výsledek:** **platí.** `y s d p` jsou na začátku řádku 2,2–7× častější; po odříznutí je to běžné slovo v 88–96 %. Hypotéza „`y-/s-/d-` je jiné `qo-`“ neprošla.
**Soubory:** `scripts/archive/analysis/line_start.py`, FAKTA E3

### Podle čeho se vybírá písmeno navíc?
**Výsledek:** **platí.** Před `t` je to `y` v 93 %, před `k` `y` 75 %, před `l` `o` 84 %, před `a` `s` 50 %; řádek nad ním nejvýš 0,09 bitu.
**Soubory:** `scripts/archive/analysis/extra_letter.py`, FAKTA E14

### `-am` a `g` na konci řádku
**Výsledek:** **platí.** Slova na `-m` na konci řádku A 11 %, B 20 %; uprostřed 1,8 a 0,6 %. Publikováno.
**Soubory:** `docs/archiv/log_08.md`, FAKTA E4

### Značí zdobné `p/f` začátek odstavce?
**Výsledek:** **platí.** První slova odstavce na `p/f`: recepty 59 %, herbář 43 %, jiné řádky 1 %.
**Soubory:** `scripts/archive/analysis/recipes.py`, FAKTA E5

### Začínají recepty formulí nebo číslem?
**Výsledek:** **platí** (ne). První slovo je ze 77 % různé, pět nejčastějších pokryje 10 %.
**Soubory:** `scripts/archive/analysis/recipes.py`, FAKTA E10

### Mají recepty závěrečnou formuli?
**Výsledek:** **platí** (ne). Pět nejčastějších posledních slov pokryje 13 % (všechna slova 12 %).
**Soubory:** `docs/archiv/log_08.md`, FAKTA E10

### Formule v herbáři
**Výsledek:** **platí** (chybí). Voynich 4 z 95 stránek; Macer 37 ze 107, Crescenzi 23 ze 130.
**Soubory:** `docs/archiv/log_08.md`, FAKTA E10

### Je první slovo stránky herbáře jméno rostliny?
**Výsledek:** **platí** (není). První slovo se opakuje 1,8× (druhé 2,9×); `pchor` stojí nad třemi různými rostlinami (f19r, f21r, f52v).
**Soubory:** `docs/archiv/log_08.md`, FAKTA E9, I16

### Je první slovo odstavce nadpis?
**Výsledek:** **platí** (není). Jedinečnost (44–52 %) dělá přilepená gallows; pod ní je slovo, které se jinde vyskytuje v 61–78 %.

**Soubory:** `docs/archiv/log_08.md`

### Text zapsaný do tabulky a čtený po sloupcích
**Výsledek:** **platí** (není). Voynich B vedle 178, pod sebou 20 mbit; transponovaná latina 8 a 166.
**Soubory:** `scripts/archive/analysis/transposition.py`, FAKTA E8

### Přeházená slova uvnitř řádku
**Výsledek:** **platí** (nejsou) pro sousedy: B 146 / 45 / 33 mbit, poměr 0,31 jako jazyky; přeházené jazyky 0,75–1,02. Se švem odečteným závěr neplatí (F25, [zápis](#je-poradi-slov-v-radku-necim-vic-nez-svem)).
**Soubory:** `docs/archiv/log_08.md`, FAKTA E7

### Čte se text pod sebou nebo šikmo?
**Výsledek:** **platí** (nečte). Voynich −0,010 až 0,008; texty po sloupcích medián 0,186.
**Soubory:** `scripts/archive/analysis/grid_order.py`, FAKTA E15, N17

### První písmena řádků: abeceda nebo číslování?
**Výsledek:** **platí.** Abeceda ani číslování to není; stejný znak pod sebou A 5,5 % (zamíchané 14,2 %), po `o` chodí `q` 2,1×.
**Soubory:** `scripts/archive/analysis/line_initials.py`, FAKTA E12, E13

### Akrostich: zpráva v prvních znacích řádků
**Výsledek:** **slabé.** Sloupec má fakticky 8 znaků; zprávu se slitými písmeny test zachytí jen u 70 % jazyků (A) a 85 % (B). Dvě dřívější „uzavření“ **staženo**.
**Soubory:** `scripts/archive/analysis/acrostic.py`, `scripts/archive/analysis/acrostic_order2.py`, `scripts/archive/acrostic_solve.py`, FAKTA E16, N14

### Kolo na f57v a sloupce značek na f49v a f66r (přestěhováno)
Zápisy (k 8. 10. jich je 64) jsou od 5. 10. 2026 v `remotefox_analyza_kola_pokusy.md`; tady byl jen seznam odkazů, ten je v tomto souboru vynechán.

### Je řádek záznam s políčky?
**Výsledek:** **platí** (není). 20,5 ± 2,3 mbit (hvězdy), 17,1 (herbář A), 6,5 (lázně).
**Soubory:** `scripts/archive/analysis/line_fields.py`, FAKTA F15

### Opisoval písař z řádku nad sebou?
**Výsledek:** **platí** (nepotvrzeno). Bez krajních pozic B +0,004, jazyky +0,023.
**Soubory:** `docs/archiv/log_08.md`

### Proud písmen v jednom rysu slova nebo po řádcích
**Výsledek:** **platí** (nenese). Zisk rysu nejvýš 0,05 bitu.
**Soubory:** `docs/archiv/log_08.md`, FAKTA F9

### Je řádek přeskládaný pytel termínů?
**Výsledek:** **otevřené.** B 0,786, generátor 0,787; test nerozhodl.
**Soubory:** `docs/archiv/log_08.md`

### Skáče slovník na hranici odstavce?
**Výsledek:** **slabé.** Metoda nerozlišuje: generátor má skok stejný jako Voynich B.
**Soubory:** `scripts/archive/analysis/paragraph_step.py`

### Paralelní místa: vrací se úsek se změnou?
**Výsledek:** **slabé.** Silných míst 32 proti 7 u zamíchaných, nejdelší shodný běh tři slova; kalibrace chybí.
**Soubory:** `scripts/archive/analysis/parallels.py`, `docs/gramatika/PARALELY.md`

### Pravidla polohy, která viděli čtenáři
**Výsledek:** **zčásti platí.** Drží: před `q` žádná řádková značka; `dy` a holé `aiin` neotvírají řádek; druhý řádek odstavce na `d`. Nedrží: `s` jako spojka, `daiin shey` jako formule, dlouhé odstavce jako slepená hesla.
**Soubory:** `scripts/archive/analysis/todo_rules.py`, FAKTA P21–P32

### Je počet čárek v `ain`/`aiin` zvyk písaře, nebo archu?
**Výsledek:** **nerozhodnuto, ale zvyk písaře to není.** U rukou 2 a 3 podíl kolísá mezi archy (lázně 27–69 %), u ruky 1 ne; jednotkou je arch.
**Soubory:** `scripts/archive/analysis/todo_rules.py`, FAKTA P29

### Jdou začátky řádků pod sebou po kruhu? (T6)
**Výsledek:** **kruh se nepotvrdil, pouhé vyhýbání ale nestačí.** Krok po kruhu +0,100 (A) a +0,064 (B), zamíchání nejvíc +0,076 a +0,051; stejný krok dají náhodné obliby dvojic bez kruhu (+0,097 a +0,087).
**Soubory:** `scripts/archive/analysis/todo_mechanism.py t6`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, FAKTA E21

### Jdou znaky navíc před řádky pod sebou v pevném pořadí?
**Výsledek:** **řada to není.** Znak navíc se neřídí znakem o řádek výš; stejný znak pod sebou 29 % (zamíchané stejně). Zčásti jde za slovem, před kterým stojí (0,447 bitu proti 0,039 zamíchaných), zbývá kolem 1,6 bitu z 2,16 nevysvětleno.
**Soubory:** `scripts/archive/analysis/marks_order.py`, `data/results/2026-10-04_marks_order/marks_order_run.txt`, FAKTA A23

### Dva klíče naráz: znamená znak řádku něco uvnitř své stránky?
**Výsledek:** **klíč „znak × stránka“ v textu není, aspoň ne takový, který by měnil četnosti.** Znak navíc na stránce −0,6 / +1,4 / +1,1 odchylky; zasazený klíč u pětiny slov by dal +10,7 a víc.
**Meze:** Klíč, který by měnil význam a četnosti nechal, test nevidí.
**Soubory:** `scripts/archive/analysis/marks_page.py`, `data/results/2026-10-04_marks_page/marks_page_run.txt`, FAKTA A24

### Čím řádek začíná: slovem se začátkem, nebo holým?
**Výsledek:** **dělá se to u většiny řádků.** Řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů, slovo uvnitř řádku v 60 % (první slovo řádku se začátkem 75 %, uvnitř 51 %); u všech tří rukou stejně (75, 74, 77 %).
**Soubory:** `scripts/archive/analysis/line_start.py`, `data/results/2026-10-04_line_start/line_start_run.txt`, FAKTA A25

### Co říká místo slova v řádku o slově?
**Výsledek:** **zvláštní jsou okraje řádku, vnitřek skoro ne.** Místo říká o jádru 0,067 / 0,067 / 0,089 bitu (ruce 1 / 2 / 3), bez prvního a posledního slova 0,016 / 0,008 / 0,023; poslední slovo je psané jednou v 16,1 / 11,4 / 18,9 %.
**Soubory:** `scripts/archive/analysis/line_unit.py place`, `data/results/2026-10-05_line_unit/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA A26, A27

### Dělá se na konci řádku se slovem něco jako na začátku?
**Výsledek:** Na konci řádku stojí víc slov s určitými konci (`am`, `m`, `ry`, `ly`; označený konec má 30,8 % posledních a 8,6 % předposledních slov); že se tam znak přidává nebo zaměňuje, je čtení, které test neprokázal. Zkrácení vidět není, přebytek slov psaných jednou nezmizí.
**Soubory:** `scripts/archive/analysis/line_unit.py end`, `data/results/2026-10-05_line_unit/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA A28, A29

### Je signál testu mřížky po řezu něco víc než místo slova v řádku?
**Výsledek:** **signál je místo slova v řádku. Vyloučení mřížky tím ale nezesílilo.** Proti zamíchané stránce až +11,8, proti nule držící místo −0,3 až +5,3, s posledním slovem −1,2 až +1,0.
**Meze:** Kontrola je slabá, vidí jen mřížku přes všechny bloky.
**Soubory:** `scripts/archive/analysis/line_unit.py grille`, `data/results/2026-10-05_line_unit/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA E23

### Začíná písař za kresbou znovu jako na začátku řádku?
**Výsledek:** **první slovo za kresbou začíná na `d`, `y`, `s` skoro tak často jako první slovo řádku (42 proti 48 %, uvnitř týchž řádků 16 %).** Zvláštnost začátku nepatří jen levému okraji stránky; opraveno po recenzi z 6. 10.; jev sedí jen na prvním slově.
**Soubory:** `scripts/archive/analysis/drawing_restart.py`, `data/results/2026-10-05_drawing_restart/drawing_restart_run.txt`, FAKTA A35

### Přidává se na konci řádku znak, nebo tam stojí jiná slova?
**Výsledek:** **součet rodiny na konci řádku sedí, ale záměnu `m` za `r` nebo `l` to nedokazuje** (opraveno týž den, viz [další zápis](#stoji-m-na-konci-radku-opravdu-misto-r-nebo-l-po-kmenech)). Rodina 270 proti 275 uvnitř; tvar na `-m` 114 proti 6.
**Soubory:** `scripts/archive/analysis/line_end_shift.py`, `data/results/2026-10-05_line_end_shift/line_end_shift_run.txt`, FAKTA A30

### Stojí `m` na konci řádku opravdu místo `r` nebo `l`? (po kmenech)
**Výsledek:** **rovnováha 270 proti 275 je součet dvou opačných posunů. Záměna z počtů neplyne a vyloučená není; u `y` vychází totéž.** Po kmenech chí kvadrát 401 (zamíchaný text 48 ± 12); uhodnout `r`, nebo `l`: 58 až 60 % proti 56 %.
**Soubory:** `scripts/archive/analysis/line_end_m.py`, `scripts/archive/analysis/line_end_y.py`, `scripts/archive/analysis/line_end_hand1.py`, `scripts/archive/analysis/line_unit.py end`, `data/results/2026-10-05_line_end_m/line_end_m_run.txt`, `data/results/2026-10-05_line_end_y/line_end_y_run.txt`, `data/results/2026-10-05_line_end_hand1/line_end_hand1_run.txt`, `data/results/2026-10-05_line_unit_end/line_unit_end_run.txt`, `docs/pozorovani/konec_radku_m.md`, FAKTA A30 až A33

## 6. Pořadí slov

### Otisk jazyka přes graf „co za čím následuje“
**Výsledek:** **slabé.** Mezi různými jazyky je metoda slepá (rozdíl ±0,02 u všech 24 jazyků), porovnání půlek kolísá o 10–20 bodů.
**Soubory:** `scripts/markov_match.py`, `scripts/archive/analysis/hop_match.py`, `scripts/archive/analysis/cross_match.py`, `scripts/period_battery.py`, FAKTA K

### Dosazení: co kdyby slova Voynichu byla slova jazyka X?
**Výsledek:** **platí.** Skutečný text +0,60 až +1,42, přeložená čeština −0,64 až −0,73, Voynich −0,86 až −1,03, zamíchaný Voynich −1,00 až −1,13.
**Soubory:** `scripts/substitute.py`

### Vysvětlí nízkou shodu půlek jazyk s příponami?
**Výsledek:** **platí** (nevysvětlí). Finština 74 %, baskičtina 59 %, maďarština 52 %, čeština 52 %, Voynich B 30 %.
**Soubory:** `scripts/archive/analysis/agglutinative.py`

### Pomáhá předchozí slovo hádat další? (zisk slova)
**Výsledek:** **platí.** Zisk slova B 0,005, A 0,003 bitu; 503 textů nejméně 0,020, medián 0,25. [Jádro je publikované](docs/reserse/word_order_literature.md).
**Soubory:** `scripts/lm_gain.py`, `scripts/archive/analysis/lm_scan.py`, `data/lm_scan.tsv`, `docs/pozorovani/poradi_slov.md`, FAKTA F1, F2

### Co nulový zisk slova nevylučuje
**Výsledek:** **platí.** Šifra „písmeno na slovo“ 0,011, generátor Timm–Schinner 0,000; nulový zisk neříká „nesmysl“, jen že slovo Voynichu není slovo otevřeného textu.
**Soubory:** `scripts/archive/analysis/class_search.py`, `scripts/lm_gain.py`, FAKTA F3

### Kolik vazby sousedů je slovní a kolik hraniční?
**Výsledek:** **platí.** B: hraniční část 245 z 249 mbit; slovní 14–21 mbit, texty 43–376.
**Soubory:** `scripts/archive/analysis/lexical_share.py`, FAKTA F4

### Chybějí Voynichu funkční slova?
**Výsledek:** **platí** (nechybějí). Deset nejčastějších slov pokryje 20–23 %; bez funkčních slov by to bylo 4–7 %.
**Soubory:** `scripts/lm_gain.py`, `scripts/archive/analysis/word_typology.py`, FAKTA C4

### Opakované dvojice slov
**Výsledek:** **platí.** Voynich 1,24–1,28×, všechny skutečné texty 1,49–4,59×.
**Soubory:** `docs/archiv/log_08.md`, FAKTA F5

### Lokální opakování: text, nebo opisování?
**Výsledek:** **platí** po opravě. Voynich 1,9–3,2×, jednotlivé texty 1,5–3,7×, opisovací generátor 11–16×.
**Soubory:** `docs/archiv/log_08.md`, FAKTA F7, N9

### Je totéž slovo zapsané pokaždé jinak?
**Výsledek:** **platí** (nepotvrzeno). Po sloučení obměn opakované dvojice klesnou (B 1,24 → 1,09).
**Soubory:** `docs/archiv/log_08.md`

### Schovávají se funkční slova v předponách?
**Výsledek:** **platí** (neschovávají). Po přilepení stoupnou opakované dvojice na 3,9–18.
**Soubory:** `docs/archiv/log_08.md`

### Opakování slova ob jedno (ABA)
**Výsledek:** **platí.** ABA: B 2,6×, A 1,9×; jazyky 0,5–1,15; Timm–Schinner 49×.
**Soubory:** `scripts/archive/facts.py`, FAKTA F6, F8

### Zbytková vazba sousedů bez slučování
**Výsledek:** **otevřené.** B má asi 0,09 bitu, které held-out model nevidí; stejně vypadá simulovaná šifra.
**Soubory:** `docs/archiv/log_08.md`

### Sahá syntax tříd slov za souseda?
**Výsledek:** **slabé.** Přebytek B 28, A 13 mbit; jazyky 12–51.
**Soubory:** `scripts/archive/analysis/order_null.py`, FAKTA F10

### Slovosled: hledí častá slova dopředu, nebo dozadu?
**Výsledek:** **staženo.** Že B má nerománský slovosled (0,48 proti 0,54–0,63), míra na jádrech nerozlišuje.
**Soubory:** `docs/archiv/log_08.md`, FAKTA N4, K

### Slabika s nástupem a kodou na okrajích slova
**Výsledek:** **platí** (není). Slabikové proudy textů mají zisk tříd 0,95–1,06 bitu, Voynich 0,10 a 0,04.
**Soubory:** `docs/archiv/log_08.md`

### Smysluplná slova, pořadí v řádku zamíchané
**Výsledek:** **slabé.** Voynich kolem nuly ± 20 mbit; oslabeno, ne vyloučeno.
**Soubory:** `docs/archiv/log_08.md`, `HYPOTHESES.md`

### Většina slov jsou nuly, obsah je jen v označených slovech
**Výsledek:** **slabé.** Žádný proud nenese jazykový sled (zisk nejvýš 0,004).
**Soubory:** `scripts/archive/analysis/line_key.py`, `docs/archiv/log_08.md`

### Mají skutečné seznamy a tabulky návaznost slov?
**Výsledek:** **platí** (mají). *Alphita* 0,15, astronomické tabulky 0,31–0,60, pozemková kniha 0,43.
**Soubory:** `scripts/archive/analysis/lm_scan.py`, FAKTA F11

### Víc náhodných zápisů téhož slova
**Výsledek:** **platí** (nevyrobí). Do okna 8,4–9,6 bitu na slovo a zisku do 0,025 se netrefí žádný text při 1, 4, 8, 16 zápisech.
**Soubory:** `scripts/archive/analysis/homophone_scan.py`, `data/results/2026-10-01_homophone_scan/homophone_scan.tsv`, FAKTA F12

### Je obsah jen ve vzácných slovech?
**Výsledek:** **platí** (není). Po vyhození 50 a 200 nejčastějších slov zisk 0,000 a 0,000; opakované dvojice 1,8–1,9× a 1,2–1,5×.
**Soubory:** `scripts/archive/analysis/rare_stream.py`, `data/results/2026-10-01_rare_stream/rare_stream.tsv`, FAKTA F13

### Má pořadí slov směr?
**Výsledek:** **platí.** Asymetrie B 0,176, A 0,138; 503 textů nejméně 0,37, medián 0,59.
**Soubory:** `scripts/archive/analysis/order_asymmetry.py`, `data/results/2026-10-01_order_asymmetry/order_asymmetry.tsv`, FAKTA F14

### Přeskakování slov: je vazba ob jedno nebo dál?
**Výsledek:** **platí.** Ruce 1–3: 0,021–0,047 na vzdálenosti 1, na vzdálenosti 2 už 0,001–0,004; texty medián 0,201 / 0,070 / 0,030.
**Soubory:** `scripts/archive/analysis/word_distance.py`, FAKTA F16, N17

### Je pořadí rozbité pevným pravidlem na dálku?
**Výsledek:** **platí** (není). Žádný hrot, nejvýš 0,004.
**Soubory:** `scripts/archive/analysis/agent_tests.py`

### Která část slova říká něco které části dalšího slova?
**Výsledek:** **platí.** Jediná vazba vede z koncovky do začátku hned dalšího slova (0,03–0,11); na vzdálenostech 2–4 je všech 81 políček v šumu.
**Soubory:** `scripts/archive/analysis/part_attention.py`, FAKTA F17, G10, N17

### Opakované řady tří až šesti slov
**Výsledek:** **platí** jen pro ruce 1 a 3. Čtveřic z tisíce: syrový přepis 0,0–0,8, texty 5 % 13,8; ruka 2 po srovnání 29,3, tedy v rozsahu textů. „V textu chybějí“ **staženo**.
**Soubory:** `scripts/archive/analysis/repeats.py`, `scripts/archive/analysis/order_beyond_seam.py`, FAKTA F18, N13

### Kolik pořadí zbývá nad rámec švu?
**Výsledek:** **platí.** Zisk nad šev 0,021 / 0,042 / 0,023 (ruce 1–3); texty nejméně 0,031, medián 0,111.
**Soubory:** `scripts/archive/analysis/order_beyond_seam.py`

### Ozvěna: vrací se stejné jádro?
**Výsledek:** **platí.** Jediná vazba mezi jádry je opakování téhož jádra do tří čtyř slov (`kch` po `kch` 2,3–3,2×, `pch` po `pch` 4–5×).
**Soubory:** `scripts/archive/analysis/core_order.py`, `PROPERTIES.md`

### Hledání skrytých tříd slov
**Výsledek:** **slabé.** Zasazenou zprávu metoda nenajde ani při plné hustotě.
**Soubory:** `scripts/archive/analysis/hidden_class.py`

### Slovník stránek: pomalý drift, nebo obsah?
**Výsledek:** **platí.** Na vzdálenost 1/2/3/9/33 stránek 0,122 / 0,099 / 0,096 / 0,097 / 0,087; žádný drift.
**Soubory:** `docs/archiv/log_08.md`, FAKTA H10

### Kolik paralelních míst mají skutečné texty a text bez obsahu?
**Výsledek:** **platí.** Skutečné texty mají typicky dvacetkrát víc míst než jejich zamíchání (rukopis 1,6×) a opakují doslova (85–97 % shodných slov, rukopis 53 %); generátor bez obsahu má paralel stejně jako rukopis.
**Soubory:** `scripts/archive/analysis/todo_parallels.py`, `scripts/archive/analysis/parallels.py`, `docs/gramatika/PARALELY.md`, FAKTA F21

### Existuje skutečný text se shluky jako rukopis a bez návaznosti slov?
**Výsledek:** **neplatí** (takový text v korpusu není). Nejbližší text má zisk patnáctkrát až dvacetkrát vyšší než rukopis.
**Soubory:** `scripts/archive/analysis/todo_anchors.py bursts`, FAKTA P40

### Opakované řady slov ruky 2: co to je
**Výsledek:** **platí, že je jich víc.** Čtveřic 29 z tisíce proti 18 ze švu a 3–4 z generátoru, na dolním okraji skutečných textů; návraty několika slov, ne formule.
**Soubory:** `scripts/archive/analysis/todo_anchors.py runs`, `data/results/2026-10-02_todo_anchors/todo_anchors.tsv`, FAKTA P41

## 7. Koncovky

### Shodují se koncovky sousedních slov?
**Výsledek:** **platí** (neshodují). B 1,04, A 1,10–1,14; románské a slovanské jazyky 1,36–1,71, germánské 1,10–1,17.
**Soubory:** `scripts/endings.py`, FAKTA G1

### Zúžení jazyků podle shody koncovek
**Výsledek:** **staženo.** Podmínka neplatí: slovo není slovo jazyka (FAKTA N2).

### Odkud bere koncovka informaci?
**Výsledek:** **slabé.** Kontrola s náhodnými koncovkami (0,54) padne mezi jazyky (0,34–0,67), test nic nerozliší.
**Soubory:** `scripts/archive/analysis/ending_source.py`

### Řídí předchozí slovo koncovku dalšího?
**Výsledek:** **platí** (neřídí). Voynich 0,6 % nejistoty konce; jazyky 0,8–14 %.
**Soubory:** `scripts/archive/analysis/ending_government.py`, FAKTA G2

### Krátká slova přilepená dopředu (hebrejský pravopis)
**Výsledek:** **platí** (nepomáhá). Vzdálenost otisku od Voynichu se zhorší (italština 0,334 → 0,392 až 0,487).
**Soubory:** `scripts/archive/analysis/glued.py`

### Nese koncovka něco o druhu slova?
**Výsledek:** **platí.** Koncovka nese 2,24 z 8,9 bitu slova; podobnost okolí při stejné koncovce 1,29× (italština 1,33×); sousedy se neřídí.
**Soubory:** FAKTA G3

### Profil konců slov: chybí `-s` a `-t`
**Výsledek:** **platí** jako popis. B: `y` 45 %, `n` 17, `l` 14, `r` 14; žádný skutečný text tu kombinaci nemá. Výklad „italorománština“ je **staženo**.
**Soubory:** `scripts/archive/analysis/candidate_check.py`, FAKTA G4

### Jsou konce `n/l/r` odpadlé samohlásky severoitalského nářečí?
**Výsledek:** **staženo.** Žádný text nemá kolem 50 % souhláskových konců jen na `n/l/r` bez `-s/-t`; janovština jen 26 %.
**Soubory:** `scripts/archive/analysis/candidate_check.py`, `data/period/MANIFEST_apocope.md`, FAKTA N3

### Kdy zmizí shoda koncovek? (simulace severoitalského zápisu)
**Výsledek:** **staženo** jako doklad jazyka. Shoda vyjde 0,98–1,02 (Voynich 1,04), u jazyků s `-s` 1,21–1,23; stálo na hypotéze „slovo = slovo jazyka“.

### Platí zkracování častých slov? (Zipf)
**Výsledek:** **platí.** Na slovech ne: top 20 / průměr B 0,96, A 0,70 (jazyky 0,44–0,67); na jádrech ano, korelace −0,39.
**Soubory:** FAKTA C5, C6

### Typologie koncovek: kolik je konců a kolik jich bere jeden kmen
**Výsledek:** **platí.** Konců na 90 % slov 11–24; do rozsahu se dostane jen čínština v pinyinu (19–21). Konců na kmen A 3,03, hvězdy 2,47, lázně 1,95; texty nejvýš 2,39.
**Soubory:** `scripts/archive/analysis/ending_typology.py`, FAKTA G5, G6

### Mění se koncovky s místem v textu? („počasí“)
**Výsledek:** **slabé.** 91–143 mbit; texty medián 62, maximum 280. Voynich je nahoře mezi heslovitými texty, ne mimo. Tvrzení „1,5–4× víc než v herbářích“ **staženo**.
**Soubory:** `scripts/archive/analysis/burst_scan.py`, `data/burst_scan.tsv`, FAKTA G7, N7

### Jak volná je koncovka při známém zbytku slova?
**Výsledek:** **platí.** Voynich 23–33 %; texty medián 8,5 %, nejvíc 22 %; římské číslice 49 %.
**Soubory:** `scripts/archive/analysis/ending_typology.py`, FAKTA G8

### Je zpráva v proudu koncovek?
**Výsledek:** **platí** (není). Asi 0,03 bitu nad zamíchaný řádek; místo v koncovce je (3,4–3,7 bitu na slovo), ale nemá pořadí.
**Soubory:** `scripts/archive/analysis/ending_channel.py`, FAKTA G9

### Drží si kmen svou koncovku a začátek na jiném archu?
**Výsledek:** **platí** po opravě. Konec 0,28 / 0,35 / 0,34 (ruce 1–3), začátek 0,32 / 0,51 / 0,50; texty 5 % 0,48 a 0,68. Dřívější „3× proti 7×“ **staženo**.
**Soubory:** `scripts/archive/analysis/ending_fidelity.py`, FAKTA G12, N15

### Mají koncovky třídy? (T4)
**Výsledek:** **skok, který čeká M2, nepřišel; slabé třídy jsou.** Plné koncovky se 4 třídami: 0,47 / 0,34 / 0,40 (ruce 1–3) proti 0,30 / 0,23 / 0,23 bez slučování; `gen_e` 0,29; skutečné texty 5 % 0,65. Společné skupiny jsou koncovky se stejným začátkem.
**Meze:** kontrola na zkratce se známými třídami nevyšla.
**Soubory:** `scripts/archive/analysis/todo_mechanism.py t4`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, FAKTA oddíl L

## 8. Slovník

### Kolik informace nese slovo?
**Výsledek:** **platí.** B 8,91, A 9,11 bitu (jazyky 8,3–11,3); pravidlo „který znak po kterém“ slovo skoro popíše (poměr 1,14–1,17; jazyky 1,6–2,0). „Slovo nese polovinu informace“ **staženo**.
**Soubory:** `scripts/archive/facts.py`, FAKTA C1, A5, N1

### Je slovo slabika?
**Výsledek:** **platí** (není). Jednorázových slov 0,66 (slabiky 0,33); typů na token 0,19 (slabiky 0,08).
**Soubory:** `scripts/forward.py`, FAKTA C2

### Proč je tolik jednorázových slov?
**Výsledek:** **platí.** Jsou delší (6,0 proti 4,9 glyfu) a méně pravděpodobná; krátké jsou zčásti šum přepisu.
**Soubory:** `scripts/archive/gen_a.py`, FAKTA C7

### Je slovník otevřený? (šifra „písmeno → slovo z tabulky“)
**Výsledek:** **platí.** Heapsův exponent A 0,69, B 0,65 (jazyky 0,75–0,84), tabulková šifra 0,24; šifra s konečnými tabulkami vyloučena.
**Soubory:** FAKTA C3

### Kolik textu pokryje deset nejčastějších slov?
**Výsledek:** **platí.** 20–23 %; italština 0,20, kastilština 0,24, latina 0,16.
**Soubory:** `scripts/archive/analysis/word_typology.py`, FAKTA C4

### Je text moc, nebo málo náhodný? (lidé píšící nesmysly)
**Výsledek:** **platí.** Bohatost slovníku v oknech: Voynich 0,57–0,72, texty 0,57–0,82, lidé 0,47–0,98.
**Soubory:** `scripts/archive/analysis/human_randomness.py`, FAKTA C9

### Jsou mezi častými slovy rovnoměrně rozložené značky? (T2)
**Výsledek:** **předpověď M2 se nepotvrdila, test ale nerozhodl.** Značek: ruka 1 žádná, ruka 2 žádná, ruka 3 pět (`chedy`, `ol`, `chckhy`, `air`, `okair`). Vložená pevná slova test najde ve 26 případech ze 40, na zkratce M2 označí jen 3 z 55 a 3 z 59.
**Soubory:** `scripts/archive/analysis/todo_mechanism.py t2`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, FAKTA oddíl L

### Je slovo slabika, když se slitá slova rozdělí?
**Výsledek:** **slabika to není, ale z jiného důvodu než dřív.** Velikostí slovníku (995 / 834 různých v 10 000 proti 545–1 362 u slabik) rozdělený rukopis mezi slabiky patří; nepatří tam otevřeností (62 / 55 % jednou proti 26–47 %; růst 1,72 / 1,58krát proti nejvýš 1,47) ani pořadím (opakované dvojice 1,13 / 1,15krát proti nejméně 1,57).
**Meze:** část slov psaných jednou jsou zbylá slití a šum (A20); dělení je hrubé.
**Soubory:** `scripts/archive/analysis/syllable_units.py`, `data/results/2026-10-04_syllable_units/syllable_units_run.txt`, FAKTA C10

## 9. A a B, písaři, arch

### Jsou A a B dva jazyky?
**Výsledek:** **platí** (jeden slovník [ve dvou podobách](MANUSCRIPT.md#two-forms-of-the-text-a-and-b)). Vzdálenost A–B 2,00 je menší než kolísání uvnitř A (2,66); jádra si drží preference koncovek (korelace 0,84–0,92).
**Soubory:** `scripts/archive/analysis/word_typology.py`, FAKTA H1, H2

### Shlukují se častá slova?
**Výsledek:** **platí.** 1,46–1,72; texty 1,05–1,80. Padla šifra „písmeno na slovo“ s pevným klíčem (0,9–1,0).
**Soubory:** `scripts/archive/analysis/dispersion.py`, `scripts/burst.py`, FAKTA H3

### Co se shlukuje: slova, nebo rodiny tvarů?
**Výsledek:** **platí.** „Společníci“ mají stejný konec v 91 % (náhodné dvojice 26 %); 11 společníků proti 1 rivalovi (hvězdy), 8 : 0 (herbář A).
**Soubory:** `scripts/archive/analysis/burst_structure.py`, FAKTA H4

### Která část slova nese stránku?
**Výsledek:** **platí** zčásti. Žádná část slova není rozprostřená rovnoměrně; odhad informace u veličin s tisíci hodnot je nespolehlivý.
**Soubory:** `scripts/archive/analysis/part_dispersion.py`, FAKTA H8, K

### Je jednotkou arch pergamenu?
**Výsledek:** **platí.** Herbář A, rozdíl koncovek: tentýž list 1,66, tentýž arch 1,65, sousední list z jiného archu 2,15; p ≤ 0,0005, ve všech 7 složkách. [V literatuře známé](docs/reserse/literatura_2026-10-01.md#1-the-sheet-bifolio-as-a-unit-of-text).
**Soubory:** `scripts/archive/analysis/sheet_test.py`, FAKTA H5, O

### Jde text za obrázkem, nebo za výrobní dávkou?
**Výsledek:** **platí** (za dávkou). Vzácný slovník: pozdní herbář × farmacie 0,117, × raný herbář 0,060.
**Soubory:** FAKTA H6

### Kolik „knoflíků“ má počasí archu?
**Výsledek:** **platí.** Celý rukopis: první osa 35× nad šum, 52 % kolísání (přechod A→B); uvnitř herbáře A dvě osy (7× a 9×).
**Soubory:** `scripts/archive/analysis/sheet_climate.py`, FAKTA H7

### Je přechod A→B plynulý, nebo skokový? (přepínač `cho/che`)
**Výsledek:** **platí** s protipříkladem. Dva hrby (0,2–0,3 a 0,8–1,0), ale 58 z 205 stránek leží mezi 0,3 a 0,7 (ověření [tvrzení z literatury](docs/reserse/literatura_2026-10-01.md#2-the-continuum-between-a-and-b)).
**Soubory:** `docs/reserse/literatura_2026-10-01.md`, FAKTA O

### Dvě vrstvy slova: stálá kostra a proměnlivá výplň?
**Výsledek:** **platí** (hypotéza neprošla). S archem se nejvíc mění drobné volby (počet `e` před `y` 9,2 %), nejmíň délka slova (1,3 %); rovnoměrný není žádný znak.
**Soubory:** `scripts/archive/analysis/climate_features.py`, `scripts/archive/analysis/layers.py`, FAKTA H8, H9

### Součet tvarů jednoho písmene musí být rovnoměrný
**Výsledek:** **slabé.** Počet „tichých směrů“ nelze určit: přísné kritérium napočítá 5, volné 34 tam, kde je jich 21.
**Soubory:** `scripts/archive/analysis/stable_classes.py`, FAKTA K

### Pravidla písma po rukách
**Výsledek:** **platí.** Společné ([písaři](SCRIBES.md#what-all-have-in-common)): `q` na začátku 98–100 %, `n` na konci 97,5–100 %. Osobní: šev (ruka 1 +0,0, ruka 2 +10,9, ruka 3 +7,2 až +7,5 bodu), `-am` na konci řádku 6 / 11,5 / 20–21 %.
**Soubory:** `scripts/archive/analysis/hands.py`, FAKTA H11

### Hlavní výsledky zvlášť pro každou ruku
**Výsledek:** **platí.** Zisk slova 0,002 / 0,003 / 0,002; shluky 1,44 / 1,70 / 1,40; [sítem](EXPERIMENTY_do_2026-10-29.md#sito-faktu) B projde 16 / 21 / 20 z 21. Ruce se dělí podle švu; z 52 archů píše 50 jedna ruka.
**Soubory:** `scripts/archive/analysis/hands_full.py`, FAKTA H12

### Ruka 4: je prstenec řádek?
**Výsledek:** **neplatí** (prstenec není řádek). Písmo a stavba slova společné, ale začátek prstence nemá značku, tři čtvrtiny začínají tvarem popisku, `qo-` skoro chybí.
**Soubory:** `scripts/archive/analysis/todo_debts.py hand_four`, FAKTA H13

### Dá se z obliby koncovek seřadit archy podle pořadí psaní?
**Výsledek:** **neplatí**. Vidět jsou shluky podle oddílu a dávky, ne řada.
**Meze:** na skutečných textech metoda pozná pořadí jen u pětiny až čtvrtiny.
**Soubory:** `scripts/archive/analysis/todo_debts.py seriation`, FAKTA H14

### Jak daleko jsou od sebe A a B, měřeno stálou mírou
**Výsledek:** **platí** (jeden slovník). A × B 2,0–3,7 bitu na slovo; táž kniha 0,7, jiná kniha v jazyce 4,2, příbuzné jazyky 8,4.
**Soubory:** `scripts/archive/analysis/todo_debts.py similarity`, FAKTA H15

### Rozptyl faktů síta
**Výsledek:** **platí** (rozsahy jsou dost široké). Rozptyl dělá to, že ruce nejsou stejné, ne výběrová chyba.
**Soubory:** `scripts/archive/analysis/todo_debts.py spread`, FAKTA H16

### Popisky v textu proti Ponzimu a shluky slabik
**Výsledek:** rozpor mezi [popisky](PROPERTIES.md#labels-and-pictures) není (výskyty proti typům). Slabiky se shlukují míň: rukopisu dosáhne 7 % textů.
**Soubory:** `scripts/archive/analysis/todo_debts.py labels`, FAKTA I21, I22

### Je obliba koncovek archu poloha na kruhu? (T1)
**Výsledek:** **otevřené; čistý kotouč se nepotvrdil.** Ruka 1: prstenec 0,35 jako zasazený kotouč, ale oblouk 0,09 proti 0,24. Ruka 2 si odporuje podle jednotky (stránky 0,50, archy 0,13). U ruky 3 test nemá sílu. Proti nezávislým zvykům mluví ruce 1 a 2 (sousedé 0,20 a 0,14 až 0,29 proti 0,00 až 0,03).
**Soubory:** `scripts/archive/analysis/todo_mechanism.py t1`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, FAKTA oddíl L

### Jsou za skupinami textu klíče nebo pootočené rotory? (počasí jako klíč)
**Výsledek:** **platí (klíč ani rotor to není), s jednou výjimkou u počtu čárek.** Uvnitř ruky se nepřejmenuje nic (0 koncovek, 0 jader); zasazený rotor test najde. Počasí je obliba: index koincidence koncovek po arších o 12 až 16 % vyšší, celých slov o 27 až 36 %. Přejmenování jen `ain` ↔ `aiin` na archu T3 ruky 3 (f105, f114): `aiin` 17,7 % proti 10,7 %, `ain` 3,1 % proti 7,1 %.
**Meze:** test vidí přejmenování koncovek a jader, ne klíč nad celými slovy.
**Soubory:** `scripts/archive/analysis/group_keys.py`, `data/results/2026-10-03_group_keys/group_keys_run.txt`, FAKTA H17

## 10. Jazyky a korpusy

### První srovnávací texty (29. 9.)
**Výsledek:** **slabé.** Žánr ani doba neseděly; nahrazeno dobovými korpusy.

### Dobové korpusy
**Výsledek:** **platí.** Podle tabulky 87 skupin a 675 textů; staročeské texty a albánština jen pro soukromou analýzu.
**Soubory:** `scripts/corpus_table.py`, `docs/distributed/korpusy/jazyky_skupiny.md`

### Otisk z 12 rysů přes všechny jazyky
**Výsledek:** **slabé.** Otisk vidí písmo, ne jazyk: žádný prostý jazyk blíž než 0,305.
**Soubory:** `scripts/period_battery.py`, FAKTA K

### Určení jazyka přes slabiky
**Výsledek:** **slabé.** Náskok vítěze (0,002 a 0,012) je menší než náskoky, při kterých kalibrace chybovala.
**Soubory:** `scripts/syllable_id.py`, FAKTA K

### Dosazování slabik: „slovo, guláš, slovo“
**Výsledek:** **platí** (není slabika za slabiku s jedním kódem). Italština: text 20,9 %, Voynich 4,9 %, zamíchaný Voynich 4,9 %.
**Soubory:** `scripts/archive/syllable_fill.py`, FAKTA K

### Určení jazyka podle chování slov
**Výsledek:** **slabé.** Zkreslené žánrem (vyhrála francouzsko-italština jen jako verš); pořadí se mezi půlkami mění.
**Soubory:** `scripts/archive/analysis/word_typology.py`, FAKTA K

### Stejný žánr: Voynich proti lékařským textům
**Výsledek:** **slabé.** Pořadí nejbližších se mezi půlkami mění; sekce jsou moc malé.

### Chová se některý skutečný text jako Voynich? (síto na každém textu)
**Výsledek:** **platí** (nechová). Nejlepší text projde 9 z 18 (bretonská kázání), medián 4; Voynich B 18 z 18.
**Soubory:** `scripts/archive/sieve_scan.py`, `data/results/2026-10-01_sieve_scan/sieve_scan.tsv`, FAKTA M

### Exotické jazyky: jednoslabičné, se sandhi, s mutacemi
**Výsledek:** **platí.** Čínština po slabikách nemá [šev](PROPERTIES.md#seam-between-words), zisk slova 0,23–0,75; sanskrt má šev řízený hláskou, zisk 0,020–0,19, ale běžné znaky.
**Soubory:** `data/period/MANIFEST_exotic.md`, FAKTA M, G5

### Esperanto jako kontrola pravidelné stavby slova
**Výsledek:** **platí.** Voynichu se nepodobá: zisk slova 0,12–0,22, konců na 90 % slov 53–54.
**Soubory:** `data/controls/esperanto_fundamenta_krestomatio.txt`

### Skutečná písma: hebrejské a arabské, i nad románským jazykem
**Výsledek:** **platí** zčásti. Arabský typ písma dá pevnost pozic 0,78–0,81, hebrejský 0,64–0,71. „Dobrá shoda se zápisem bez samohlásek“ **staženo**.
**Soubory:** `scripts/real_scripts.py`, FAKTA A3, N10

### Sanskrt jako kandidát, po slovech a po slabikách
**Výsledek:** **nesedí ani po slovech, ani po slabikách, a padá na tomtéž co ostatní jazyky: sousedé se opakují.** Sanskrt po slovech: slovník 5 301–6 667 různých v 10 000 (B 1 807), jednou 81–85 %; po slabikách 1 308–1 820, jednou 42–46 % (B 62–65 %). Opakované dvojice 2,46–4,37krát proti 1,13–1,24krát u B; tibetština po slabikách nejblíž (1,75krát).
**Meze:** dělení na slabiky je hrubé; texty nemají zachované řádky.
**Soubory:** `scripts/archive/analysis/sanskrit_check.py`, `data/results/2026-10-04_sanskrit_check/sanskrit_check_run.txt`, FAKTA C11

## 11. Šifry a převody „z hlavy“

### Prostá záměna písmen (úvaha z první noci)
**Výsledek:** **platí** pro přísnou záměnu. Voynich má 2,12 bitu proti 3,05–3,70 a pevná místa znaků. Písmo s [volnými tvary](#2-volne-varianty-dva-tvary-jedno-pismeno) a pozičními znaky tím vyloučené není ([viz oddíl 12](#12-lamace-a-prime-utoky)).
**Soubory:** FAKTA A1, A2, N12

### Generativní test: 17 středověkých šifer a písem
**Výsledek:** **platí** (žádná nesedí). Nejblíž zápis bez samohlásek s koncovými tvary (0,21 proti prostému textu 0,30); směr, ne důkaz ([otisk z 12 rysů](#otisk-z-12-rysu-pres-vsechny-jazyky)).
**Soubory:** `scripts/forward.py`, `data/results/2026-09-29_forward_results/forward_results.txt`, FAKTA L

### Ruční přeházení písmen ve slově
**Výsledek:** **platí** (není). Zvednou informaci na znak (3,2 → 3,5–3,6) a rozbijí pevné pozice; Voynich má obojí opačně.
**Soubory:** `scripts/forward.py`

### Slitý text rozdělený na nová slova
**Výsledek:** **platí** (není). Typů na token 0,84 proti 0,19, vazba sousedů 17 proti 177 mbit.
**Soubory:** `scripts/forward.py`

### Šifra RemoteFox z dětství: dva zápisy na písmeno
**Výsledek:** **platí.** Shoda dvou půlek textu spadne na úroveň Voynichu i pod ni (čeština 52 → 16 %, španělština 98 → 16 %); samo to nestačí.
**Soubory:** `scripts/archive/analysis/agglutinative.py`

### Šifry RemoteFox proti sítu: dvojznaky kostkou a výplň
**Výsledek:** **platí** (nesedí). 2–4 z 18. Zisk slova 0,000–0,012, pevnost pozic 0,78–0,83, ale entropie slov 11,4–13,4 (Voynich 8,9), jednorázových slov 0,87–0,95.
**Soubory:** `scripts/archive/j_cipher.py`, FAKTA L

### Šifry na dvou slotech slova (zkratka „začátek + třída konce“)
**Výsledek:** **otevřené.** Nad souvislým textem 8–13 z 21; nejlepší „první dvě písmena + poslední“ nad italským seznamem 16 z 21.
**Meze:** tabulky jsou vzaté z Voynichu, tvar slov sedí zadarmo.
**Soubory:** `scripts/archive/head_ciphers.py`, FAKTA L

### Hrubá síla přes 912 mechanismů
**Výsledek:** **platí.** „Písmeno na slovo + 4 zápisy podle hranice + 50 % nul“ prošlo 18 z 19 na starém sítu; na shlucích a počasí koncovek padá ([síto](#sito-faktu)).
**Soubory:** `scripts/archive/bruteforce.py`, `data/results/2026-09-30_bruteforce/bruteforce.tsv`, `data/results/2026-09-30_bruteforce2/bruteforce2.tsv`, FAKTA L

### Text z čísel psaných římskými číslicemi
**Výsledek:** **platí.** 5–7 z 18; trefí 1,8–2,0 bitu na znak, 8–10 konců na 90 % slov, zisk slova 0,000; netrefí pevnost pozic (0,52–0,61) ani [šev](PROPERTIES.md#seam-between-words) (0,00).
**Soubory:** `scripts/archive/numerals.py`, FAKTA L

### Dobové texty z „neznámých slov“
**Výsledek:** **platí** (nepodobají se). Liber Iuratus, Steganographia, Loagaeth: 3,1–3,3 bitu na znak, různých slov 80–96 %, šev 0,04–0,07.
**Soubory:** `scripts/archive/analysis/small_texts.py`, FAKTA L

### Sousední slova jako počítaná řada čísel
**Výsledek:** **platí** (nepočítají). Směr změny koncovky 0,64–0,67 proti náhodnému 0,58–0,61.
**Soubory:** `scripts/archive/analysis/increments.py`, FAKTA F19

### Klíč, který se posouvá s každým slovem
**Výsledek:** **platí** (není) pro krátké periody 2–10 (1,00); dlouhé mají málo dat.
**Soubory:** `scripts/archive/analysis/period_key.py`, FAKTA F20

### Běžící klíč z textu známého zpaměti
**Výsledek:** **platí** (není). Místo od začátku odstavce říká o slově 0,01–0,06 bitu, což je sazba řádků ([návrh agenta-historika](docs/archiv/hypotezy_agenti/historik.md#4-a-running-key-from-a-prayer)).
**Soubory:** `scripts/archive/analysis/running_key.py`

### Klíč po řádcích zapsaný prvním znakem řádku
**Výsledek:** **platí** (není). A 1 102,8 proti 1 098,4 po zamíchání; kontrola latina 2 584 proti 1 330.
**Soubory:** `scripts/archive/analysis/line_key.py`

### Písmeno jako délka běhu ve volném tvaru
**Výsledek:** **platí** (není). Všech 18 kanálů −0,040 až 0,027 (kontrola 0,434).
**Soubory:** `scripts/archive/analysis/agent_tests.py`

### Bit na slovo ve volných variantách
**Výsledek:** **slabé.** Zpráva nenalezena, ale test má sílu jen při bezchybném zápisu: s jedním vypadlým bitem na sto klesne kontrola do rozsahu Voynichu.
**Soubory:** `scripts/archive/analysis/bit_channel.py`, FAKTA B8

### Je ve volných tvarech zpráva, když se čte bez zarovnání?
**Výsledek:** **padlo spolehlivě pro kód písmen v bitech v osmi dlouhých proudech, i se skluzy; ve čtyřech kratších jen slabě; nahrazuje slabý výsledek B8.** Rukopis má proti řádkům s přeházenými bity −0,006 až +0,006 bitu (−2,4 až +1,4 odchylky); zasazený kód tam +0,073 až +0,085 (27–46 odchylek). Zisk dělá složení řádku, ne pořadí bitů.
**Meze:** test nevidí kód, který sám vypadá jako hod mincí, zprávu v malé části míst ani kód přes víc voleb najednou.
**Soubory:** `scripts/archive/analysis/variant_code.py`, `data/results/2026-10-06_variant_code/variant_code_run.txt`, FAKTA B9

### Náhodné střídání dvou až čtyř zápisů každého písmene
**Výsledek:** **otevřené.** Rovnoměrné střídání smaže opakování, která B má; verze se dvěma zápisy jen u samohlásek (80:20) dává opakování jako Voynich, takže vyloučená není.
**Soubory:** `scripts/archive/analysis/repeats.py`, FAKTA L

### Skutečné texty přepsané písmem s více tvary na písmeno
**Výsledek:** **slabé.** Nejvýš 10 z 18 (Voynich 18); nulová návaznost se slovníkem Voynichu nevyšla v žádném z 18 písem. Z 18 faktů jich pro přepsaný text platí 17, pevnost pozic vychází z konstrukce.
**Soubory:** `scripts/archive/analysis/variant_script_sieve.py`, `data/results/2026-10-02_variant_script_sieve/variant_script_sieve.tsv`, FAKTA L

### Hesla bez pořadí řeči v písmu se švem
**Výsledek:** **otevřené.** Se štíhlejším švem medián 10–11, nejvýš 14; slovník i šev vyjdou zároveň, nevycházejí bity na znak, rozptyl délky slova, Zipfův poměr a ABA. Sedm splněných faktů je dáno konstrukcí.
**Soubory:** `scripts/archive/analysis/seam_script_sieve.py`, `data/results/2026-10-02_seam_script_sieve/seam_script_sieve.tsv`, FAKTA L

### Zkratka nad hesly: jde opravit tam, kde padá?
**Výsledek:** **platí.** Pomůže jen konec řádku (medián 16, nejvýš 17 z 21); slepence rozbijí rozptyl délky slov, hesla bez funkčních slov shluky nevyrobí. Strop 16–17 z 21.
**Soubory:** `scripts/archive/keyword_cipher.py`, `scripts/archive/head_ciphers.py`, FAKTA L

### Zkratka nad podkladem, který má oblibu po arších sám
**Výsledek:** **otevřené.** Nejvýš 19 z 21, medián 14,5–16; shluky zkratku přežijí u čtvrtiny až poloviny textů. Tři nejlepší texty vybrané z dvaceti, tabulky z Voynichu; neprošlo recenzí ([zkratka nad hesly](#zkratka-nad-hesly-shluky-a-pokryti-castymi-slovy)).
**Soubory:** `scripts/archive/keyword_cipher.py`, `data/burst_scan.tsv`, FAKTA L

### Hesla ve zkratce bez míchání: stačí vynechávat běžná slova?
**Výsledek:** **otevřené**, pro hesla příznivé. Návaznost slov spadne do Voynichova rozsahu u 44 ze 62 textů (bez 200 slov) a u 42 ze 47 (bez 500); se všemi slovy jen u 5 ze 63. Faktů medián 15, nejvýš 19; pořadí prosakuje do opakovaných dvojic.
**Soubory:** `scripts/archive/keyword_cipher.py`, FAKTA L

### Zachová zkratka nad hesly opakované řady slov?
**Výsledek:** **platí** (nezachová). Čtveřice: prosté texty 106 pozic z tisíce, zkratka 0,8, Voynich 0,5–4,8. Zkratka má méně opakovaných dvojic než Voynich (102 proti 357–493).
**Soubory:** `scripts/archive/keyword_cipher.py`, FAKTA L, F18

### Slova jako indexy do stromového slovníku
**Výsledek:** **platí** (pravidlo neplatí). Stejné tvary se na řádku opakují víc než náhodou, ne míň; předponu řídí poslední znak předchozího slova, ne historie řádku. Stavba slova jako cesty sedí, předpona není patro slovníku ([tři písaři](SCRIBES.md)).
**Soubory:** `scripts/archive/analysis/tree_index.py`, `docs/pozorovani/strom_slovnik.md`, FAKTA L

### Hesla ve zkratce, běžná slova psaná značkami
**Výsledek:** **otevřené**, dosud nejlepší zápis obsahu. S osmi značkami medián 17 z 21, nejvýš 20; nulová návaznost u 46–52 textů z 63. Padá podíl jednorázových slov a shluky častých slov. Neprošlo recenzí.
**Soubory:** `scripts/archive/keyword_cipher.py`, FAKTA L

### Návrhy tří nezávislých agentů: historik, typolog, kodér
**Výsledek:** **platí** jako rozbor. Pevný zápis držící pořadí řeči návaznost zachová; zbývají čtyři cesty (zdroj bez pořadí, řídká zpráva, pořadí rozbité na dálku, mezera neodděluje jednotky).
**Soubory:** `docs/archiv/hypotezy_agenti/historik.md`, `docs/archiv/hypotezy_agenti/typolog.md`, `docs/archiv/hypotezy_agenti/koder.md`

### Síť nebo čtverec, který se otáčí podle koncovek
**Výsledek:** **nerozhodnuto touhle mírou, padá jinde.** Rukopis 0,03–0,05 bitu, síť stejně; síť umí jen pár desítek slov, rukopis tisíce.
**Soubory:** `scripts/archive/analysis/rotating_web.py`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M5)

### Může rukopis vyrobit úsporná šifra na třech částech slova?
**Výsledek:** **padá, v rozsahu vyzkoušených devíti šifer.** Šifry v pořadí řeči nechají návaznost slov 0,07 až 0,64 bitu (rukopis 0,005). Šifry se stavem pořadí schovají ve třech případech z pěti, ale stav je vidět (0,2 bitu proti 0,03 až 0,08), nebo se jádra srovnají naplocho (čtyři nejčastější 9–34 % proti 45–53 %). Kontrola se zamíchanými písmeny splní 14 z 21 faktů, šifry 7 až 13.
**Soubory:** `scripts/archive/cipher_family.py`, `data/results/2026-10-02_cipher_family/cipher_family_run1.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M6), FAKTA oddíl L

### Nechá kotouč po dvojicích písmen stopu v jádrech?
**Výsledek:** **padá.** Kotouč M1 na 574 textech: medián 0,088 bitu, nejméně 0,008, do 0,005 žádný; rukopis 0,000 (A) a 0,003 (B); zamíchaná písmena medián 0,000.
**Soubory:** `scripts/archive/disc_cipher.py`, `data/results/2026-10-02_disc_cipher/disc_cipher_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M1), FAKTA oddíl L

### Jde zachovat nerovné četnosti jader a přitom schovat pořadí řeči? (druhá dávka úsporných šifer)
**Výsledek:** **padá.** Čím víc slov klíč zakryje, tím plošší jádra: čtvrtina 0,198 bitu a 21 %, polovina 0,032 a 17 %, tři čtvrtiny 0,000 a 9 % (rukopis 0,005 a 45–53 %). Nejblíž indikátor (14 z 21 faktů, návaznost 0,042), ale zápis je 3,3krát delší než vstup.
**Soubory:** `scripts/archive/cipher_family.py`, `data/results/2026-10-02_cipher_family/cipher_family_run2.txt`, FAKTA oddíl L

### Vyrobí rukopis dva kotouče po sedmnácti a počítadlo e? (M7, třetí dávka)
**Výsledek:** **sedí ve čtyřech mírách, padá na slovníku.** Podoba B: návaznost slov 0,003 (rukopis 0,005), čtyři jádra 51 % (45–53 %). Umí nejvýš 867 slov, napíše 855, jen 2 % jednou; [rukopis B](MANUSCRIPT.md#two-forms-of-the-text-a-and-b) 3 290 a 65 %. Podoba A píše v pořadí řeči (0,277). Splní 10 a 9 z 21 faktů ([jednou za arch](#je-jednotkou-arch-pergamenu)).
**Soubory:** `scripts/archive/cipher_family.py`, `data/results/2026-10-02_cipher_family/cipher_family_run3.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M7), FAKTA oddíl L

### Jak by dva malé kotouče daly slovník rukopisu?
**Výsledek:** **slovník rukopisu odpovídá slovu za slovo textu, ne slabice.** Rukopis B 3 290 různých, 65 % jednou; jedno nastavení na slabiku 794 a 13 %; psané slovo za slovo textu 3 425 a 57 %, s volnými tvary 5 396 a 65 %. Počítá se jen velikost a tvar slovníku.
**Soubory:** `scripts/archive/analysis/vocabulary_of_discs.py`, `data/results/2026-10-03_vocabulary_of_discs/vocabulary_of_discs_run.txt`, FAKTA oddíl L

### Vyřeší malý slovník kotoučů delší kotouče nebo víc nastavení v jednom slově?
**Výsledek:** **platí jako počet, ne jako stroj.** Do vzorce padne 72 % slov a je to třetina slovníku (1 397 různých); zbylých 28 % slov nese 2 864 různých. Nezávislé kotouče ze všech kusů dají 2 307 různých, ale rukopis jich má jen 35 %. Jedno nastavení a u 28 % slov krátké druhé: 3 905 různých, 58 % jednou (rukopis 4 261, 68 %).
**Soubory:** `scripts/archive/analysis/long_discs.py`, `data/results/2026-10-03_long_discs/long_discs_run.txt`, FAKTA A16

### Je šev klíč? (T3)
**Výsledek:** **neplatí.** Rukopis 0,037 proti 0,054 (ruka 2) a 0,032 proti 0,024 (ruka 3); ruka 1 +0,002. Přeznačení zasazenému klíči zisk zvedá třikrát až šestkrát, v rukopisu ho snižuje; test zasazený klíč najde z 81 až 94 %.
**Soubory:** `scripts/archive/analysis/todo_mechanism.py t3`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, FAKTA oddíl L

### Společné kreslicí díly pro obrázky strojů
**Výsledek:** hotovo, ukázka všech dílů na jednom obrázku.
**Soubory:** `scripts/figure_parts.py`, `images/stroje/dily_ukazka.svg`, `scripts/f57v_drawing.py`

### Dlužné testy z textu
![f49v: sloupec značek na okraji stránky](images/znacky/f49v_okraj_kontrast_0.jpg)

**Výsledek:** **platí** jako soubor záporných odpovědí. Okraj f49v se jako „předchozí slovo“ nechová (p 0,80 až 0,91). Šev přes konec řádku je přerušený úplně (0 ± 0,01 bitu proti 0,09 až 0,26 uvnitř řádku). Směr střídání prvního znaku je skutečný (131 proti 74 ± 10), cyklus ne.
**Soubory:** `scripts/archive/analysis/owed_tests.py`, `data/results/2026-10-03_owed_tests/owed_tests_run.txt`, `docs/pozorovani/dluzne_testy.md`

### Hranol s navlečenými kroužky (M7b)
**Výsledek:** **padá.** Návaznost slov 0,86 až 0,94 bitu, nejsilnější vazba míst slova 0,04 až 0,14 (rukopis 0,59 až 0,66).
**Soubory:** `scripts/archive/machine_prism.py`, `data/results/2026-10-03_machine_prism/machine_prism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M7b)

### Stroje z okrajů řádku a řetězu slov (O1 až O10)
**Výsledek:** **padá na slovníku; kostra řetězu sedí.** Nastavuje se jednou za arch; řádek ani odstavec nic nenastavují; okraje řádku jsou zvyk písaře. O2 a O10: návaznost 0,007 a 0,010, čtyři jádra 45 a 46 %, ale 987 a 1 359 různých slov (rukopis 3 290).
**Soubory:** `scripts/archive/machines_edges.py`, `data/results/2026-10-03_machines_edges/machines_edges_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (c))

### Nesou řádky se stejným prvním písmenem jiná slova?
**Výsledek:** **platí** (nenesou). Liší se jen řádky začínající vysokým znakem; řádky na `y`, `d`, `s`, `o` se neliší (náhoda 25 až 70 %).
**Soubory:** `scripts/archive/analysis/line_groups.py`, `data/results/2026-10-03_line_groups/line_groups_run.txt`

### Nastavuje písmeno na začátku řádku první slovo?
**Výsledek:** **platí** (nenastavuje). Jen ruka 3 má malý posun koncovek; týž základ dostane jiné písmeno ve 40 až 60 % řádků.
**Soubory:** `scripts/archive/analysis/line_letter.py`, `data/results/2026-10-03_line_letter/line_letter_run.txt`

### Stroje z popisků, archu a gramatiky slova (P1 až P10)
**Výsledek:** **padá jako šifra; dva obstojí jako popis.** (klidová poloha P2, zarážky P6). První písmeno popisku o druhu věci neříká nic (+0,005 bitu); pořadí oblíbenosti koncovek mezi archy drží (0,68–0,75). Tři zarážky vysvětlí 78 % chybějících kombinací; návaznost slov 0,113 až 0,820.
**Soubory:** `scripts/archive/machines_labels.py`, `data/results/2026-10-03_machines_labels/machines_labels_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (d))

### Stroje, kde psané slovo je celé slovo textu (W1 až W8)
**Výsledek:** **padá na délce slova.** Slovo ze slabik má rozptyl délky 3,7, rukopis 1,6. Nejblíž W8: návaznost 0,001, čtyři jádra 42 %, 4 705 různých slov, rozptyl 2,68.
**Soubory:** `scripts/archive/machines_words.py`, `data/results/2026-10-03_machines_words/machines_words_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (e))

### Otočná mřížka a test periody (G1 až G4)
**Výsledek:** **mřížka pevné velikosti v rukopisu není.** Mřížka srazí návaznost z 0,60 na 0,016; test ji najde v 95 až 100 % případů, v rukopisu u žádné ruky nic.
**Meze:** oslepne, když se velikost mění po arších.
**Soubory:** `scripts/archive/machines_grille.py`, `scripts/archive/analysis/grille_test.py`, `data/results/2026-10-03_grille_test/grille_test_run.txt`

### Je v textu vidět kolo s periodou?
**Výsledek:** **platí** (není) pro kolo po slově a po řádku, **slabé** pro arch. Žádná perioda 2 až 40 nepřešla práh (nejvýš 4,1 při prahu 5). Kolo po archu test nevidí.
**Soubory:** `scripts/archive/analysis/wheel_periods.py`, `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`, `docs/pozorovani/periody_kol.md`

### Je v rukopisu mřížka, jejíž velikost se mění po arších? (test periody skládaný od začátku archu)
**Výsledek:** **nerozhodnuto, a tímhle testem rozhodnout nejde. Na rukopisu nic není, ale test v podmínkách rukopisu nevidí ani mřížku, kterou tam sama zasadím.** Rukopis: mediány +0,1 / +0,5 / 0,0 odchylky; zasazená mřížka nalezena v 1–6 ze 6 textů, bez mřížky 1–3. Slabě vyloučena u ruky 3 nad přesným počtem slov (zasazená 4,4–21,0 odchylky, rukopis nejvýš 2,0).
**Meze:** slitá slova test zabíjejí; šest textů; číslo třetí recenze se nepodařilo zopakovat.
**Soubory:** `scripts/archive/analysis/sheet_period.py`, `data/results/2026-10-06_sheet_period/sheet_period_run.txt`, [dokument](docs/pozorovani/perioda_po_arsich.md), FAKTA E24, E25

### Syntéza strojů (S1 až S3)
**Výsledek:** **S1 nejbližší celek, nerozhodnuto; S2 a S3 padají.** S1: návaznost 0,000, čtyři jádra 41 %, 2 108 různých slov, šev 0,105; padá na slovech stojících jednou (34 % proti 65 %) a na oblibě archu (0,042 proti 0,11–0,15). S2 0,177, S3 stopa 0,366.
**Meze:** tabulka, šev a pravidla zlomu jsou odečtené z rukopisu; neprošlo nezávislou recenzí.
**Soubory:** `scripts/archive/machines_synthesis.py`, `data/machines_synthesis/`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (h))

### Schová stroj, který přehází slova, i to, o čem text je? (lokalita slov)
**Výsledek:** **slabé; předpověď u vlastních slov nevyšla.** S1 vlastní slova smaže (Egerton 0,60 → 0,00), rukopis nerozliší. Vázaná slova: holý text medián 1,5, po S1 1,3, rukopis 1,13 / 1,15 / 1,08; leží pod 43 z 50 textů, ne mimo. Návod pro písaře má 0,31–0,37 vlastního slova a poměr 1,49–1,54 (podoba B 0,02 a 1,11), takže na téhle míře padá ([návod](#navod-pro-pisare-z-vyslovnych-pravidel)).
**Soubory:** `scripts/archive/analysis/topic_locality.py`, `data/results/2026-10-03_topic_locality/topic_locality_run.txt`, FAKTA P43

### Je za slovy skrytý proud symbolů, když se odečte šev?
**Výsledek:** **slabé: kontrola neprošla, o šifře „písmeno na slovo“ test nic neříká.** Zasazená písmena vyšla pod nulou (ruka 2: 0,054–0,075 proti 0,080 ± 0,010). Vedlejší výsledek platí: rukopis leží nad nulou se zachovaným švem (0,011 / 0,123 / 0,082 proti 0,002 / 0,080 / 0,061; +4,0 / +4,2 / +5,0 odchylky).
**Soubory:** `scripts/archive/analysis/class_seam.py`, `data/results/2026-10-03_class_seam/class_seam_run.txt`, `data/results/2026-10-03_class_seam/class_seam_run_all_types.txt`

### Jak hluboko do dalšího slova šev sahá?
**Výsledek:** **platí: konec slova řídí i to, jestli další slovo dostane vysoký znak.** Další slovo na `ch`: po `-l` 18 / 14 / 16 % proti 22 / 25 / 27 %, po `-n` 33 / 39 / 37 % proti 29 / 30 / 31 % (ruce 1–3). Dvojice `ol chedy` 100krát proti 73, `qokain chckhy` 23 proti 9.
**Meze:** nezměřeno, co je slovo psané s mezerou; srovnávací texty bez kontroly.
**Soubory:** `scripts/archive/analysis/seam_depth.py`, `data/results/2026-10-03_seam_depth/seam_depth_run.txt`, FAKTA D18

### Špatná dobová šifra: nuly poznatelné od oka a symbol z části slova
**Výsledek:** **platí (žádné čtení nevyčnívá), v rozsahu zkoušených čtení.** Z 1 256 čtení zasazené obsadí špičku (+1,9 / +8,5 / +4,7); v rukopisu nejlepší +5,0, ale „všechna slova“ +3,8 / +4,4 / +6,9, medián přes čtení +1,4 až +1,9. Pořadí nad nulou je malé (políčko 0,024 / 0,028 / 0,040 bitu), dělá ho barva místa.
**Meze:** nezkoušen výběr podle slova před, symbol ze tří rysů, kódová slova.
**Soubory:** `scripts/archive/analysis/null_readings.py`, `data/results/2026-10-03_null_readings/null_readings_run.txt`

### Je poslední znak slova klíč, kterým se čte další slovo?
**Výsledek:** **platí (klíč, který přepíná abecedy, to není).** Zasazený klíč najdou všechny tři pohledy (zostření +24–34 %, +40 až +60 odchylek). Rukopis: zostření +1,5 / +3,1 / +4,2 %, desetina až pětina toho; konec prvního slova o třetím +1,7 / +2,1 / +1,7 odchylky (0,012–0,013 bitu proti 0,083 u klíče).
**Meze:** malé kladné číslo může být průsak přes jádro prostředního slova.
**Soubory:** `scripts/archive/analysis/seam_key.py`, `data/results/2026-10-03_seam_key/seam_key_run.txt`

### Mění první znak řádku vztahy uvnitř řádku, když četnosti nechá?
**Výsledek:** **platí (nemění).** Všech 39 políček (13 vztahů, 3 ruce) leží mezi −1,5 a +2,8 odchylky; zasazený posun test najde s +5 až +37.
**Soubory:** `scripts/archive/analysis/line_key_relations.py`, `data/results/2026-10-03_line_key_relations/line_key_relations_run.txt`

### Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?
**Výsledek:** **slabé: kontrola neprošla ani jednou mírou, o hypotéze test nic neříká.** Zasazenou šifru bez chyb součet skóre nenajde (−1,5 odchylky). Rukopis: součet +0,9 / +2,9 / +0,1 (ruce 1–3), dvojice +1,4 / +0,1 / −1,8; bez síly nečitelné.
**Soubory:** `scripts/archive/analysis/fixed_offset.py`, `data/results/2026-10-03_fixed_offset/fixed_offset_run.txt`, `docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md`

### Obstojí šifra Naibbe v mírách projektu a pomůže jí opisování tabulek od sousedů?
**Výsledek:** **základní Naibbe padá na švu a slovníku, ne na pořadí; opis šev nevyrobí (platí pro pravidlo S1; S2 a S3 neměřeno).** Medián 50 textů proti B: fakta 12 z 21; návaznost slov 0,006 (0,005); šev 0,005 (0,245); psaných jednou 41 % (65 %); koncovka → další jádro 0,029 (0,082). Opis p = 0,5 a 0,9: šev 0,005 a 0,007.
**Meze:** tabulky laděné na slova podoby B; zápis třikrát delší než vstup.
**Soubory:** `scripts/archive/analysis/naibbe_tests.py`, `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md`

### Nese rukopis rozložený tabulkami Naibbe sled písmen a opisuje se v něm tabulka?
**Výsledek:** **s Greshkovými tabulkami sled písmen v rukopisu není a tabulka se v síle p ≥ 0,5 neopisuje (platí; kontrola prošla).** Sled písmen nad nulou: B +0,012 bitu, ruka 1 +0,002; šifra +0,588, text Plinia +0,452. Tabulka → tabulka: B +0,006, ruka 1 +0,012; šifra s opisem p = 0,5 +0,175.
**Meze:** platí jen pro Greshkovy tabulky; slabší opis (p = 0,25) neměřen.
**Soubory:** `scripts/archive/analysis/naibbe_tests.py`, `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Opisuje se část slova od slova na řádku výš? (K3)
**Výsledek:** **platí pro opis v síle 0,30 a víc, slabé pro slabší.** Rukopis 0 z 54 buněk nad 3 odchylky; zasazený opis 0,30 dá 15 / 16 / 15 buněk, 0,10 jen 4 / 0 / 3. Jedna nevysvětlená buňka: ruka 3, začátek proti začátku vpravo nad, −5,2.
**Meze:** jeden přepis, poloha podle pořadí slov.
**Soubory:** `scripts/archive/analysis/kralyk_tests.py k3`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`

### Podobá se pět slov za prvním slovem odstavce tomu slovu? (K4)
**Výsledek:** **platí (vata opisující platné slovo za prvním slovem odstavce není).** Stejné jádro −0,3 / +1,4 / +0,3 odchylky; zasazená vata opisem 0,25 +5,4 až +10,3, opisem 0,75 +10,1 až +25,7.
**Meze:** nic o vatě, která platné slovo neopisuje.
**Soubory:** `scripts/archive/analysis/kralyk_tests.py k4`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`

### Vede od začátku odstavce řetěz, kde přeskok určuje rys slova? (K5)

**Výsledek:** **platí (řetěz s přeskokem podle jednoho ze sedmi rysů slova v rukopisu není).** Zasazený řetěz se vrátil celý u všech rukou dohromady ve 14 případech ze 14 (opakované dvojice +9,9 až +22,1 odchylky). Rukopis: −1,1 až +1,9 dohromady, −1,3 až +1,6 po rukách; žádný rys v žádné ruce.
**Meze:** test nevidí stálý přeskok, přeskok podle celého slova ani kombinaci rysů.
**Soubory:** `scripts/archive/analysis/kralyk_tests.py k5`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Které hotové míry by řídkou šifru poznaly? (K6)

**Výsledek:** **platí jako rozbor síly: řetěz sám naše míry nevidí, vatu psanou opisem vidí skoro všechny.** Součet zisku ze slov o 6 až 11 míst zpět: rukopis 0,009 / 0,020 / 0,007, losovaná vata 0,018 / 0,019 / 0,014 (neodliší se). Vata opisem: návaznost jader 0,177 / 0,136 / 0,195 proti 0,000 / 0,001 / 0,001, vlastní opakované slovo na 90 slov 2,19 / 1,77 / 2,03 proti 0,052 / 0,050 / 0,038.
**Meze:** jedna síla opisu.
**Soubory:** `scripts/archive/analysis/kralyk_tests.py k6`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Jsou slitá slova chyba písaře, nebo způsob psaní mezer?

**Výsledek:** **není to nahodilá chyba, je to zvyk v psaní mezer u krátkých kusů; dělá polovinu „slov psaných jednou“.** Kus se píše s dalším slovem dohromady: `l` 90 %, `r` 78 %, `ol` 71 %, `al` 54 %, `or` 35 %, `ar` 31 %. Slovník o 4 397 různých slovech a 69 % jednou po rozříznutí klesne na 2 069 a 57 %; stroje s jedním nastavením na slovo se mají měřit proti 46 až 57 %, ne proti 65 až 68 %.
**Meze:** rozříznutí bere každý řez, který dá dvě slova ve vzorci, takže může říznout i slovo, které je jedno.
**Soubory:** `scripts/archive/analysis/glued_words.py`, `data/results/2026-10-03_glued_words/glued_words_run.txt`, FAKTA A17

### Zavře velký list, přívěsek nebo delší kotouč díry stroje S1?

**Výsledek:** **díru nezavře žádný ze strojů S4 až S8 (slabé pro oblibu archu z volby písaře, zkoušena jedna síla).** Nejlepší je S5a: 3 064 různých slov, 42 % jednou (S1 2 108 a 34 %, rukopis 65 až 68 %). Slova jednou spraví jen glosář S8 (64 %), ale padá na lokalitě (vlastní opakované slovo 0,28 na dokument proti 0,01 až 0,07).
**Meze:** políčka, přívěsky, šev a pravidla řádku jsou odečtené z rukopisu, takže nejsou zkouška; dávka neprošla nezávislou recenzí.
**Soubory:** `scripts/archive/machines_appended.py`, `data/results/2026-10-03_machines_appended/summary_run.txt`, `data/results/2026-10-03_machines_appended/tables_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (stroje S4 až S8)

### Jak rozdělit slitá slova zpět a kolik jich je? (odlitý korpus)

**Výsledek:** **platí pro opatrnou podobu s chybou kolem desetiny hranic; volná řeže vedle.** Opatrná rozřízne 17,9 % slov (ruce 1 / 2 / 3: 13,0 / 17,8 / 21,1 %), volná 24,0 %. Kusů prošlo 102 ze 158 (vpředu `l`, `ol`, `r`, `al`, `or`, `ar`; vzadu `aiin`, `ar`, `al`); neprošly `o`, koncové `y`, `cho`, `d`, `qo`. Kontrola na známých hranicích: opatrná 90,2 % správně, volná 81,7 %.
**Meze:** prahy 0,1 % a 5 % jsou volba.
**Soubory:** `scripts/archive/unglued.py`, `data/unglued/corpus_run.txt`, `data/unglued/check_run.txt`, `data/unglued/careful.txt`, `docs/pozorovani/odlity_korpus.md`, FAKTA A18

### Které vlastnosti textu byly věc slitých slov?

**Výsledek:** **platí: slití dělalo velikost slovníku, délku slova, čtyři jádra, vazbu kusů a nulovou návaznost slov v B; slova psaná jednou, arch, okraje řádku a lokalita drží.** Opatrný řez, B: různých slov na 20 000 z 3 290 na 1 894, slova jednou 65 → 63 %, čtyři nejčastější jádra 53 → 69 %. Návaznost slov v B 0,005 → 0,033 (v A 0,003 → 0,007), celý vzrůst dělají odříznuté kusy (bez nich 0,006 a 0,004). Dosah švu na vysoký znak (D18) drží.
**Meze:** čísla platí pro tenhle řez; kde se opatrný a volný liší (slova jednou 63 a 55 %), leží pravda mezi nimi nebo u opatrného.
**Soubory:** `scripts/archive/unglued.py`, `data/unglued/properties_run.txt`, `docs/pozorovani/odlity_korpus.md`, FAKTA A19

### Sedí některý stroj nebo šifra na rukopis s rozdělenými slitými slovy?

**Výsledek:** **nesedí nic; pořadí se přeskládalo (slabé: pásma jsou hrubá a o pořadí rozhodují čtyři jádra).** List se seznamem slov vypadl z pásma čtyř jader (S1 48 %, S4 46 %, S5a 45 %, S8 48 % proti 55 % a 69 %); slova jednou 33 až 42 % proti 63 %. Zamíchaná písmena splní 16 faktů, víc než každý stroj nad textem.
**Meze:** pásmo návaznosti nevyřadí stroj, který měl dřív nulu; tabulky strojů jsou odečtené ze slitého rukopisu; souhrn strojů neprošel recenzí.
**Soubory:** `scripts/archive/analysis/unglued_machines.py`, `data/unglued/machines_summary_run.txt`, `data/unglued/machines_table_run.txt`, `data/unglued/machines_runs.jsonl`, `docs/pozorovani/odlity_korpus.md`, `docs/archiv/hypotezy_agenti/mechanismus.md` (souhrnná tabulka proti odlitému rukopisu)

### Jsou slova psaná jednou překlepy, slitá slova, nebo výjimky?

**Výsledek:** **překlepy to nejsou; z větší části jsou to dál slitá slova a šum přepisu a hromadí se na okrajích řádku.** Z 3 765 slov jednou (z 5 464 různých) jde 45 % rozdělit na dvě slova vzorce, 10 % na tři, 16 % má vzácný znak. Jeden znak od běžného slova leží 51 % (zasazené překlepy 92 %). První slovo řádku 14,8 %, uvnitř 5,7 %.
**Meze:** kontrola se zasazenými překlepy je hrubá a písaře chybujícího jen někde nevylučuje.
**Soubory:** `scripts/archive/analysis/rare_words.py`, `data/results/2026-10-04_rare_words/rare_words_run.txt`, FAKTA A20

### Co jsou slova psaná jednou? (čtyři výklady proti sobě)

**Výsledek:** **oprava po recenzi: platí užší věta.** 83 % slov psaných jednou nesedí do vzorce jednoho slova a konečná sada dílů slov se slepováním dá v psaném textu tolik slov jednou co rukopis (70 až 80 % proti 66 %); podíl tedy nevylučuje stroj skládající psaná slova z dílů, seznam celých slov dá 0 %. Kolik z podílu dělá psaní mezer, není rozhodnuto (41 až 63 %). Chyby nestačí (nejvýš 325 z 619).
**Meze:** řez „do konce“ stojí na jednom vzorci slova a dá 41 až 42 % i z textu se zamíchanými znaky; nezávislá recenze neproběhla.
**Soubory:** `scripts/archive/analysis/words_once.py`, `data/results/2026-10-05_words_once/words_once_run.txt`, `data/results/2026-10-05_words_once/words_once.tsv`, [dokument s výřezy](docs/pozorovani/slova_jednou.md), FAKTA A36 až A44

### Normalizovaný korpus: co udělají vrstvy se slovníkem?

**Výsledek:** **znak navíc je skutečný; slovník spadne na polovinu až třetinu, podíl slov psaných jednou drží.** Znak sejmut u 801 z 3 319 prvních slov řádku (24,1 %; u druhého slova 2,1 %) a u 324 ze 712 prvních slov odstavce (45,5 %). Slovník prvních 20 000 slov B: 3 342 různých a 65 % jednou, s opatrným řezem 1 708 a 63 %, s volným 1 317 a 53 %.
**Meze:** pravidlo sejme jen znak před běžným slovem; řez používá kusy naučené na textu se znaky navíc.
**Soubory:** `scripts/corpus.py`, `data/corpus/tokens.tsv`, `data/corpus/build_run.txt`, `data/corpus/table_run.txt`, `docs/pozorovani/normalizovany_korpus.md`, FAKTA A21, A22

### Bucket korpus: kolik z úbytku jádra po řezu dělá řez?

**Výsledek:** **šest desetin.** Jádro má po řezu na samostatná slova 13 stejně častých voleb místo 25, v bucket korpusu 19. Po rukách zmizí z poklesu jádra 37 / 59 / 55 %.
**Meze:** práh 50 %, podmínka „kus nemá jádro“ a směr lepení jsou volba; řez je převzatý i s chybami; bez recenze.
**Soubory:** `scripts/corpus.py` (vrstva `bucket`), `scripts/archive/analysis/word_bits.py`, `data/corpus/build_run.txt`, `data/results/2026-10-06_word_bits/word_bits_run.txt`, `data/extreme/earn_run.txt`, `data/metrics/tables/bucket.tsv`, `docs/pozorovani/bucket_korpus.md`, FAKTA A49

### Sedí některý stroj na některou ze čtyř podob rukopisu? (systém měření)

**Výsledek:** **stejnorodý vzorek rukopisu má 36 měr z 36, jiná část rukopisu 21 až 28, jazyk A 17 až 24; návod pro písaře (25 až 30) je tak blízko jako jiná část rukopisu, nejlepší šifry (16 až 20) jako jazyk A, typický stroj (medián 10 až 11) daleko.** Skoro všechny ze 68 strojů padají na slovech psaných jednou, na švu a na vazbě přes mezeru.
**Meze:** počet měr je hrubé číslo, míry nejsou nezávislé (šev se měří čtyřmi způsoby).
**Soubory:** `scripts/metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/machines_*.tsv`, `data/metrics/summary_run.txt`, `docs/distributed/korpusy/vysledky_stroju.md`

### Krajní podoby textu, souvislý text a jazyky stejnou cestou měření

**Výsledek:** **rozdělení „do konce“ ani nalezené mezery korpusem nejsou; slepení nedělá z jazyka rukopis; kotouče a seznamy blíž nejsou; jazyky A a B jsou si tak blízko jako dvě díla v téže řeči.** Jazyky (83 textů) mají v rozsahu rukopisu 7 měr z 36 a návaznost slov 0,302 (rukopis 0,005); A proti B 24 a 25 měr z 36.
**Meze:** jazyky po jednom textu na skupinu; pravítko má šest dvojic; recenze neproběhla.
**Soubory:** `scripts/corpus.py`, `scripts/metrics.py`, `scripts/archive/analysis/extreme_corpora.py`, `scripts/archive/analysis/found_spaces.py`, `scripts/archive/analysis/recheck_exclusions.py`; `data/extreme/`, `data/found_spaces/`, `data/metrics/`; [dokument](docs/pozorovani/krajni_korpusy.md); FAKTA A45 až A48, C12 až C15

### Které stroje jsou rukopisu blízko, když se počítají jen míry, které ho odliší od nesmyslu?

**Výsledek:** **žádný stroj kromě návodu pro písaře nesplní víc než třetinu rozlišujících měr; dosavadní pořadí strojů bylo z větší části pořadí v napodobení tvaru slova.** Návod pro písaře 69 %, M6 C 29 %, zamíchaná písmena 28 %, M1 26 %, S5a 14 %, S1 8 %, texty beze slov 0 %.
**Meze:** dvě semínka na kontrolu; rozlišující míry nejsou nezávislé (tři měří šev).
**Soubory:** `scripts/archive/analysis/machines_rerank.py`, `data/results/2026-10-05_machines_rerank/machines_rerank_run.txt`

### Šest jazyků se švem jako rukopis: je to týž jev?

**Výsledek:** **číslo je stejné, věc ne; žádný ze šesti se s rukopisem neshodne ve všech čtyřech vlastnostech švu.** Šev rukopisu je mělký (druhý znak nese jen 11 %) a rozprostřený (bez 50 nejčastějších slov zbude 69 %); v jazycích jde za předchozím slovem celé další slovo a šev nese pár slov (velština 87 %). Šestice má 5 až 12 měr z 36, nejbližší text bez švu 13.
**Meze:** jeden text na jazyk, tři ze šesti jsou bible; recenze neproběhla.
**Soubory:** `scripts/archive/analysis/seam_languages.py`, `data/results/2026-10-05_seam_languages/seam_languages_run.txt`, [dokument](docs/pozorovani/sev_v_jazycich.md), FAKTA C16 až C18

### Drží čtyři vyloučení šifer i po rozdělení slitých slov?

**Výsledek:** **přeskládání a výplň drží; hesla drží slabě a jen mezi plnými slovy; klíč po arších drží s výhradou.** Hesla: test na celém rozděleném textu nemá sílu. Klíč: u volného řezu ruce 2 a 3 nad zamíchanými sadami (+4,7 a +7,9 odchylky), zisk je ale nejvýš třicetina toho, co dá zasazený klíč; proti náhodným půlkám z celých stránek drží jen ruka 2.
**Meze:** původní měření E7 a podíl skoro jistých znaků se musely změřit znovu (138 / 23 / 10 místo 146 / 45 / 33); bez recenze.
**Soubory:** `scripts/archive/analysis/recheck_exclusions.py`, `data/results/2026-10-04_recheck/`, `docs/pozorovani/vylouceni_po_rezu.md`, FAKTA E7, E8, E15, A10, H17

### Koncovky, které si po řezu mění strany obliby: obliba, nebo malý klíč?

**Výsledek:** **obliba slov, ne malý klíč; a ne vedlejší účinek délky řádku.** Ruka 3, `al`/`am`: společnost rukopisu −1,99 bitu na slovo, zasazená obliba −2,00 ± 0,06, zasazený klíč na celé straně +72 odchylek. Opraveno po recenzi: klíč je vidět až od třetiny stránek jedné strany, u ruky 2 od poloviny.
**Meze:** u ruky 1 test nemá sílu; recenze neproběhla.
**Soubory:** `scripts/archive/analysis/ending_swap.py`, `data/results/2026-10-05_ending_swap/ending_swap_run.txt`, [dokument](docs/pozorovani/koncovky_strany_obliby.md), FAKTA H17, A34

### Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku?

**Výsledek:** **šev z postupu padá sám, pořadí řeči ne; nesedí žádná varianta.** Šev uvnitř řádku vzroste z 0,02 na 0,35 bitu (rukopis B 0,245) a vznikne, jen když stav mění samotný začátek slova (kotouč celých slov 0,012). Nepadá pořadí řeči (návaznost slov 1,19 bitu, po přeskáčku 0,036 proti 0,005), podíl slov jednou (nejvýš 52 % proti 65 %) ani obliba koncovek po arších (36 milibitů proti 169).
**Meze:** velikost švu jde naladit; počet měr dělá z velké části zásoba tvarů; deset textů, jedno semeno; bez recenze.
**Soubory:** `scripts/archive/machines_selfsync.py`, `data/results/2026-10-05_machines_selfsync/machines_selfsync_run.txt`, `docs/pozorovani/stroj_samosrovnani.md`

### Dá stroj se samosrovnáním začátek řádku, oblibu archu a slova psaná jednou jako vedlejší účinek? (druhé kolo)

**Výsledek:** **obliba archu z postupu padá, ale nejde dohromady s četnostmi slov; okraje řádku a slova psaná jednou nepadají.** List seznamu na arch dá oblibu přesně (176 milibitů proti 169), ale čtyři nejčastější jádra spadnou ze 40 na 25 až 30 % (rukopis 54 %) a počet měr z 19 na 10 až 14. Slova jednou nejvýš 56,9 % proti 65,8 %.
**Meze:** počet zápisů, délka archu a četnost změn zvoleny jednou; deset textů, jedno semeno; bez recenze.
**Soubory:** `scripts/archive/machines_selfsync.py`, `data/results/2026-10-05_machines_selfsync/machines_selfsync_run2.txt`, `docs/pozorovani/stroj_samosrovnani.md`

### Je třída slova krok na kole, jehož poloha na stránce není?

**Výsledek:** **padlo spolehlivě pro kolo nad jedním rysem slova; kolo s víc než asi polovinou náhodných míst a kolo nad libovolnými třídami celých slov test nevidí.** Rukopis má nad řetězy prvního řádu +0,003 až +0,052 bitu, ale tytéž řádky s přeházenými slovy +0,003 až +0,040: přebytek dělá složení řádku, ne pořadí. Zasazené kolo dá +0,19 až +0,40 bitu a proti přeházeným řádkům +0,18 až +0,39, rukopis nejvýš +0,015; se 60 % náhodných míst nejvýš +0,035.
**Soubory:** `scripts/archive/analysis/hidden_wheel.py`, `data/results/2026-10-06_hidden_wheel/hidden_wheel_run.txt`, `data/results/2026-10-06_hidden_wheel/hidden_wheel_run_first.txt`, FAKTA F22

### Mají časté tvary slov vlastní sousedy nad šev, a je to věc slova, nebo jeho tvaru?

**Výsledek:** **slabé.** Míra vazbu nad šev ukazuje ve všech podobách textu a u všech rukou: časté tvary říkají o dalším slově 21 až 47 tisícin bitu na výskyt (3,5 až 18,7 odchylky), mezi plnými slovy 13 až 28. Z velké části ji ale dělají slova z okrajů řádku; mezi vnitřními slovy zbývá u ruky 1 18,1, ruky 2 29,8 a ruky 3 7,6 tisíciny bitu na pár. Původní tvrzení o třech čtvrtinách z tvaru neplatí.
**Meze:** 150 tvarů pokrývá dvě třetiny slov; jedno rozdání kontrolní tabulky říká málo; po šesté recenzi.
**Soubory:** `scripts/archive/analysis/type_neighbours.py`, `scripts/archive/table_cipher_bench.py`, `data/results/2026-10-06_type_neighbours/type_neighbours_run.txt`, FAKTA F23

### Nese vazbu sousedních slov některý kus slova?

**Výsledek:** **slabé až po dopočtu, který si vyžádala recenze. U rukou 2 a 3 se žádný z dvanácti rozhodnutelných kusů a tvarů nechová jako nosič, který má nejvýš čtvrtinu nulových slov; s polovinou nul a v řádcích ruky 1 pokus nerozhodne.** Vazba celých slov 66,5 tisíciny bitu klesne po sloučení do rámu s počtem `e` na 46,8, do koncovky na 33,9 (podíl 0,70 / 0,67 / 0,51), kdežto u tabulky psané přes tvar roste (podíl 1,3 až 3,4). Nosič se čtvrtinou nul má podíl nad jedna u všech devíti kusů, rukopis 0,09 až 0,74. Slovo bez začátku u ruky 1 rozhodl lamač: nic (F29).
**Meze:** nula nedrží řádek ani místo v řádku, podíly rukopisu u tvarů jsou spíš nadsazené; po šesté recenzi.
**Soubory:** `scripts/archive/analysis/shape_or_word.py`, `data/results/2026-10-06_shape_or_word/shape_or_word_run.txt`, FAKTA F24

### Je pořadí slov v řádku něčím víc než švem?

**Výsledek:** **nad šev nese pořadí vnitřních slov řádku málo a u každé ruky něco jiného; pevné přeskládání do vzdálenosti 24 slov v textu není; volné přeházení slov v řádku vyloučit nejde a stará námitka proti němu (E7) neplatí.** Ruka 3: pořadí pod rozlišením testu (7,6 tisíciny bitu, 0,7 odchylky; po padesáti přeházeních 0,9). Ruka 2: stejná vazba u souseda i o slovo dál (29,8 a 33,8; 3,6 a 2,5 odchylky po dopočtu), jde o opakování typu `chedy qokain chedy` (F6). Ruka 1: asi 20 tisícin bitu jen u souseda (2,2 odchylky).
**Meze:** stejná čísla dá i postup, který slova řádku losuje bez paměti; přeházení řízené znakem na začátku řádku test nevidí; prošlo šestou recenzí.
**Soubory:** `scripts/archive/analysis/tie_by_distance.py`, `data/results/2026-10-06_tie_by_distance/tie_by_distance_run.txt`, `data/results/2026-10-06_tie_by_distance/tie_by_distance_run_first.txt`, FAKTA F25, F26

### Má řádek skladbu, jakou by nechal text přeházený uvnitř řádku?
**Výsledek:** Kus slova s málo třídami (koncovka, začátek, druhý znak) písmeno nenese při žádném pořadí slov v řádku, u žádné ruky: nejmenší vlastní číslo rukopisu −0,07 až −0,27 (od −4,6 do +1,2 odchylky), zasazená tabulka −0,42 až −0,69. O tabulce přes celá slova míra nerozhodne: obarvená tabulka dá −0,459 (3,7 odchylky), tolik co rukopis (−0,432; 2,8).

**Meze:** kontroly kusů jsou bez nulových slov, každá je jedno rozdání. Prošlo sedmou recenzí.

**Soubory:** `scripts/archive/analysis/line_composition.py`, `data/results/2026-10-06_line_composition/line_composition_run.txt`, FAKTA F28

## 12. Lamače a přímé útoky

### Grafové párování jader se slovy jazyka
**Výsledek:** **slabé.** Metoda nefunguje ani na kalibraci (0 z 50 správně).

**Soubory:** `scripts/archive/analysis/core_matching.py`, FAKTA K

### Záměna znaků jader za souhlásky
**Výsledek:** **slabé.** Zamíchaný text se „čte“ stejně dobře (platných skeletů 68–84 % u skutečného i zamíchaného); kalibrace vrácená na 100 %.

**Soubory:** `scripts/archive/core_cipher.py`, FAKTA K

### Přímý pokus o rozluštění podle severoitalské hypotézy
**Výsledek:** **slabé.** Skutečný text i zamíchaný se rozluští na „platná slova“ v 86–93 %.

**Soubory:** `scripts/archive/word_solver.py`, `docs/archiv/log_08.md`, FAKTA K

### Útok na „písmeno na slovo“
**Výsledek:** **slabé.** Voynich B nejvýš +0,07 (simulovaná šifra z italštiny +0,28). S 30–50 % prázdných slov je útok slepý. „Silně oslabena“ staženo; šifru s pevným klíčem vyloučily až shluky častých slov.

**Soubory:** `scripts/archive/letter_hmm.py`, `scripts/archive/null_hmm.py`, FAKTA L, N6

### Útok na „slabika na slovo“
**Výsledek:** **slabé.** Metoda nemá sílu: simulace i Voynich +0,02 až +0,07.

**Soubory:** `scripts/archive/syllable_hmm.py`, FAKTA L

### Útok na „část slova = písmeno“
**Výsledek:** **platí.** Voynich +0,13 až +0,19, generátor bez obsahu +0,14 až +0,17, simulovaná šifra +0,035 až +0,044. Vazby částí jsou stavba slova, stopa písmen žádná.

**Soubory:** `scripts/archive/parts_hmm.py`, `data/results/2026-10-01_parts_hmm/parts_hmm.tsv`, FAKTA L

### Vazba sousedních částí slova proti písmenům jazyků
**Výsledek:** **slabé.** B 0,36 / 0,05 / 0,035 bitu na vzdálenost 1/2/3; písmena 44 jazykových skupin 0,28–0,93 / 0,09–0,33. Nerovností se čtení vyloučit nedá.

**Soubory:** `docs/archiv/log_08.md`, FAKTA L

### Lamač přísné záměny proti 463 textům
**Výsledek:** **platí** jen pro přísnou záměnu 1:1 se slovními mezerami. Lamač rozlomí každý text (nejhůř 96,5 % písmen), Voynich pod žádným (nejníž 3,77–3,88; jiná kniha téhož jazyka 2,8–3,7). Latina s [volnými tvary](#2-volne-varianty-dva-tvary-jedno-pismeno) a ligaturami dá 3,4–5,9, takže takové písmo vyloučené není.

**Soubory:** `scripts/archive/substitution_solver.py`, `data/results/2026-10-02_substitution_solver/substitution_solver.tsv`, `tests/archive/test_night.py`, FAKTA L, N12

### Lamač ve čtyřech rozkladech textu na znaky
**Výsledek:** **platí** (žádný zásah). Nejmenší odstup 0,41–0,68 při sloučených volných tvarech, proti 74 jazykovým skupinám.

**Soubory:** `scripts/archive/solver_tokens.py`

### Lamač s více znaky na písmeno, i bez mezer
**Výsledek:** **slabé.** Skóre nic neříká: zamíchaný Voynich i text bez obsahu vyjdou stejně a tři starty se liší víc (3,16–3,83) než tyto rozdíly.

**Soubory:** `scripts/archive/homophone_solver.py`, `scripts/archive/read_samples_nospace.py`, FAKTA L

### Útok přes jména rostlin
**Výsledek:** **slabé.** Žádný klíč nečte líp než kontrola (latina 7,79 proti 8,82). Test by jméno našel, jen kdyby stálo asi na polovině stránek.

**Soubory:** `scripts/archive/crib_plants.py`, `data/plants/identifications.tsv`, `docs/reserse/plant_identifications.md`

### Stačil by zodiak jako záchytný bod?
**Výsledek:** **otevřené** (odloženo). 966 slov na 12 stránkách, 567 typů, 441 jednorázových; crib je nejspíš podurčený.

**Soubory:** `docs/archiv/log_08.md`, FAKTA I8

### Najde lamač v rukopisu tabulku „písmeno na slovo“?
**Výsledek:** Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou nad všemi třemi zamíchanými a čtyřikrát pod všemi třemi) a starty se na klíči neshodnou (44 až 69 %, u zasazené tabulky 73 až 99 %). Zasazenou tabulku lamač najde až do 45 % nulových slov (u ruky 3 do 30 %); její zisk 1 542 až 7 329 je 2,4 až 4,7krát víc než u rukopisu. Totéž v pěti podobách textu (11 případů z 48 nad všemi zamíchanými, 16 pod), u slov bez začátku (F29; 363 až 575 proti 359 až 599) a po vrácených prohozeních (F30; rozdíl −135 až +60 natů): nic.

**Meze:** jedna tabulka na ruku, písmeno na slovo, tři jazyky, pořadí řeči předpokládá; zisky rukou 2 a 3 dohromady kolísají o stovky natů. První běh měl chybu v hledání; opraveno. Tabulka otáčená posledním znakem předchozího slova je ve [Značkách](remotefox_analyza_kola_pokusy.md#does-the-last-sign-of-the-previous-word-turn-the-table-state-from-the-seam).

**Soubory:** `scripts/archive/table_solver.py`, `scripts/archive/table_cipher_bench.py`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_bench/table_solver_bench.txt`, `data/results/2026-10-06_table_solver/table_solver_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_tail/table_solver_tail_run.txt`, `data/results/2026-10-06_table_solver/2026-10-06_table_solver_twos/table_solver_twos_run.txt` (a totéž s `fours` a `backwards`), FAKTA F27, F29, F30

### Sudoku po stavech: volný klíč glyf → písmeno pro každý stav, lavice čtená `e e`
**Výsledek:** **ne.** Zisk klíčů po stavech nad náhodnými stavy +0,06 až +0,13 bitu v pěti jazycích (kontrola +0,26 až +1,50); s místem ve slově latina +0,15, stará francouzština +0,24 (kontrola +0,53). Rukopis dosáhne bitů čistého jazyka i pod jedním klíčem (text je málo entropický), samotné bity nic neříkají.

**Meze:** lavice čtená jako `e e` je alternativa, ne hlavní čtení; nula jen z jednoho zamíchání; kontrola prošla jen na bity, zasazená políčka se neměřila; slovník sbírá odpad z krátkých slov.

**Soubory:** `scripts/archive/state_sudoku_fast.py`, `data/state_sudoku_fast_ee_*_run.txt`, FAKTA I113, [stránka lamače](distributed/bruteforcer.md)

### Primitivní přepisovací pravidla z párů značek kola
**Výsledek:** **ne.** `d` → `o`, `s` → `y`, `m` → `l` v horních 10 % náhodných párů, ostatní uprostřed nuly; okna ±6 políček nepřidávají.

**Soubory:** `scripts/archive/analysis/wheel_pair_rules.py`, `data/results/2026-10-13_wheel_pair_rules/wheel_pair_rules_run.txt`, FAKTA I114, [zápis](../remotefox/remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-of-the-wheel-primitive-rewrite-rules)

### Lamač: znak → 0 až 3 písmena, klíč po stavech, proti nule držící třídu slova
**Výsledek:** **ne** pro 64 a 144 stavů a pro stav = stránka. Nad volnou nulou +0,14 až +0,20 bitu, nad nulou míchající stavy jen uvnitř třídy slova −0,03 až +0,07: zisk byl volnost klíče na četnostech znaků. Stránka +0,02 až +0,05 s kontrolou v pořádku.

**Meze:** homofony kontrolu nevrací (8 až 23 % písmen); místo ve slově a klíč jiný v každém stavu mají zatím jen volnou nulu; kontrola vrací 20 až 49 % písmen, přesný klíč z tří až osmi výskytů na políčko nejde.

**Soubory:** `scripts/archive/lamac.py`, `scripts/lamac_queue.py`, `scripts/lamac_prehled.py`, `data/pool/lamac_*_run.txt`, FAKTA I115, [stránka lamače](distributed/bruteforcer.md)

### Kolo jako tabulka pravidel po úhlu, osm hypotéz
**Výsledek:** **ne.** Položka prstence proti místům řady nad ní jako přepisovací pravidlo oběma směry (prstenec 3, 1, 4, dohromady, střídavě po slovech / třídě / čtvrtině řádku) nedělá text pod jedním klíčem jazyku bližší než zpřeházená tabulka: −0,07 až +0,09 bitu, v rozpětí nul.

**Meze:** pravidla jen jako doslovný přepis, bez otočení; zasaženo nejvýš 10 % slov nebo 330 běhů.

**Soubory:** `scripts/archive/analysis/wheel_table_rules.py`, `data/wheel_table_rules_*_run.txt`, FAKTA I116

### Místo ve slově, volný klíč po stavech, stránka a slovo = písmeno proti správným nulám
**Výsledek:** **ne** pro všechny čtyři. Místo ve slově nad nulou třída × část slova −0,02 / +0,03 / +0,02 (ofr, latin, oldczech); klíč jiný v každém stavu nad třídní nulou mhg +0,01; stránka frm +0,03, oldczech +0,03; slovo = písmeno latin +0,05, ofr +0,03 nad zpřeházenými slovy. Rozpětí nul do 0,08. Dřívější +0,33 u místa ve slově byla chyba nuly (míchala tabulku začátku s koncovkou).

**Meze:** kontrola slovo = písmeno u latiny vrátila jen 1 % písmen (bity v pořádku); u místa ve slově vrací 17 až 18 % písmen.

**Soubory:** `scripts/archive/lamac.py`, `scripts/archive/lamac_slovo.py`, `data/pool/lamac_position_*_nullclasspart_*_run.txt`, `data/pool/lamac_slovo_*_run.txt`, `data/pool/lamac_page_*_run.txt`, FAKTA I117

### Rám a jádro slova: je rám nezávislá značka nastavení a obchází se po slovech?
**Výsledek:** **ne** obojí. I(rám; jádro) = 2,29 bitu proti 0,97 se zpřeházenými jádry (`k` bere `qo·`, `t` bere `o·`, `ch`/`sh` holý rám). Stejný rám ve vzdálenosti 4 slov jako náhodou (z +0,7), ve vzdálenosti 2 častěji (z +5), v 7 a 8 řidčeji (drift po řádku). Rám × pořadí řádku na stránce z +3, hlavně první řádek odstavce.

**Meze:** rám podle `word_parts` (6 začátků, 18 koncovek); 20 zpřeházení.

**Soubory:** `scripts/archive/analysis/frame_core_counts.py`, `data/results/2026-10-13_frame_core_counts/frame_core_counts_run.txt`, FAKTA I118

### Rozpočet informace slova: kolik bitů nese a kde
**Výsledek:** **platí.** Slovo rukou 2 a 3 nese 10,0 bitu (rám 5,85 + jádro | rám 5,07); šev ubere rámu 0,17 bitu, jádru nic; slovo před nic. To je velikost slova jazyka (9,5 až 12 bitů samo), ne slabiky (7,8 až 9,3) ani písmena (4,0); jenže slovo jazyka v textu ztrácí 1 až 2 bity z předchozího slova, slovo rukopisu 0,2.

**Meze:** rám podle `word_parts`; kontext jen šev, místo v řádku, slovo před; slabiky jazyků hrubě (samohláskové běhy).

**Soubory:** `scripts/archive/analysis/information_budget.py`, `data/results/2026-10-14_information_budget/information_budget_run.txt`, FAKTA I119

### Hrubá síla přes postupy na kole: čte některý postup rukopis líp než žádné kolo?
**Výsledek:** **ne.** Program = písmeno na kruhu 1 až 4, až dva tahy (pod, nad, naproti, o čtvrtinu, zrcadlově, vedle, dvojník), opis (celá položka, půlka, znak, průmět na sousední prstenec), případně druhá cesta sloučená; 384 564 programů dává 111 859 různých tabulek. Prožíháno 3 909 (všech 1 031 jednoduchých cest, dvojice s krytím aspoň 40 %), nula = tentýž program na kole se zpřeházeným textem položek. Nad čtením bez kola kladných 0 z 3 909; nad nulou medián −0,02. Stroj podle stránky teorie (`lamac_teorie.py`, 6 stránek) a řada → řada se stránkou + řádkem: kde kontrola prošla, čte kolo o 0,9 až 1,4 bitu hůř než bez kola.

**Meze:** 6 stránek, 20 000 tahů, jedna nula na program; dvojice s krytím pod 40 % neprožíhané; kontrola jen u stroje teorie; kalibrace krátkého hledání na zasazeném programu prošla (kolo +0,32 nad bez kola při 20 000 tazích). Jen tři jazyky.

**Soubory:** `scripts/archive/wheel_programs.py`, `scripts/archive/lamac_hruba.py`, `scripts/archive/lamac_hruba_rank.py`, `data/results/2026-10-14_wheel_programs/wheel_programs_run.txt`, FAKTA I120

**Stav 15. 10. 14:20, staženo do přepočtu:** kontrola lamače (zasazená šifra) nevrací klíč: kvóta zahazování znaků se počítala ze všech položek klíče (opraveno, commit 71548582) a žíhání nenajde zasazený klíč (3,13 bitu) ani po opravě, končí na 3,7 až 4,3 bitu při každé ceně zahození i 300 000 tazích; čísla níž jsou bez výpovědi, dokud kontrola neprojde. Totéž platí pro všechny běhy lamače teorie a `lamac_slozeny` (všechny přes `kolo.WheelJob`); jádra (I121) a síto (I122) žíhají jinak nebo nežíhají a platí. Oprava hledání (tah prohození dvou písmen, start podle četností) se měří; po ní se I120 a teorie pustí znovu po kusech.

### Jádro slova jako písmeno nebo slabika (I121)

Otázka (RemoteFox 14. 10.: „buď slabiky nebo písmena“): je posloupnost jader slov (slovo bez rámu začátek × koncovka, `word_parts`) jazyk, kde jedno jádro = jedno písmeno, nebo jedno jádro = slabika 1 až 3 písmen? Lamač `lamac_jadro.py`: klíč jádro → 0 až 1 písmeno (`--unit letter`) nebo 0 až 3 písmena (`--unit syllable`), homofony dovoleny, cena za popis klíče; míra trigramové bity na slovo proudu písmen (řádky celé); nula = jádra zpřeházená přes celý text (tytéž četnosti, bez pořadí), 3 tahy; kontrola = text jazyka napsaný jedno písmeno (slabika) na slovo s jádry přidělenými podle četností, lamač musí získat 0,10 nad nulou.

**Výsledek:** ne. Dvacet běhů (10 jazyků × písmeno, slabika): rukopis dává −0,01 až +0,05 bitu nad nulou, v rozpětí nul (0,002 až 0,018) nebo těsně nad ním, pod prahem 0,10; podíl slov rozluštěného textu ve slovníku jazyka 3 až 16 %. Kontrola prošla v 15 bězích (zisk +0,20 až +0,69, klíč vrátil jádra k písmenům); v pěti (písmeno frm, castilian; slabika castilian, me, enhg) kontrola zisk dala (+0,21 až +0,42), ale klíč se k písmenům nevrátil, ty běhy jsou slabé, ne záporné.

| jednotka | jazyk | kontrola: zisk | rukopis: jádro / nula / zisk | slovník |
|---|---|---|---|---|
| písmeno | ofr | +0,27 | 3,587 / 3,599 / +0,01 | 0,03 |
| písmeno | latina | +0,55 | 3,800 / 3,811 / +0,01 | 0,08 |
| písmeno | mhg | +0,62 | 3,664 / 3,690 / +0,03 | 0,11 |
| písmeno | stará čeština | +0,30 | 3,516 / 3,564 / +0,05 | 0,16 |
| slabika | ofr | +0,38 | 3,594 / 3,596 / +0,00 | 0,03 |
| slabika | latina | +0,37 | 3,796 / 3,813 / +0,02 | 0,07 |
| slabika | italština | +0,37 | 3,862 / 3,859 / −0,00 | 0,04 |
| slabika | stará čeština | +0,20 | 3,527 / 3,561 / +0,03 | 0,15 |
| slabika | mhg | +0,41 | 3,662 / 3,690 / +0,03 | 0,11 |
| písmeno | italianmed | +0,69 | 3,848 / 3,856 / +0,01 | 0,05 |
| písmeno | frm | +0,21 (klíč nevrácen) | 3,549 / 3,578 / +0,03 | 0,03 |
| písmeno | enhg | +0,53 | 3,746 / 3,759 / +0,01 | 0,14 |
| písmeno | occitan | +0,50 | 3,706 / 3,738 / +0,03 | 0,11 |
| písmeno | me | +0,66 | 3,926 / 3,931 / +0,01 | 0,12 |
| písmeno | castilian | +0,41 (klíč nevrácen) | 3,765 / 3,795 / +0,03 | 0,07 |
| slabika | frm | +0,39 | 3,585 / 3,576 / −0,01 | 0,03 |
| slabika | occitan | +0,33 | 3,710 / 3,733 / +0,02 | 0,11 |
| slabika | castilian | +0,42 (klíč nevrácen) | 3,786 / 3,790 / +0,00 | 0,09 |
| slabika | me | +0,36 (klíč nevrácen) | 3,905 / 3,931 / +0,03 | 0,11 |
| slabika | enhg | +0,41 (klíč nevrácen) | 3,717 / 3,751 / +0,03 | 0,16 |

**Meze:** nula drží jen četnosti jader, ne stránku ani šev; jádro vzaté podle `word_parts` (volné tvary sloučené); pět běhů bez vráceného klíče v kontrole je slabých (lamač tam klíč neumí najít ani na zasazeném textu). Tabulka doplněna 15. 10.

**Soubory:** `scripts/archive/lamac_jadro.py`, `data/lamac_jadro_<unit>_<jazyk>_run.txt`, `data/checkpoints/zpracovano/jadro_*.json`, `docs/FACTS.md` I121.

### Síto programů kola: šifruj a změř (I122, běží)

Otázka (RemoteFox 14. 10.: „generovat tím šifry a podívat se na statistické properties“): který z 111 859 postupů na kole f57v (I120) dá ze staré francouzštiny text, který se chová jako rukopis? Každý program × řezy kola (2/3; 2/3 + 1/2; 2/3 + 3/4): 3 000 slov zašifrovat, počty druhů koncovek a rámů proti rukopisu (víc než 2× = ven; méně než ×0,2 = zdegenerovaný, jeden glyf dokola, ven), 36 měr v rozpětí podoby B, podíl slov knihy. Nula = totéž se zamíchanými texty prstenců, přes stejnou bránu. Verdikt programu = odstup od vlastní nuly (zisk měr, slova knihy nad nulou), nikdy holé číslo.

**Kalibrace (15. 10.):** síto zasazenou šifru najde. Reference místo rukopisu = vlastní text zašifrovaný známým programem `k2 below proj_below` (jiný vzorek jazyka, klíč podle užití); síto přes 60 náhodných programů plus ten zasazený ho dalo na 1. místo ze 44 posouzených (zisk +11 měr: 27/36 proti nule 16; slova knihy 37,1 % proti 11,2 %), druhý v pořadí +0. Brána ×0,2 známý program nevyhodí: nejnižší poměr druhů přes 5 seedů × 3 klíče ×0,25 (`tests/archive/test_lamac_sito.py`). Na rukopisu: rukopis sám 36/36, prostá substituce 5/36, známý program 2 až 4/36 = jeho nula.

**Výsledek (15. 10., 19:25): ne.** Celý první seznam, 111 859 programů × 3 řezy (řez 2/3; 2/3 + 1/2; 2/3 + 3/4), každý program jednou. S mírami 58 866 / 70 774 / 70 575, zdegenerovaných 52 993 / 41 032 / 41 284, nula neprošla branou u 27 013 / 25 093 / 25 014. Z posouzených je nad nulou 9 499 z 31 853 / 14 511 z 45 681 / 14 026 z 45 561, ale nejlepší zisk je +8 / +9 / +9 měr (10/36 proti 2; 11/36 proti 2; 11/36 proti 2): žádný program nedá text, který by držel rozpětí rukopisu, když zasazená šifra dala 27/36 a rukopis sám 36/36. Slova knihy nejvýš +26,1 / +32,3 / +28,4 b. nad nulou (`k4 next facing whole`; `k3 above next proj_below`; `k4 above opposite half1 + above next half2`): programy opisující celé položky nebo průmět dávají slova knihy, ne její statistiku (měr 4 až 9 z 36). → `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/lamac_sito_summary_run.txt`.

**Výsledek, druhý seznam (16. 10.): ne.** 631 256 programů (opisy 1 až 3 znaků, slepení), řez 2/3, míry m2: s mírami 365 438, zdegenerovaných 265 818, nula neprošla branou u 160 263, nad nulou 70 512 z 205 175. Nejlepší zisk +10 měr (13/36 proti 3, `k2 below facing half1 + prev below last2`), slova knihy nejvýš +38,3 b. (47,9 % proti 9,6 %, `k3 above next proj_below | quarter twin half2`); první seznam +9 měr / +32,3 b. Řezy 2/3 + 1/2 a 2/3 + 3/4 se pro v2 nepočítaly. Co verdikt „ne“ znamená, říká [kontrola síta](#kontrola-sita-na-nevidenem-textu-a-proti-rukopisu-i127): rodina programů písmeno = položka francouzštinu do tvaru rukopisu nedostane.

**Meze:** první seznam bez opisů 1 až 3 znaků a bez slepení „z kruhu 3 nebo 1“; druhý seznam jen řez 2/3 a v mírách m2 (před abecedou kola). Nula neprojde branou u čtvrtiny programů, ty jsou bez verdiktu. První verze (14. 10.) nulu branou neprohnala a zdegenerované programy pouštěla; u 8 457 z 29 487 záznamů měla nula 0 % slov knihy a program „vyhrával proti ničemu“ (`k4 above quarter sign` +39 b. byl artefakt). Od 15. 10. 00:10 záznamy verze 2, staré se zahodily a všech 39 střípků přepočítává; i tak nula neprojde branou u asi čtvrtiny programů (16 z 61 ve vzorku).

**Soubory:** `scripts/archive/lamac_sito.py` (`--plant`, `--calibrate`), `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_plant/lamac_sito_plant_run.txt`, `scripts/lamac_prehled.py` (žebříček).

### Stroj podle teorie s prošlou kontrolou (I123)

Stroj ze [stránky teorie](../remotefox/remotefox_teorie.md#latin-script-on-the-row-the-encryption-procedure) (`lamac_teorie.py`, 6 stránek, 75 000 tahů, 8 fází × 4 seedy, z fáze nejlepší seed): otevřená strana = místo řady (`o2`), psaný prstenec 1 (`v1`) nebo 1 i 3 (`v13`), otočení na stránku (`page`) nebo stránku + řádek (`pageline`). Verdikt = zisk rukopisu nad nulou téhož kódu; tabulka po bězích na [stránce lamače](distributed/bruteforcer.md#machine-by-the-theory-first-verdicts-with-a-passed-check).

**Výsledek (15. 10., 21:20): ne.** ofr `v1_page`, `v13_page`, `v13_pageline` (12 seedů) a latina `v13_page`: kontrola prošla (+0,39 až +0,50), rukopis −0,01 až +0,04.

**Výsledek (16. 10., 03:23; italianmed `page` s 12 seedy 04:21): ne, jednou nerozhodnuto (frm `page`), střední angličtina slabé.** `v13_page` a `v13_pageline` pro mhg, oldczech, frm, enhg, me, castilian, occitan, italianmed (16 běhů):

| jazyk | varianta | kontrola: stavy / nula / zisk, otočení | rukopis: stavy / nula / zisk (rozpětí) | verdikt |
|---|---|---|---|---|
| castilian | page | 3,10 / 3,69 / +0,59, 6 z 6, prošla | 3,40 / 3,39 / −0,01 (0,06) | ne |
| enhg | page | 3,15 / 3,60 / +0,45, 6 z 6, prošla | 3,30 / 3,35 / +0,04 (0,08) | ne |
| frm | page | 3,01 / 3,64 / +0,62, 6 z 6, prošla | 3,23 / 3,29 / +0,06 (0,03; 12 seedů) | nerozhodnuto |
| italianmed | page | 3,14 / 3,76 / +0,62, 6 z 6, prošla | 3,46 / 3,47 / +0,00 (0,01; 12 seedů) | ne |
| me | page | 3,36 / 3,79 / +0,42, 6 z 6, neprošla | 3,44 / 3,50 / +0,06 (0,09) | slabé |
| mhg | page | 3,21 / 3,52 / +0,32, 6 z 6, prošla | 3,30 / 3,31 / +0,01 (0,08) | ne |
| occitan | page | 3,28 / 3,70 / +0,42, 6 z 6, prošla | 3,42 / 3,41 / −0,00 (0,03) | ne |
| oldczech | page | 3,23 / 3,39 / +0,16, 6 z 6, prošla | 3,25 / 3,25 / +0,00 (0,03) | ne |
| castilian | pageline | 3,11 / 3,73 / +0,62, 248 z 248, prošla | 3,42 / 3,43 / +0,01 (0,05) | ne |
| enhg | pageline | 3,15 / 3,56 / +0,41, 248 z 248, prošla | 3,37 / 3,39 / +0,02 (0,05) | ne |
| frm | pageline | 3,01 / 3,55 / +0,54, 248 z 248, prošla | 3,31 / 3,36 / +0,05 (0,02) | ne |
| italianmed | pageline | 3,14 / 3,81 / +0,67, 248 z 248, prošla | 3,53 / 3,53 / −0,00 (0,06) | ne |
| me | pageline | 3,36 / 3,77 / +0,41, 248 z 248, neprošla | 3,54 / 3,54 / +0,00 (0,08) | slabé |
| mhg | pageline | 3,12 / 3,54 / +0,41, 248 z 248, prošla | 3,36 / 3,37 / +0,01 (0,05) | ne |
| occitan | pageline | 3,28 / 3,69 / +0,41, 248 z 248, prošla | 3,47 / 3,44 / −0,02 (0,03) | ne |
| oldczech | pageline | 3,22 / 3,42 / +0,20, 248 z 248, prošla | 3,30 / 3,30 / −0,00 (0,07) | ne |

**Meze:** kontrola me neprošla (stavy 3,36 nad dnem zasazeného klíče 3,08 + 0,25). Nerozhodnuto = zisk nad rozpětím nul, ale pod 0,10, které dává zasazený klíč. Kolo čte ve všech 16 bězích hůř než jeden klíč bez kola (3,23 až 3,54 proti 3,03 až 3,40). Jen 6 stránek, jen otevřená strana `o2`.

**Soubory:** `scripts/archive/lamac_teorie.py`, `scripts/lamac_prehled.py` (oddíl po kusech), `data/checkpoints/zpracovano/teorie_*`, FAKTA I123.

### Homofonní síto (I124)

Otázka (RemoteFox 16. 10.: homofony): síto I122, ale písmeno smí mít 2 nebo 3 položky startovního kruhu (z opakovaných textů kruhu: `l` 5×, `r`/`s`/`y` 3×) a položka se volí dokola (`cycle`), podle předchozího písmene (`prev`) nebo podle místa ve slově (`pos`); `prev` a `pos` jsou nejmenší šifra se stavem. Programy: 29 298 z prvního seznamu, které vyšly nad nulou (`wheel_programs_list_v1_nad_nulou.jsonl`) × H ∈ {2, 3} × volba, řez 2/3, ofr, 180 střípků. Míra, brána a nula jako v I122.

**Výsledek (10:24): ne.** Všech 6 variant celé (29 298 programů každá); žádná nepřekoná síto bez homofonů na týchž programech a řezu:

| varianta | zdegenerovaných | s mírami | nula selhala | nad nulou | nejlepší zisk měr | slova knihy nad nulou |
|---|---|---|---|---|---|---|
| H2 `cycle` | 3 330 | 25 968 | 6 000 | 6 896 z 19 968 | +8 (9/36 proti 1) | +16,8 b. (18,6 % proti 1,8 %) |
| H2 `prev` | 3 787 | 25 511 | 6 324 | 5 900 z 19 187 | +7 (9/36 proti 2) | +17,1 b. (20,2 % proti 3,1 %) |
| H2 `pos` | 4 393 | 24 905 | 6 293 | 5 690 z 18 612 | +8 (10/36 proti 2) | +16,4 b. (22,4 % proti 5,9 %) |
| H3 `cycle` | 3 263 | 26 035 | 5 773 | 6 614 z 20 262 | +7 (7/36 proti 0) | +17,8 b. (20,0 % proti 2,2 %) |
| H3 `prev` | 3 630 | 25 668 | 6 082 | 6 005 z 19 586 | +7 (10/36 proti 3) | +17,8 b. (20,0 % proti 2,2 %) |
| H3 `pos` | 4 294 | 25 004 | 6 214 | 5 782 z 18 790 | +7 (11/36 proti 4) | +21,6 b. (25,4 % proti 3,8 %) |
| bez homofonů, v1 celý, řez 2/3 | 52 993 | 58 866 | 27 013 | 9 499 z 31 853 | +8 (10/36 proti 2) | +26,1 b. (28,2 % proti 2,1 %) |

Pravidlo: varianta vyhrává, když nejlepší zisk měr nebo slov knihy převýší síto bez homofonů na týchž programech a řezu. Měr +7 až +8 proti +8, slova knihy o 4,5 až 9,7 b. níž; stav (`prev`, `pos`) nedá víc než `cycle`. Pro srovnání v1 přes všechny řezy +9 měr / +32,3 b., v2 (70 % seznamu, běží) +10 / +38,3 b.

**Meze:** jen řez 2/3, jen ofr, jen programy v1 nad nulou; homofony jen pro písmena s opakovaným textem na startovním kruhu. Zasazená šifra s homofony dala 28 až 31/36, ale `--plant` měří proti vlastní referenci, ne proti rukopisu (poznámka u FAKTA I122), takže kontrola říká jen, že síto homofonní šifru pozná, ne že by mohla padnout do rozsahu rukopisu. Nula neprojde branou u 5 773 až 6 324 programů na variantu, ty jsou bez verdiktu.

**Soubory:** `scripts/archive/lamac_sito.py` (`--homophones`, `--choose`, `--tag`), `data/wheel_programs_list_v1_nad_nulou.jsonl`, `data/pool/lamac_sito_*of30_ofr_c23_h*_run.txt`, `data/checkpoints/zpracovano/sito_*of30_ofr_c23_h*.json`, `scripts/lamac_prehled.py` (žebříček), FAKTA I124.

### Reverzní solver: slova rozsekaná na položky kola, otočení sdílené na řádku (I125, brána)

Otázka (RemoteFox 16. 10., 03:40): místo šifrovat dopředu a měřit statistiku vzít slovo rukopisu, rozsekat ho na kousky, které daný recept kola umí napsat, a ke každému kousku najít otočení, při kterém vznikl; slova na jednom řádku musí otočení sdílet (průnik množin). Tvrdá vazba místo měkkého skóre: řádek, který při žádném otočení nejde rozsekat, recept zabíjí. Míra: podíl řádků s aspoň jedním čtením a medián čtení na řádek, rukopis (ruce 2 a 3, podoba B, 2 328 řádků) proti dvěma nulám (slova zpřeházená přes celý text; zpřeházené prstence). Otočení jako v sítu: 17 cvaknutí na řez, jedno otočení na řádek. Slučuje se `t`/`k`, `f`/`p`, `sh`/`ch`, `cth`/`ckh`, běhy `i`, na kouscích i na slovech. Kontrola: francouzština zašifrovaná sítem s pevným otočením řádku.

**Výsledek (02:39): ne, vazba nemá zuby.** 25 receptů (nejlepší ze síta podle měr i slov knihy, 10 náhodných, všechny čtyři startovní kruhy): žádný není oddělený od obou nul. Důvod je řídkost, ne hustota: jeden recept při jednom otočení píše nejvýš 35 textů, takže vysvětlí nejvýš 78,1 % slov rukopisu (`k3 prev above proj_below`), a jedno nevysvětlené slovo zabije řádek; s aspoň jedním čtením zůstává nejvýš 1,7 % řádků (nuly 0 až 4,1 %), medián čtení 0 všude. Kontrola prošla: zasazený text drží své otočení na 67 z 67 řádků u tří receptů, ale zúžit otočení umí jen řídký recept (`k3 prev above proj_below`: medián 2 čtení, jediné na 22 z 67 řádků); recepty, které při každém otočení píšou jednotlivé glyfy, nechají všech 17 otočení. Mezi „řídký, zabije rukopis“ a „hustý, nic neořeže“ není pro jeden recept pásmo, kde by vazba měřila.

**Meze:** jeden recept na celý text a jedno otočení na řádek, jak to dělá síto; stav uvnitř slova, recept měnící se po slovech ani homofony se nezkoušely (to by vazbu dál uvolnilo, ne utáhlo). Sporné `r`/`s` na kole jako dnes (`r`). 12 s běhu.

**Soubory:** `scripts/archive/reverzni_solver.py`, `data/results/2026-10-16_reverzni_solver/reverzni_solver_run.txt`, `tests/archive/test_reverzni_solver.py`.

### Reverzní solver, žebřík volnosti (I126)

Otázka (RemoteFox 16. 10.): I125 zkoušel jeden recept na celý text; přidat stupně volnosti a najít, kde se rukopis od nul odlepí: 2) recept per řádek, 3a) tabulka ≤ 10 receptů, slovo si bere jeden (žíhá se výběr), 3b) totéž + přepisová tabulka ≤ 10 řádků (záměna glyfu, obrácení slova či části, prohození částí, přepis začátku a koncovky; žíhá se spolu s recepty), 4) volno per kousek (strop slovníku kola). Míra, nuly, kontrola a sloučení jako v I125; všech 2 328 řádků, celý seznam v1 (107 062 různých po sloučení podle toho, co píšou), řez 2/3.

**Brána s kánonem (04:12): prošla, běh jde do fronty.** Řez 2/3, stupně bez žíhané tabulky (1, 2, strop 3a, 4), `ckh`/`cph` rozvinuté na `e`+`k`+`e` / `e`+`p`+`e` (pořadí `ete`, `eet`, `tee` dávají na rukopisu i nule slov totéž, nula prstenců na stropu 3a 68,4 / 68,3 / 67,5 %): nepostavitelné není žádné slovo, strop slovníku na stupni 4 je 100 %. Čísla brány, řádků s aspoň jedním čtením / medián otočení, rukopis · nula slov · nula prstenců: stupeň 1 17,3 % / 0 · 14,9 % / 0 · 17,3 % / 0; stupeň 2 29,7 % / 0 · 24,9 % / 0 · 17,5 % / 0; strop 3a 96,5 % / 17 · 96,4 % / 17 · 68,4 % / 1; stupeň 4 100 % / 17 všude. Kontroly drží: zasazené otočení 67 z 67 řádků (stupeň 1), zasazený pár (recept, otočení) 66 z 66 (stupeň 2), zasazené texty 100 % (stupeň 4). Dřívější slabý signál (medián 13 proti 4 otočení na stropu 3a) dělalo 30 % řádků se slovem s lavicovým vysokým znakem, které bez kánonu neměly čtení. Žíhané tabulky 3a a 3b se v bráně nepouštěly; měření jde do fronty: 3 řezy × pořadí `ete`/`eet`/`tee` × žíhané 3a/3b s mnoha seedy, seznamy v1 a v2.

**Výsledek z poolu (10:24): ne.** Žíhaná tabulka 3a (≤ 10 receptů, slovo si bere jeden), 144 střípků: 3 řezy × lavice `ete`/`eet`/`tee` × seznam v1/v2 × seedy 0 až 7, každý s rukopisem, oběma nulami a zasazenou šifrou. Rozsahy přes lavice a seedy, řádků s ≥ 1 čtením / medián otočení na řádek:

| řez (otočení) | seznam | rukopis | nula slov | nula prstenců | zasazená drží | odděleno |
|---|---|---|---|---|---|---|
| 2/3 (17) | v1 | 90,9 až 94,6 % / 11 až 15 | 88,8 až 94,3 % / 11 až 15 | 48,5 až 63,3 % / 0 až 1 | 24 z 24 | 0 z 24 |
| 2/3 (17) | v2 | 100 % / 17 | 100 % / 17 | 100 % / 17 | 24 z 24 | 0 z 24 |
| 2/3 + 1/2 (289) | v1 | 98,2 až 100 % / 36 až 132 | 97,0 až 100 % / 35 až 118 | 99,5 až 99,9 % / 21 až 68 | 24 z 24 | 1 z 24 |
| 2/3 + 1/2 (289) | v2 | 100 % / 267 až 289 | 100 % / 240 až 289 | 100 % / 252 až 289 | 24 z 24 | 0 z 24 |
| 2/3 + 3/4 (289) | v1 | 92,0 až 95,0 % / 187 až 244 | 90,9 až 94,8 % / 183 až 254 | 52,0 až 64,9 % / 1 až 17 | 24 z 24 | 0 z 24 |
| 2/3 + 3/4 (289) | v2 | 100 % / 289 | 100 % / 289 | 100 % / 272 až 289 | 24 z 24 | 0 z 24 |

Pravidlo oddělení: rukopis se od obou nul liší aspoň 2× v podílu řádků (≥ 20 řádků) nebo v mediánu (oba > 0). Odděleno 1 ze 144: `c23-12 eet v1 s6` (rukopis 100 % / 94, nula slov 96,9 % / 35, nula prstenců 99,7 % / 21); ostatní seedy téže lavice mají nulu slov 68 až 118 a rukopis 70 až 123, takže je to nejspíš zaseknuté žíhání nuly, ne signál. Rukopis nad nulou prstenců (řezy 2/3 a 2/3 + 3/4, v1) drží stejně i nula slov: dělá to slovník rukopisu, ne pořadí. Seznam v2 saturuje na každém řezu (100 % u každého textu včetně nuly prstenců), dva řezy v1 mají u rukopisu i nuly slov medián 35 až 254 z 289 otočení: otočení tam nemá zuby.

**Meze:** brána je jeden řez, 17 otočení, jedno otočení na řádek, seznam v1, seed 7; stav uvnitř slova a homofony mimo (jako I125). Z poolu jen 3a; 3b (přepisová tabulka) se nepouštěl. Běh brány 388 / 411 / 323 s.

**Soubory:** `scripts/archive/reverzni_solver.py --ladder`, `scripts/archive/lamac_solver.py`, `data/results/2026-10-16_reverzni_solver_ladder/reverzni_solver_ladder_run.txt`, `data/checkpoints/zpracovano/solver_c*_3a_s*.json`, `tests/archive/test_reverzni_solver.py`, FAKTA I126.

### Kontrola síta na neviděném textu a proti rukopisu (I127)

Otázka (test 2 auditu, [studie e](studie/e_audit_testu_lamacu.md)): pozná síto správný program, když reference není jeho vlastní text, a padne vůbec nějaká šifra francouzštiny do rozsahů rukopisu? Zasazený program P = `k2 below proj_below` mezi 200 náhodnými programy v1, řez 2/3. Síto i rukopis v abecedě kola (míry m3, `canon_alphabet.to_wheel`: `ch` → `e e`, `cXh` → vysoký znak + `e e` v pořadí `tee`, volné tvary sloučené na obou stranách, `sh` zůstává glyf); důvod: míra slov knihy dřív nespárovala `ee` šifry s `ch` rukopisu.

**Výsledek: síto program pozná; francouzština kolem do tvaru rukopisu nepadne.** Neviděný text (reference = šifra P z jiného vzorku ofr): P první z 201, 29/36 proti nule 21, o 7 měr před druhým. Zamíchaná reference: P třetí, žádný program o víc než +5. Rukopis: liché stránky B v rozsazích sudých 36/36; P proti rukopisu 5/36 při nule 9, nejlepší z 200 programů 8/36, zisk nejvýš +3. Výklad: rodina „písmeno = položka, kolo otočené jen na stránku a řádek“ z francouzštiny text tvaru rukopisu v 36 měrách nevyrobí; I122 a I124 tím platí jako „ne“ pro tuhle rodinu, ne pro kolo obecně.

**Meze:** jednotka písmeno → položka, jen ofr; 36 měr měří tvar textu (jazyk, dělení na slova), otáčení kola nevidí ([síto se stavem](#sito-se-stavem-i128)).

**Soubory:** `scripts/archive/analysis/sito_check.py`, `data/results/2026-10-16_sito/2026-10-16_sito_check/sito_check_run.txt`, `tests/archive/test_sito_check.py`, `scripts/canon_alphabet.py`, FAKTA I127.

### Síto se stavem (I128)

Otázka: síto, ve kterém se kolo otáčí během psaní (145 pravidel otáčení: po znaku, slovu, čtvrtině, položce, glyfu, délce, písmeni), jednotka slovo, slabika nebo kus, a pět přepisů koncovek (žádný, `seam_next`, `end_fwd`, `end_rev` z párů kola I90, volná tabulka). 201 programů × 145 pravidel × 3 jednotky, nuly uvnitř, reference liché stránky B.

**Výsledek: slabé.** Kontrola neprošla: zasazená stavová šifra `k2 below whole | char+17` 27/36 a její nula také 27/36, zasazený program mezi programy pod `char+17` první ze 117, ale zasazené pravidlo 126. ze 145 → 36 měr najdou program, otáčení nevidí. Zasazená šifra proti rukopisu ve všech 30 kombinacích (bez stavu / se stavem × slovo / slabika / kus × 5 přepisů) 1 až 6/36. Zkušební střípek 15 konfigurací (4 vyřazeny počty, 6 s nulou): nejlepší 10/36 při nule 5 (`k4 above next whole + facing above half2 | quarter/word`, slovo, `end_rev`); rukopis sám 35/36.

**Meze:** bez prošlé kontroly; potřebuje míru, která otáčení vidí (otisky mechanismu, `TODO.md`). Kód zatím mimo hlavní větev.

**Soubory:** `scripts/archive/sito_stateful.py`, `data/results/2026-10-16_sito_stateful/sito_stateful_run.txt`, `tests/archive/test_sito_stateful.py` (commit c84ebd0a, zatím mimo main), FAKTA I128.

### Stateful Wheel na f66r (I129)

Otázka ([studie a](studie/f66r_a_latinsky_napis.md); bezstavový model nápis vylučuje analyticky): kolo se točí během psaní. Prostor: programy kruhu 2 i 4 s cestami do 5 tahů, 370 678 různých tabulek (206 256 + 164 422), × 77 pravidel otáčení slitě / 145 po slovech × 68 startů (1,94·10⁹ / 3,65·10⁹ konfigurací na cíl). Tři testy: Rosetta (latinka `u en mue clef` → `otcheodaiin chty ykeeschem` / `ykeischem`, klíč jako constraint search), Parallel Line (13 párů řádků bloku s rozdílem ≤ 1 slovo z přepisu z papíru jako tatáž posloupnost položek ze dvou startů), Page Key (jeden program a klíč na celou stránku). Nuly: tři zamíchaná kola, pět náhodných cílů, zamíchané páry.

**Výsledek: Rosetta ne.** Plný běh (715 kusů ze 715: kruh 2 625, kruh 4 90; řez 2/3): 0 skládajících konfigurací rukopisu ze 3 881 740 016 zkoušených slitě a 7 309 770 160 po slovech (na každý cíl `ykeeschem` / `ykeischem` 1 940 870 008 / 3 654 885 080), zamíchaná kola 0 z 11 645 220 048 / 21 929 310 480, náhodné cíle 0 z 9 704 350 040 / 18 274 425 400. Rosetta: kontrola našla zasazenou konfiguraci (`k2 below whole`, `char+17`, start 5) mezi 89 skládajícími; vzorek každý 2000. program (slitě, kruh 2: 544 544 konfigurací na cíl, kruh 4: 434 588) 0 zásahů na rukopisu, zamíchaných kolech i náhodných cílech; polovina po slovech nedoběhla. Parallel Line: kontrola prošla, vzorek (44 dvojic program × pravidlo) 0 párů na rukopisu, 0 na nule. Page Key: jazykový soudce kontrolou neprošel (zasazený klíč nenajde: 5,95 bitu na písmeno proti 3,06 otevřeného textu, 9 písmen správně ze 120).

**Meze:** kontrola je zasazená konfigurace v běhu `plant` (kusy plného běhu kontrolu nenesou); jen čtení `u en mue clef`, jedna cesta po kole, klíč písmeno → jedna položka, jen řez 2/3; Parallel Line jen vzorek; dvouvětvové programy (~1,4·10¹¹) nevyčísleny; homofonní soudce nedoběhl.

**Soubory:** `scripts/archive/analysis/f66r_stateful_wheel.py`, `data/f66r_stateful_wheel_run.txt`, `tests/archive/test_f66r_stateful_wheel.py`, `scripts/archive/lamac_f66r.py` (plný běh po střípcích), `scripts/archive/f66r_rosetta_summary.py`, `data/results/2026-10-17_f66r_rosetta_summary/f66r_rosetta_summary_run.txt` (součet plného běhu), FAKTA I129.

### Nápis latinkou na f66r kostrou kola se stavem (I130)

Otázka: složí některá konfigurace kostry kola (`scripts/archive/kostra.py`: 384 zařízení × otočení po řádku / slově knihy / písmenu × každý krok vstupního kruhu × 13 podob švu × písmeno smí psát nic ano/ne × `p`/`f`, `r`/`s` sloučené ano/ne × každý start) některé z 300 čtení latinky pod šipkou na f66r (slovo 1: 15, slovo 2: 4, slovo 3: 5) do nápisu `otcheodaiin chty ykeeschem` / `ykeischem`, slovo latinkou → slovo nápisu, s klíčem písmeno → jiná položka? Nuly (3 zamíchaná kola, 5 náhodných cílů) se počítají jen při zásahu rukopisu.

**Výsledek: ne.** 0 z 2 950 272 konfigurací nápis nesloží z žádného čtení pro žádný cíl, 0 hledání nedokončených; u 64 524 konfigurací se část čtení nevejde (víc různých písmen než položek, které píšou). Kontrola: zasazený nápis nalezen 14 011×, minut 0×, v 1 004 větvích zasadit nešlo. Patro 0 kostry (tabulka švu, `seam_constraints.py`, 30 výpisů × 4 způsoby nastavení): celé slovo jako jednotka odříznuté ve všech 120 rodinách aspoň v 1 z 5 rozdělení (81 v 5 z 5), kontrola prošla 115 ze 120; písmeno 0 ze 120 při slepé kontrole.

**Meze:** čtení latinky nejisté; homofony, dvě cesty po kole a jiné jednotky mimo test; nápis nemusí být přepis; kombinace pokrytá Rosettou (I129: `uen mue clef`, kruh 2, řez 2/3, bez švu) tu vynechaná, Rosetta 715 ze 715 kusů, 0 zásahů.

**Soubory:** `scripts/archive/kostra_inscription.py`, `scripts/archive/kostra_inscription_report.py`, `data/results/2026-10-16_kostra_inscription/kostra_inscription_run.txt`, `data/results/2026-10-17_kostra_inscription_report/kostra_inscription_report_run.txt`, `scripts/archive/seam_constraints.py`, `data/pool/lamac_seamc_*_run.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I130.

### Nápis latinkou na f66r kostrou kola, čtení písmeno po písmenu (I131)

Otázka: jako I130, ale se čteními, která RemoteFox nadiktoval po místech: slovo 1 `[uacdj][ea][nu]`, slovo 2 `m[uv][os]` (přeškrtnutá nula spíš ne), slovo 3 `[gca][lI][ea][fp]`. Sada main 1 920 čtení → 41 vzorů rovnosti (klíč neznámý, rozhoduje jen, kde stojí stejné písmeno); sada abbr: nula jako zkratka za 1 až 3 neznámá písmena (`m[uv]` + Z / ZY / ZYX, neznámé písmeno smí být kterékoli, mimo injektivitu), 2 880 čtení → 123 vzorů. Módy: po slovech (slovo → slovo nápisu) a slitě (celé čtení proti celému cíli). 384 zařízení, vše ostatní jako I130, včetně kombinace, kterou I130 nechávala Rosettě.

**Výsledek: ne.** 0 z 11 801 088 konfigurací (2 sady × 2 módy × 2 950 272) nesloží nápis z žádného vzoru pro žádný cíl, 0 hledání nedokončených; u 548 928 konfigurací se část vzorů nevejde (po slovech 125 796, slitě 148 668 na sadu). Kontrola: zasazený nápis nalezen 55 916×, minut 0×, 3 988 větví bez zasazení; kontrolní úloha 39/39. Slova proti dobovým textům (12 jazyků, jednorázové měření bez scriptu): slovo 1 a 2 existují skoro v každém jazyce, třídí jen slovo 3 (`clef` 12× ve střední francouzštině, „klíč“; ostatní čtení nikde nebo šum).

**Meze:** klíč písmeno → jedna položka; homofony, dvě cesty po kole a jiné jednotky mimo test; nápis nemusí být přepis; substituční tabulka párů z prstenců 1 a 3 (`kostra_p4s`) se počítá.

**Soubory:** `scripts/archive/kostra_inscription_variants.py`, `scripts/archive/kostra_inscription_report.py --variants`, `data/results/2026-10-17_kostra_inscription_variants/kostra_inscription_variants_run.txt`, `data/results/2026-10-17_kostra_inscription_variants_report/kostra_inscription_variants_report_run.txt`, `data/results/2026-10-17_kostra_p4v/kostra_p4v_jobs.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I131.

### Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)

Otázka (RemoteFox 17. 10.: písař si nevymyslel víc než pár tichých písmen, třeba samohlásky): pozná patro 3 kostry (`kostra_alphabet`, latinka na řadě sedmnácti po abecedě, bigramový Viterbi) zasazený text, ve kterém písař samohlásky vůbec nepíše? Detektor s tichou sadou (`--silent vowels`, `Language(silent="vowels")`: třídy `a e i o u` středověkého skládání) se učí na stejně upravených dobových textech; kontrola: latinka bez samohlásek zašifrovaná zařízením `k2c23copy4wholernearest`, skupina 2 až 4, podoba B, otočení po slově, bez prázdných písmen. Předpověď (zapsaná před měřením): se sadou projde aspoň 10 ze 13 švů, bez sady ne. Kalibrace: pozná detektor bez sady jako jazyk text, ze kterého samohlásky vypadávají jen občas?

**Výsledek: platí.** S tichou sadou samohlásek kontrola prošla ve 12 ze 13 podob švu (písmen správně 31 až 57 %, bity na lichých stránkách 2,76 až 3,26 proti nejnižší nule 2,90 až 3,43; neprošlo `seamrevov80`, 45 % písmen, odstup od nuly ruky pod 0,05). Bez sady tentýž zasazený text neprošel v žádném ze 4 změřených švů (písmen správně 2 až 13 %). Kalibrace na 4 000 písmenech latiny drženě stranou: oba detektory bez sady drží text jako jazyk i při vypadávání každé samohlásky s pravděpodobností 0,1 / 0,3 / 0,6 (odstup od 5% kvantilu nul trigram +1,16 / +0,96 / +0,69, bigramy patra 3 +0,95 / +0,85 / +0,72 proti +1,24 / +0,99 bez vypadávání) a i bez všech samohlásek (+0,29 / +0,59); se sadou při úplném vypuštění +0,38 / +0,30. Řídké vypadávání tedy sadu nepotřebuje, plné vypuštění rozbije čtení písmen bez sady, ne samotný detektor jazyka.

**Meze:** kontrola na jednom zařízení, jedné skupině a podobě, jen latina a dosah `nearest`; běh bez sady jen 4 ze 13 švů (zkrácený); kalibrace jedna latina, jedno okno a jedno semínko na pravděpodobnost; jiné sady (nejčastější písmena `top<N>`) neměřeny.

**Soubory:** `scripts/language_model.py` (`silent`), `scripts/archive/kostra_alphabet.py` (`--silent`, `--control-silent`), `scripts/archive/analysis/silent_vowels_calibration.py`, `data/results/2026-10-16_kostra_alphabet/2026-10-18_kostra_alphabet_silent_vowels/kostra_alphabet_silent_vowels_run.txt`, `data/results/2026-10-16_kostra_alphabet/2026-10-18_kostra_alphabet_silent_none/kostra_alphabet_silent_none_run.txt`, `data/results/2026-10-18_silent_vowels_calibration/silent_vowels_calibration_run.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I132.

### Kontroly pater kostry v abecedě jednotek (I139)

Otázka: najdou patra kostry zasazenou šifru i po přechodu na čtení znaků podle kanonu (`sh` = `e` + `s`/`r`/`d` + `e`, znak v lavici `e` + X + `e` v otevřeném pořadí, rodina `a` jeden znak, holé `c` načatá lavice, `t`/`k` a `p`/`f` zvlášť; `q` se nechává), se slovem otevřeného textu jako skupinou navíc a s mírou patra 2 bez pokuty za nerozsekané slovo (bity jen nad rozsekanými písmeny, pokrytí pod 0,5 = neměřeno)? Kontrola = text zašifrovaný známou konfigurací, patro ho musí poznat; zařízení `k2c23copy4whole`, skupina 2 až 4, podoba B, 13 podob švu.

**Výsledek: platí.** Patro 1 (otisky) prošlo ve všech 13 větvích pro otočení po slově i po písmenu (síla 11 až 12 %, stejná jako ve starém čtení). Patro 2 (rozvinutí na místa kola, míra v2 bez pokuty) prošlo ve 13 ze 13: zasazený text 3,23 až 3,93 bitu na písmeno proti nulám 4,02 až 4,54, síla 100 % (jedna větev 75 %). Patro 3 (latinka na řadě, Viterbi) prošlo v 10 ze 13: zasazený text čte 44 až 57 % písmen správně a bity leží pod všemi nulami; neprošly tři větve (7 %, 33 %, a 44 % nad jednou nulou). Ve starém čtení prošlo patro 3 v 7 až 8 ze 13 (I132). Patro 1 odřízne jen 11 až 12 % špatných kroků (to je ta síla), takže se jako síto vynechává; do fronty jdou za hrubou sílu patro 2 nad všemi konfiguracemi (`--all`, 3 072 úloh, přípona `_sb`) a za ním patro 3 (1 776 úloh, bez tří větví švu, jejichž kontrola neprošla).

**Meze:** jedno zařízení v kontrole; pokrytí zasazeného textu je 1,0, o pokrytí rukopisu to neříká nic; síla patra 1 je malá jako dřív. Patro 2 jen zužuje, čte až patro 3.

**Soubory:** `scripts/archive/kostra.py`, `scripts/archive/kostra_fingerprints.py`, `scripts/archive/kostra_unwind.py`, `scripts/archive/kostra_alphabet.py`, `scripts/archive/fingerprints.py`, `tests/archive/test_fingerprints_units.py`, `tests/archive/test_kostra_unwind.py`, `data/results/2026-10-16_kostra/2026-10-20_kostra_checks_units/kostra_checks_units_run.txt`, `data/results/2026-10-16_kostra_p1/kostra_p1_jobs.txt`, `data/results/2026-10-18_kostra_p2v2/kostra_p2v2_jobs.txt`, `data/kostra_p3v2_jobs.txt`, FAKTA I139.

### Skóre s2 hrubé síly nevidí částečnou šifru (I140)

Otázka: najde stupeň 1 hrubé síly se skórem s2 (bity na kus včetně ceny zahozeného kusu, pořadí podle menšího ze zisků nad nulou a nad čtením bez kola) zasazený program, který v otočení píše jen část kusů rukopisu, jak to dělají vítězové na rukopisu? Kontrola = latina zašifrovaná programem `k2 opposite prev proj_above + prev prev proj_below` (dál A), 6 stránek ruky 23, střípek 1 492 programů, 20 000 tahů; podíl F kusů jsou cizí kusy rukopisu, které program v otočení nenapíše: buď nahradí písmeno (replace), nebo se vloží mezi písmena a text zůstane celý (insert).

**Výsledek: platí, s2 je na částečnou šifru slepé.** Replace F 0,4: A rank 1 z 60 (vs single +0,164, 10/16 písmen klíče); F 0,5: rank 5 z 59 a 4 z 61 (prevword); F 0,7: rank 20 z 62 (otočení na stránku), 38 z 60 (prevword), indikátor useknutý limitem (z řádků 32 z 63), druhý stupeň vrátí 6/16 písmen a nic nečte. Insert F 0,7 (useknuto po 7 200 s): z řádků rank 2 z 47 a 2 z 62; v podobě rukopisu s2 rank 2 z 48 (zisk +0,062, vs single +0,339), s3 rank 1 z 16 (zisk +0,297). Proč: zahozený kus stojí D = 3,919 bitu; A píše v otočení 0,185 kusů a má 3,898 bitu na kus (nula 3,921), tabulkový `k2 quarter proj_above` píše 0,837 kusů a má 3,715 (nula 3,797), protože krátký pokrytý kus s volným klíčem stojí jen o ~0,2 bitu míň než D. Pravý program, který píše méně než (D − 3,715) / (D − 3,289) ≈ 0,32 kusů v otočení, tedy nevyhraje ani s pravým klíčem (3,289 = písmena na napsaný kus s pravým klíčem); A na rukopisu píše v otočení 0,112 (stránka) a 0,181 (prevword) kusů. Žíhání řídký signál nedohledá: pravý klíč 3,924 bitu na kus, žíhaný 3,898 (lepší skóre než pravda), 10/16 písmen, 20 000 i 200 000 tahů stejně. Plant měl navíc špatný tvar: jedno latinské slovo na slovo rukopisu dává 18,68 glyfu na slovo proti 4,61 v rukopisu (4,52 u prevword); v podobě rukopisu (délky slov v kusech, jeden latinský proud přes hranice slov) 7,64 při F 0 a 5,91 při F 0,7.

**Důsledek:** všechny rodiny s2 na rukopisu jsou **slabé** a nic nevylučují: otočení jednou na stránku `cap1` a `cap2`, indikátor + krok `k0` až `k3`, `km1`, `km2` a jejich `rev`, otočení z posledního znaku předchozího slova `k0`, `k1`, `km1` a jejich `rev` (20 rodin, každá 180 střípků hotových; nejlepší vs single: stránka +0,125 (`cap1`) a +0,111 (`cap2`), indikátor +0,138 až +0,160, prevword +0,186 až +0,200; žádný program na prahu čtení +0,40). Zápisy, které z nich vyvozovaly „nic nepřečetlo“, jsou opravené ([hrubá síla](distributed/rodiny/hruba_sila.md)).

**Meze:** jeden zasazený program, latina, 6 stránek, jeden střípek; F = podíl cizích kusů je model písaře, ne měření; dva běhy insert useknuté (pořadí spočítané z řádků, které stihly).

**Soubory:** `scripts/archive/lamac_hruba.py`, `scripts/archive/hruba_score_summary.py`, `scripts/archive/hruba_s2_family_best.py`, `data/hruba_s2_controls_run.txt`, `data/results/2026-10-19_hruba_old/2026-10-20_hruba_s2_diag/hruba_s2_diag_run.txt` (rozbor bitů, tvar plantu, pokrytí podle F, řídké žíhání; skripty diagnostiky nejsou v repu), `data/results/2026-10-19_hruba_old/2026-10-20_hruba_score_summary/hruba_score_summary_run.txt`, `data/results/2026-10-19_hruba_old/2026-10-20_hruba_s2_family_best/hruba_s2_family_best_run.txt`, [rodina hrubá síla](distributed/rodiny/hruba_sila.md), FAKTA I140.

### Skóre s3b proti zamíchanému textu najde částečnou šifru (I141)

Otázka: najde skóre s3b zasazenou částečnou šifru v podobě rukopisu? **s3b** = zisk na napsaný kus: písmena na kus, který program v otočení napíše, proti nule s týmiž kusy přeskupenými do buněk se stejným obsazením (od nejčastějšího typu kusu, každý do náhodné buňky, kam se vejde); zahozené kusy jsou v obou stejné, takže se pokrytí vyruší. **nsh** = týž program na textu se slovy zamíchanými přes řádky; řadí se podle rank = min(zisk, zisk − zisk na zamíchaném textu). **msh** = plant v podobě rukopisu (délky slov v kusech z rukopisu, jeden latinský proud přes hranice slov), insert F = podíl cizích kusů vložených mezi písmena. 18 stránek ruky 23, latina, `cap1`, střípek 1/75. Program A = `k2 opposite prev proj_above + prev prev proj_below`, k3 = `k3 prev whole + next next proj_above`. Kód: commity 0a6d2236, 830ba1ab, e2f5a6be, 88fa76e5.

| kontrola | zapsané kusy | plant | nejlepší jiný program | písmena |
|---|---|---|---|---|
| otočení na stránku, F 0, A | 17 334 | rank 1 z 50, +0,587 | +0,053 | 16/16 |
| otočení na stránku, insert F 0,8, A | 3 426 | rank 1 z 44, +0,236 | +0,038 | 12/16 |
| prevword k0, insert F 0,8 + 4 % chyb, A | 3 343 | rank 1 z 45, +0,234 | +0,045 | 12/16 |
| prevword k0, insert F 0,8 + 4 % chyb, k3, `--min-cover 0.2` | 5 104 | rank 1 z 70, +0,478 | +0,090 | 17/19 |
| indikátor k0, insert F 0,8 + 4 % chyb, A | 3 243 | rank 1 z 45, +0,211 | +0,054 | 11/16 |
| indikátor k0, insert F 0,8 + 4 % chyb, k3, `--min-cover 0.2` | 4 619 | rank 1 z 61, +0,447 | +0,063 | 16/19 |

Medián ostatních programů −0,003 až −0,009. π-nula (místa kola permutovaná v řadě, 20 losů) na nejvyšším outlieru rukopisu ze s3 (`k2 prev proj_above + next opposite proj_below`, prevword k0, 2 225 kusů): pravé kolo −0,017, permutace −0,041 až +0,034, medián +0,002.

**Výsledek: platí pro kontrolu** (s3b najde částečnou šifru tvaru rukopisu na prvním místě, o +0,16 až +0,53 nad každým jiným programem; s2 ne, I140); **rukopis bez verdiktu**, otočení na stránku viz I143, prevword běží. Práh pro druhý stupeň: rank ≥ +0,15 při 18 stránkách (jiné programy ≤ +0,09, řídký plant ≥ +0,23); kandidát nad ním pak π-nula, čtení (`cap1` i `cap2`) a opakování na druhé půlce rukopisu.

**Meze:** dva zasazené programy, latina, jeden střípek; klíč se při F 0,8 vrací jen zčásti (12 ze 16); program A by na rukopisu zapsal jen 638 kusů (6 stránek), proto 18 stránek; nsh šev mezi slovy ničí, šev kontroluje až π-nula; nula je slepá k otočení (typ kusu jde do jedné buňky při všech otočeních); programy jiných startovních prstenců kontrolu nemají; hlavní běh žíhá jen programy s pokrytím ≥ 0,4.

**Soubory:** `scripts/archive/lamac_hruba.py` (`--score s3`, `--null-text shuffled`, `--plant-shape manuscript`, `--max-cover`), `scripts/archive/hruba_score_summary.py`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_s3b_controls/hruba_s3b_controls_run.txt`, [rodina hrubá síla](distributed/rodiny/hruba_sila.md), FAKTA I141, N26.

### Patro 2 kostry na malé mřížce, skupina 2 až 4 (I142)

Otázka: rozvine se rukopis na místa kola některým zařízením kostry (skupina 2 až 4 písmen na slovo, podoba B, otočení po slově, malá mřížka `_s8`: 5 podob švu, kroky 0 až 4, 17, 34, 51, 5 nul) lépe než na zamíchaných kolech? Míra v2: konfigurace je měřená, když rozseká aspoň 0,5 slov rukopisu, a vystupuje, když je měřená a má méně bitů na písmeno než každá nula. Součet z checkpointů rodiny `kostra_p2v2_s8_g24` po jednom.

**Výsledek: nerozhodnuto, nic měřitelného.** 512 z 512 dílů hotových (256 zařízení), 334 z 512 větví nemá dost píšících položek, 1 530 konfigurací rukopisu; nejvyšší pokrytí 0,4665 (`k2c34copy3proj_belowrnearest`, bez švu, krok 0), žádná konfigurace nedosáhla 0,5, takže měřená není žádná a „vystupuje“ 0. Souhrnné řádky dílů je přesto značí „ruled out“ (1 206, kontrola švu prošla) nebo „weak“ (324, kontrola neprošla), protože souhrn pokrytí nebere v úvahu; obě skupiny jsou neměřené. Kontroly švů v dílech: 220 ze 476 prošlo. Počty „stands out“ ve výpisech se jménem `g2-4` patří jiným rodinám (stará patra `lamac_kostra_p2_*` s mírou v1, stará mřížka p2v2 bez tagu `_s8`, spojená zařízení `kostra_p2v2_join_*`), ne téhle.

**Meze:** mřížka o skupině 2 až 4 nerozhodne: zařízení rozsekají nejvýš 0,4665 slov rukopisu; jen podoba B, otočení po slově, 5 nul (p nejméně 1/6); patro 3 nad tím nemá co číst.

**Soubory:** `scripts/archive/kostra_unwind.py` (`verdict_v2`, `print_summary`), `scripts/archive/kostra_p2v2_s8_g24_summary.py`, `data/results/2026-10-18_kostra_p2v2/2026-10-20_kostra_p2v2_s8_g24_summary/kostra_p2v2_s8_g24_summary_run.txt`, `data/results/2026-10-18_kostra_p2v2/kostra_p2v2_jobs.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I142.

### Kolo otočené jednou na stránku rukopis nepřečte, skóre s3b (I143)

Otázka: přečte některý program kola, otočený jednou na stránku (nejlepší posun stránky plus pořadí řádku), rukopis nad prahem druhého stupně? Skóre s3b, řazení rank = min(zisk, diff), 18 stránek ruky 23, `cap1`, 9 jazyků po 100 střípcích (899 z 900 dojelo), programy s pokrytím ≥ 0,4. Programy, kterým na otočení nezáleží (`turn_matters` false, pevná tabulka), o otočení nic neříkají, proto se řadí bez nich; uvedeno obojí.

| | programů | medián | MAD | p99 | max | na +0,15 |
|---|---|---|---|---|---|---|
| všechny | 30 953 | −0,013 | 0,020 | +0,055 | +0,175 | 2 |
| bez tabulek | 27 016 | −0,017 | 0,023 | +0,055 | +0,145 | 0 |

Ty dva nad +0,15 jsou tabulky: kastilština `k4 facing prev proj_above` (+0,175) a střední angličtina `k2 opposite proj_above` (+0,172). Nejvyšší program s otočením: střední francouzština `k3 above opposite proj_below + above facing whole` +0,145 (1 364 kusů, lexikon 0,01). Jazyky bez tabulek: max +0,079 až +0,145, p99 +0,045 až +0,064. Kontroly: F 0 9 z 9 rank 1 (+0,270 až +0,468), insert F 0,8 rank 1 z 44 (+0,236).

Homofony: plant A s cap2 klíčem (`e i u a` po dvou buňkách, 12 písmen na 16 buňkách), insert F 0,8, latina, 18 stránek. Hledání `cap1` rank 1 z 43 (+0,145, nejlepší jiný +0,021), `cap2` rank 1 z 43 (+0,121, jiný +0,036). Řazení jen `cap1` tedy homofonní šifru najde aspoň tak dobře jako `cap2`; plant je ale těsně pod prahem +0,15.

**Výsledek: ne** pro otočení jednou na stránku bez homofonů a s pokrytím ≥ 0,4 (kontroly prošly, nic na prahu); pro homofonní šifru jen **slabé** (její plant při F 0,8 dává +0,145 < +0,15).

**Meze:** programy s pokrytím pod 0,4 nežíhané (doplněk 0,2 až 0,4 je připravený); kontrola insert jen latina a program A; jeden plant s homofony; stupeň 1 klíč nevrací (písmena plantu s homofony 0 a 1 z 12).

**Soubory:** `scripts/archive/hruba_s3b_family_check.py`, `scripts/archive/hruba_cap2_plant_try.py`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_s3b_page_check/hruba_s3b_page_check_run.txt`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_s3b_cap2_plant/hruba_s3b_cap2_plant_run.txt`, [rodina hrubá síla](distributed/rodiny/hruba_sila.md), FAKTA I143.

### Patro 2 kostry, míra v3, zařízení k2c23copy4wholernearest (I144)

Otázka: rozvine se rukopis zařízením `k2c23copy4wholernearest` (skupina 2 až 4, podoba B, malá mřížka `_s8`, 40 konfigurací) líp, než totéž zařízení rozvine text se slovy zamíchanými přes řádky, a líp než 5 zamíchaných kol? Míra v3: d = bity na rozsekané písmeno textu minus totéž na zamíchaném textu; měřeno při rozsekání aspoň 1 294 slov; vystupuje, když je měřeno a d je pod d každého nulového kola. Dno = týž běh na zamíchaném textu (`--text shuffled`), kontrola s nulami v zasazeném textu F 0 a F 0,25 (`--plant-nulls`).

**Výsledek: ne** pro toto zařízení a mřížku. Nejlepší d rukopisu −0,080 (krok 3, šev dozadu), nejlepší z každého nulového kola −0,100 až −0,078, p 0,83. Dno: d −0,014 až +0,068, medián +0,005. Rukopis leží pod dnem (pod −0,014 ve 21 ze 40 konfigurací), ale stejně hluboko jdou nulová kola na rukopisu (31 ze 40 minim): posun pod dno nese pořadí slov rukopisu přes švy, ne přiřazení položek kola. Kontroly F 0 a F 0,25 prošly v 5 z 5 švů, síla 100 %.

**Meze:** 5 nulových kol (p nejméně 1/6); jedno zařízení; malá mřížka (kroky 0 až 4, 17, 34, 51, švy 100 %); zbylé díly rodiny běží. Pokrytí tohoto zařízení na nastavení nezávisí, měří se jen přiřazení položek. „Stands out“ u kroku 0 se švem je shoda s nulovými koly na 3 místa (šum plovoucí čárky), ne nález. Zasazený text má delší slova než rukopis (5,8 proti 3,55 znaku), kontrola je o něco snazší.

**Soubory:** `scripts/archive/kostra_unwind.py` (`--measure v3`), `data/results/2026-10-16_kostra/2026-10-21_kostra_p2v3_k2c23copy4wholernearest/kostra_p2v3_k2c23copy4wholernearest_run.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I144.

### Patro 2 kostry, zařízení spojené z kusů (I133)

**Staženo 19. 10. 2026** ([FAKTA N20](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test chtěl část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četl rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka: rozvine se rukopis na místa kola zařízení `k4c23copy3proj_abovernearest` (vstupní kruh 4, řez 2/3, opis z kruhu 3, průmět nad, nejbližší položka), skupina 2 až 4, podoba B, otočení po slově, bez prázdných písmen, lépe než na 19 zamíchaných kolech? Míra v2, max-statistika přes všechny konfigurace zařízení; shard počítaný ve 336 kusech, `kostra_p2v2_join` je spojí a ověří úplnost.

**Výsledek: neměřitelné.** Míra v2 dává nerozsekanému slovu pevnou pokutu a zařízení rozseká nejvýš 0,173 slov rukopisu (medián konfigurací 0,061), takže bity jsou z většiny konstanta stejná na pravém i zamíchaném kole a p i odstup měří šum; kontroly mají pokrytí 1,000 jen proto, že zasazený text šifruje samo zařízení (`data/kostra_p2v2_coverage_run.txt`). Čísla: 336 kusů, 6 032 konfigurací, 58 kroků, žádná nechybí ani není dvakrát. Bez kroku 0: nejlepší konfigurace rukopisu 4,985 bitu na písmeno, nejlepší nuly 4,904 až 5,021, 11 z 19 nul ≤ rukopis, p 0,60, odstup −0,081; s krokem 0 p 0,55, odstup −0,269. Jednotlivě pod všemi svými nulami 30 z 6 032 konfigurací, náhodou se čeká kolem 302. Kontroly 13 ze 13, nejmenší odstup 1,537 bitu, síla 1,00.

**Průběžný stav (19. 10.):** spojeno 24 dělených shardů (včetně tohoto), 2 465 kusů, 44 192 konfigurací, každý úplný; všech 24 neměřitelné, nejlepší pokrytí 0,008 až 0,477 (2 pod 0,05, 14 v 0,05 až 0,15, 6 v 0,15 až 0,30, 2 v 0,30 až 0,48; nejvýš `k2c23copy4wholernearest` a `k2c34copy4wholernearest`, skupina 2 až 4, podoba A). Kontroly 123 ze 123, síla 1,00, všechny s pokrytím 1,000. Patro 2 a patro 3 mírou v2 jsou zastavené do dopředné brány (`scripts/archive/kostra_gate.py`: pokrytí rukopisu proti prahu z kontroly s 5 % šumu, tvar v 36 měrách); brána nepustí žádné zařízení, viz [I135](#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135).

**Přepočet 19. 10. (čtení podle kanonu):** patro 2 i pokrytí výše jsou čtené se `sh` jako samostatným glyfem a lavicí s vysokým znakem jen v pořadí `kee`, v rozporu se zadáním (TODO, RemoteFox 11., 16. a 19. 10.: lavice se znakem X = `e` + X + `e` v libovolném pořadí, `sh` = X z `s`/`r`/`d`, všechna čtení jako alternativy, řeší je parser). Pokrytí deseti nejlepších zařízení z `data/kostra_p2v2_coverage_run.txt` (otočení po slově, krok 1, bez švu, `e0`): staré 0,331 až 0,468, nové 0,362 až 0,501 (`k2c34copy4wholernearest` A 0,468 → 0,501; slova se `sh` 0 → 389 z 1 252). Na zamíchaném kole (5 losů) je pokrytí u 9 z 10 zařízení **přesně stejné** jako na pravém, ve starém i novém čtení (jediná výjimka `k4c23copy3first1rnearest` A: 0,396 proti nule 0,331, rozpětí 0,231 až 0,396). Pokrytí je tedy vlastnost tvaru kostry (které kusy zařízení vůbec píše, skupina 2 až 4), ne uspořádání kola, a o obsahu kola nic neříká; verdikt **neměřitelné drží**.

**Meze:** míra v2 rozhoduje jen tam, kde zařízení rozseká podstatnou část rukopisu; tady 0,173 a níž, u 24 spojených nejvýš 0,477, ve všech 797 zařízeních patra nikde 0,50 a víc. Kontrola zasazeným textem to nezachytí, protože má pokrytí 1,000. Jen otočení po slově a bez prázdných písmen; 19 nul, nejmenší možné p 0,05.

**Soubory:** `scripts/archive/kostra_canon_sh.py`, `data/results/2026-10-19_kostra_canon_sh/kostra_canon_sh_run.txt` (přepočet čtení), `scripts/archive/kostra_p2v2_join.py`, `scripts/archive/kostra_unwind.py` (`--measure v2`), `scripts/archive/kostra_p2v2_coverage.py`, `data/results/2026-10-18_kostra_p2v2/2026-10-18_kostra_p2v2_join/kostra_p2v2_join_run.txt`, `data/kostra_p2v2_join_*_run.txt`, `data/kostra_p2v2_coverage_run.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I133.

### Patro 2 kostry s dosahem nearest nenechá stát nic (I134)

**Staženo 19. 10. 2026** ([FAKTA N21](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test chtěl část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četl rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka: kolik konfigurací zařízení se stavem s dosahem „nejbližší položka“ nechá patro 2 (míra v2, otočení po slově, bez prázdných písmen) stát pro patro 3? Spočítáno z checkpointů patra 2 po jednom (celé shardy i spojené kusy) pro každý řádek patra 3.

**Výsledek: neměřitelné.** Z 358 hotových ze 370 shardů nestojí žádná konfigurace (0 konfigurací, 0 podob švu ke kontrole), ale to neznamená, že patro 3 s dosahem nearest nemá co číst: ze 797 zařízení patra 2 nemá 626 žádnou měřitelnou větev, 62 má nejlepší pokrytí pod 0,05, 63 v 0,05 až 0,15, 31 v 0,15 až 0,30, 15 v 0,30 až 0,50 a žádné 0,50 a víc (`data/kostra_p2v2_coverage_run.txt`), takže míra v2 tu měří hlavně pevnou pokutu za nerozsekaná slova. Patro 3 mírou v2 je zastavené do dopředné brány (`scripts/archive/kostra_gate.py`), ta nepustí žádné zařízení, viz [I135](#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135). Pro srovnání po patře 1 s dosahem „další položka“ nebo čtením přes kruh 4 (jen zařízení se stavem): ze 575 hotových z 1 090 shardů stojí 124 991 konfigurací, z nich 8 487 „blízko“; patro 3 nad nimi by stálo odhadem 35 804 jádro-hodin na sadu tichých písmen (2 431 jen nad „blízko“), proto napřed patro 2 i nad nimi.

**Meze:** pokrytí rukopisu nejvýš 0,479 v celém patře, kontrola s pokrytím 1,000 to nevidí; 12 shardů patra 2 nedoběhlo a jsou zastavené; jen otočení po slově, bez prázdných písmen (`e0`); zařízení bez stavu patro 2 neměří, patro 3 je nedostane.

**Soubory:** `data/results/2026-10-18_kostra_p3v2/estimate_cost.py`, `data/kostra_p2v2_coverage_run.txt`, `data/results/2026-10-18_kostra_p3v2/estimate_cost_run.txt`, `data/results/2026-10-18_kostra_p3v2/ready_shards.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I134.

### Dopředná brána kostry nepustí žádné zařízení (I135)

**Staženo 19. 10. 2026** ([FAKTA N22](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test chtěl část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četl rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka: napíše zařízení kostry vůbec slova rukopisu, a když ano, má jeho šifra tvar knihy? 384 zařízení × podoba A a B × sloučení `p`/`f`, `r`/`s` ano/ne = 1 536 běhů; otočení po slově, bez švu, skupina 2 až 4 písmen na slovo, `q` sejmuté. Pokrytí = podíl slov rukopisu, která se rozsekají na kusy jednoho nastavení (`one`) nebo libovolných (`any`); práh = pokrytí vlastní zasazené šifry s 5 % zašuměných glyfů minus 0,10. Tvar = stará francouzština zašifrovaná zařízením (40 stran formy, 3 kroky) v 36 měrách proti rozsahům z třetin rukopisu; nula = zamíchané kolo, 2×. Projde (IN), když je pokrytí nad prahem a tvar aspoň 18/36 a nad oběma nulami; jen to jde do pater 1 až 3.

**Výsledek: ne.** IN 0 z 1 536 běhů, 0 z 384 zařízení. 280 běhů nemá dost píšících položek pro 20 písmen; 1 202 nenapíše 16,2 až 100,0 % slov rukopisu (pokrytí pod prahem); 54 projde pokrytím (0,760 až 0,969), ale tvar má 4 až 9 z 36 při nulách 2 až 10 a stropu rukopisu 36/36. Všech 54 je průmět sousedního prstence (`proj_above`/`proj_below`, řez 3/4): krátký libovolný kus, který napíše cokoli; z nich 26 s pokrytím 0,902 až 0,969 (tvar 4 až 8). Nejlepší tvar vůbec 20/36 (`k4c34copy3last2`, podoba B, sloučeno, nuly 11 a 12) při pokrytí 0,135; tvar ≥ 18 má 8 běhů, všechny s pokrytím nejvýš 0,174. Nad oběma nulami je tvarem 478 z 1 256 běhů se zasazením. Patra 1 až 3 nad těmito zařízeními nemají co měřit; I133 a I134 zůstávají neměřitelné (pokrytí patra 2 nejvýš 0,479). Pokrytí slov je přitom vlastnost tvaru kostry (skupina 2 až 4, kusy, které zařízení píše): u nejlepších zařízení je na zamíchaném kole přesně stejné (I133, přepočet 19. 10.), takže z něj o obsahu kola nic neplyne; uzavřené jsou tyto tvary kostry, ne kolo.

**Staré čtení a mřížka** (`sh` jako glyf, lavice jedním pořadím, skupina 2 až 4), v rozporu se zadáním (TODO, RemoteFox 11., 16. a 19. 10.); **přepočet 19. 10.** na vzorku 20 běhů (`k4c34copy3last2` A, B, B sloučeno; průměty řezu 3/4; deset nejlepších zařízení patra 2) se čtením podle kanonu (`--sh bench --bench-order open`): IN 0 z 20 ve starém i novém čtení, pokrytí vzroste o 0 až 0,033 (nejvýš `k2c34copy4wholernearest` A 0,468 → 0,501 při prahu 0,675), tvar se pohne o −2 až +3 měry (`k4c34copy3last2` B sloučeno 20 → 22/36, pokrytí 0,137). Pokrytí skutečného kola proti nule (zamíchané kolo, 5 losů, otočení po slově, krok 1): u 9 z 10 nejlepších zařízení stejné na desetinu promile, staré i nové čtení (I133). Celá brána v novém čtení s mřížkou skupin je samostatný běh (I135v2).

**Meze:** jen otočení po slově, bez švu, klíč `e0` (tiché písmeno `e1` jen u zařízení bez položek píšících při každém nastavení). Pokrytí `any` je horní mez i pro otočení po písmenu: OUT na pokrytí drží pro všechna otočení až na 6 běhů průmětu `proj_below` (řez 3/4), kde `any` práh přesáhne; ty mají tvar 7 až 11/36. Tvar jen na 40 stranách formy a 3 krocích, jen francouzština. Práh tvaru 18/36 je volba (polovina měr), ne kalibrace; zasazená šifra téže rodiny dává proti rukopisu 5/36 (I127).

**Soubory:** `scripts/archive/kostra_gate.py`, `scripts/archive/kostra_gate_summary.py`, `tests/archive/test_kostra_gate.py`, `scripts/archive/kostra_canon_sh.py`, `data/results/2026-10-19_kostra_canon_sh/kostra_canon_sh_run.txt` (přepočet čtení), `data/results/2026-10-19_kostra_gate/kostra_gate_run.txt`, `data/results/2026-10-19_kostra_gate_summary/kostra_gate_summary_run.txt`, `scripts/archive/kostra_p2v2_coverage.py`, `data/kostra_p2v2_coverage_run.txt`, [rodina kostra](distributed/rodiny/kostra.md), FAKTA I135.

## 13. Generátory a síto faktů


### Slotový stroj s obsahem nedosáhne tvaru rukopisu (I136)

**Staženo 19. 10. 2026** ([FAKTA N23](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test četl rukopis jedním čtením na knihu a skládal slovo z pevných sad; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka: napíše nějaký malý stroj, který nese otevřený text (stará francouzština), text tvaru rukopisu, když slovo skládá jako předpona + jádro + koncovka ze sad, písmena volí jádro (se skupinou i koncovku nebo předponu) a šev, místo v řádku a stránka nastavují zbytek? Žíhání nad 16 parametry proti 36 měrám s rozsahy z tréninkové půlky knihy (24 měr řídí, 12 odložených), strop = liché stránky 34/36; kolo 1 se 13 parametry, kolo 2 navíc jednotka slovo, kolísání `e`/`i`, sdružené `qo`/`o` před `k`-jádrem po `-y`/`-n` ([rodina](distributed/rodiny/stroj_slotovy.md)).

**Výsledek: ne.** Proti rukopisu kolo 1 10 až 16 měr z 36 (medián 14, 24 seedů po 600 tazích), kolo 2 12 až 20 (medián 15,5); nejlepší 20/36 = 16/24 řídících + 4/12 odložených, pokrytí slov 0,952 (jednotka slovo, 100 jader, šev kola 0,8, koncovka podle písmene, sdružené `qo`/`o`, kolísání 0,1, nastavení po stránce). Proti rozsahům z knihy se zamíchanými glyfy uvnitř slov (nula) 12 až 17 a 10 až 17 (medián 13,5 a 14). Kontrola zasazeným strojem: 4 z 8 a 5 z 8 seedů dojde na ≥ 30/36 (až 35), medián všech měr 28,5 a 32. Blokuje ve všech 24 seedech kola 2: čtyři nejčastější jádra pod 0,65 a vazba předpona × koncovka pod 0,62 bitu (24/24), návrat ob jedno 0 proti 1,8 až 2,2 (22), poslední znak předpovídá slovo nad 1,24 (20), shluky častých slov 1,0 proti 1,55 až 1,89 (20), „mimo vzorec“ nad 0,10 (20), deset nejčastějších slov pod 29 % (19), hapaxy pod 57 % (17); v kole 1 navíc `qok` po `-y` a `ok` po `-n` (24/24), klima koncovek a obliba archu (24/24), předpona před `ch`-jádrem (22). Obsah z jazyka dává buď málo opakování, nebo moc pořadí slov (0,13 bitu proti ≤ 0,034); rukopis má strmou hlavu slovníku se shluky a žádné pořadí naráz, a sloty uvnitř slova nejsou nezávislé.

**Meze:** sady jader, koncovek a předpon z tréninkové půlky knihy, z kola jen šev prstenců 1 a 3; jeden jazyk; 600 tahů na seed; 36 měr, odložených 12 dosáhlo nejvýš 6; kontrola prošla jen v části seedů (žíhání uvízne).

**Soubory:** `scripts/archive/wheel_assembly.py`, `scripts/archive/wheel_assembly_summary.py`, `tests/archive/test_wheel_assembly.py`, `data/results/2026-10-19_wheel_assembly/wheel_assembly_run.txt`, `data/results/2026-10-19_wheel_assembly_summary/wheel_assembly_summary_run.txt`, [rodina](distributed/rodiny/stroj_slotovy.md), FAKTA I136.

### Části slov z položek kola: kolo nenapíše víc než zamíchané kolo (I137)

**Staženo 19. 10. 2026** ([FAKTA N24](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test chtěl část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četl rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka (brána nové jednotky „část slova ↔ položka kola“ místo „písmeno ↔ položka“, bez lámání): dá se inventář začátků, jader a koncovek rukopisu (`word_parts.split`, opatrný přepis se sloučenými volnými tvary, podoby A a B zvlášť) poskládat z textů položek kola? Tři úrovně: přesně (volné tvary sloučené na obou stranách), po kanonu abecedy (`canon_alphabet.to_wheel`), kanon nebo dvě sousední položky téhož prstence. Pokrytí slova = podíl tokenů, jejichž každá neprázdná část je v inventáři (horní mez, kolik knihy taková jednotka napíše). Nula: glyfy každého prstence slité, zamíchané a rozdané zpět do položek se zachováním délek (rodina `a` jako jeden znak), 100 losů. Kontrola: rukopis přešifrovaný strojem s touto jednotkou (typ části → položka kola).

**Výsledek: ne.** Celé kolo pokryje slov A 0,334 / 0,336 / 0,485 (přesně / kanon / dvojice) při nule 0,359 / 0,365 / 0,523 (±0,05 až 0,08), B 0,363 / 0,363 / 0,433 při nule 0,402 / 0,406 / 0,477, tedy pod nulou; kontrola 1,000, s 5 % zašuměných glyfů 0,857 až 0,910. Po přihrádkách (kolo, kanon): začátky 4 ze 6 typů (chybí `q`, `qo`), tokenů 0,812 A / 0,673 B; jádra typů 0,032 / 0,026, tokenů 0,431 / 0,601 jen díky jednoznakovým `k`, `ch`=`sh` (nula 0,448 / 0,615); koncovky typů 0,333, tokenů 0,512 / 0,527 (dvojicí 0,880 / 0,689); kolo nenese `kee` (`ckh`, `kch`; 1 206 A, 951 B), `eeo`, `eee`, `pee`, `ke`, `eekee`, koncovky `edy`, `eey`, `ey`. Jediný prstenec nad nulou je 3 (A 0,277 proti 0,151, z 2,2; dvojicí 0,345, z 2,8; B z 1,6), slabé.

**Přepočet 19. 10. (čtení podle kanonu):** čísla výše jsou čtená se `sh` sloučeným do `ch` a lavicí s vysokým znakem jen v pořadí `kee`, v rozporu se zadáním (TODO, RemoteFox 11., 16. a 19. 10.: lavice se znakem X = `e` + X + `e` v libovolném pořadí, `sh` = X z `s`/`r`/`d`, všechna čtení jako alternativy). Přepočet `--sh bench --bench-order open`: celé kolo A 0,303 / 0,305 / 0,387 při nule 0,345 / 0,355 / 0,490, B 0,353 / 0,358 / 0,399 při nule 0,396 / 0,405 / 0,468 (z −0,9 až −1,3), verdikt **ne drží**, kolo je pod nulou víc než dřív. Jádra tokenů (kanon) A 0,290, B 0,489 (dřív 0,431 / 0,601): položky `sh` kola dřív kryly holé `ch` (= `ee`, 1 230 A / 2 090 B tokenů), teď ne, protože `sh` je lavice se znakem. Prstenec 3 A z 2,0 / 1,9 / 2,2, B 1,6 / 1,5 / 1,6. Kontrola 1,000, s 5 % šumu 0,828 až 0,902. Staré čtení se reprodukuje beze změny (`--sh ch --bench-order fixed`, `data/results/2026-10-19_wheel_part_gate_old_reading/wheel_part_gate_old_reading_run.txt`).

**Meze:** rozklad je pevný `word_parts` (šest začátků, patnáct koncovek); jen texty položek, ne poloha ani výpisy programů (`half`, `first2`…); dvojice jen sousedé v prstenci; všechny tři části musí sedět, jinak se slovo nepočítá; tři části neprázdné má jen 0,218 A / 0,281 B tokenů.

**Soubory:** `scripts/archive/analysis/wheel_part_gate.py`, `tests/archive/test_wheel_part_gate.py`, `tests/archive/test_bench_reading.py`, `data/results/2026-10-19_wheel_part_gate/wheel_part_gate_run.txt` (kanon), `data/results/2026-10-19_wheel_part_gate_old_reading/wheel_part_gate_old_reading_run.txt` (staré čtení), FAKTA I137.

### Co nese stopa prstence 3 v bráně částí slov (I138)

**Staženo 19. 10. 2026** ([FAKTA N25](FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them); RemoteFox ukončil větev bran a testů tvaru): test chtěl část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četl rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla níž zůstávají jako data, ne verdikt.

Otázka (navazuje na I137, bez lámání): které začátky, jádra a koncovky dělají přebytek prstence 3 nad nulou a kterými položkami; drží v obou půlkách stránek (střídavě), ve všech pěti podobách korpusu, pod druhou nulou; jsou to části švu? Příspěvek části = tokeny ztracené jejím vyjmutím z inventáře minus totéž průměrně v nule; vyřazení jedné položky. Nula 1 jako I137 (200 losů), nula 2 = položky prstence 3 nahrazené položkami prstenců 1, 2, 4 stejné délky (200 losů). Kontrola: prstenec 3 s jednoznakovými položkami nahrazenými nejčastějšími částmi B. Předpověď v docstringu: osm jednoznakových položek, padne pod nulou 2, drží v půlkách, se švem nesouvisí.

**Výsledek: zčásti.** Stopa drží, ale je triviální: dělá ji osm jednoznakových položek, sedm značek I90 (`l` 7, `d` 5, `y` 14, `o` 4 a 8, `s` 13, `k` 16, `sh` 22) a položka `aiin` 27; příspěvky (opatrný přepis, kanon, A / B) `ain` +0,062 / +0,059, `y` +0,044 / +0,020, `l` +0,023 / +0,064, `o` +0,028 / +0,042, `d` +0,040 / +0,011, `s`, `ch`, `k` +0,009 až +0,020, dvojicí `ol` (položky 8 + 7) +0,065 / +0,015; 90 % přebytku v 6 až 8 částech, vyřazení `aiin` srazí z na 0,1 / −0,1, dlouhá slova prstence (19 položek) nenesou nic (každé ≤ 0,002). Nula 1: A z 1,8 až 2,6, B 1,2 až 1,4 ve všech pěti podobách i v obou půlkách (půlky se liší o ≤ 0,1); nula 2: A z 4,5 až 7,2, B 2,5 až 4,2 (předpověď „padne“ nevyšla, prstenec 1 z 0,7 až 1,7, prstenec 4 z 1,2 až 2,2), syrové pokrytí ale má prstenec 4 vyšší (0,290 / 0,348 proti 0,277 / 0,264). Kontrola: zasazený prstenec v A jen z 2,2 až 2,9 nad nulou 1 (nula 1 je široká), v B 4,0 až 6,5. Šev: ne, buňky (koncovka → začátek), které prstenec 3 pokrývá, nesou A 0,263 informace švu při 0,477 dvojic (z −1,3), B 0,549 při 0,411 (z 0,6); nejsilnější buňky švu (`edy`, `eedy`, `ey`, `y` → `qo`) nepokrývá, `qo` na prstenci není.

**Přepočet 19. 10. (čtení podle kanonu):** čísla výše jsou čtená se `sh` sloučeným do `ch` a jedním pořadím lavice, v rozporu se zadáním (viz I137). Přepočet `--sh bench --bench-order open`: položka `sh` 22 už nedává `ch` (`ee`), ale `see` (+0,009 / +0,002) a `eed` (+0,000 / +0,003); jinak tytéž jednoznakové položky (`ain` +0,058 / +0,060, `l` +0,022 / +0,063, `o` +0,027 / +0,042, `d` +0,038 / +0,010, `y` +0,028 / +0,017). Nula 1: A z 1,4 až 2,0 (bylo 1,8 až 2,6), B 1,2 až 1,4 beze změny; nula 2: A z 3,9 až 5,8 (bylo 4,5 až 7,2), B 2,4 až 3,9; kontrola A z 2,2 až 3,0, B 4,5 až 6,0 nad nulou 1; šev beze změny (z −1,3 A / 0,6 B). Verdikt **zčásti drží**, stopa je o něco slabší.

**Meze:** jen texty položek (ne poloha, ne výpisy programů); příspěvky se nesčítají přesně na přebytek (slovo potřebuje všechny části); šev po koncovce `word_parts`, ne po posledním znaku; nula 2 pro prstenec 2 bez rozptylu (68 skoro jen jednoznakových položek vyčerpá zásobu).

**Soubory:** `scripts/archive/analysis/wheel_ring3_parts.py`, `tests/archive/test_wheel_ring3_parts.py`, `data/results/2026-10-19_wheel_ring3_parts/wheel_ring3_parts_run.txt` (kanon), `data/results/2026-10-19_wheel_ring3_parts_old_reading/wheel_ring3_parts_old_reading_run.txt` (staré čtení), FAKTA I138.

### Síto faktů
**Výsledek:** **platí.** Obě půlky Voynichu B projdou 21 z 21 faktů, prostá italština 2.

**Soubory:** `scripts/archive/facts.py`, `tests/archive/test_facts.py`, FAKTA M

### Složený generátor ze všeho naměřeného (H18)
**Výsledek:** **platí** (nepomohl). Hranice slov a řádků napodobí, slovník ne: na nepoužitých rysech 0,41–0,50, stejně jako prostá italština bez samohlásek.

**Soubory:** `scripts/archive/composite.py`

### Souhláskový skelet se společnou koncovou značkou (H19)
**Výsledek:** **slabé.** Sedí ve čtyřech rysech, nesedí délka slova a informace na znak (2,43 proti 1,89). Průlom ne.

**Soubory:** `scripts/archive/analysis/skeleton.py`

### Generátor podle šablony slova (H20)
**Výsledek:** **platí** jako „stačí na většinu“. 10 z 13 faktů; mezi nejčastějšími slovy vznikly tvary `kedy`, `kain`, `qokedy`.

**Soubory:** `scripts/archive/h20.py`, FAKTA L

### Koncovka jako přízvučná samohláska kmene
**Výsledek:** **staženo.** 13 z 15, ale přeučeno: na třech neladěných rysech (shluky souhlásek, skoro-dvojčata, slovosled) selhal.

**Soubory:** `scripts/archive/h20.py`, FAKTA L

### Opisování s obměnou (Timm & Schinner)
**Výsledek:** **platí** (vyloučen v jejich podobě). Generátor má [ABA](EXPERIMENTY_do_2026-10-29.md#opakovani-slova-ob-jedno-aba) 49×, zarovnaná opakování 4–6× a šev jen 0,03–0,05.

**Soubory:** `scripts/self_citation.py`, `scripts/lm_gain.py`, FAKTA L

### Generátor bez obsahu `gen_a`
**Výsledek:** **platí.** 18 z 21 faktů; padá podíl jednorázových slov (0,52), shluky (asi 1,1) a počasí koncovek (asi 20).

**Soubory:** `scripts/archive/gen_a.py`, FAKTA L

### Generátor s opisováním z vlastního archu
**Výsledek:** **platí** (nestačí). Nejvýš 18 z 21; stav [archu](EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu) opisováním nevznikne.

**Soubory:** `scripts/archive/gen_c.py`, FAKTA L

### Generátor s nastavením po arších
**Výsledek:** **platí** s výhradou. 19–21 z 21 podle semínka, šest z devíti neladěných měr. Laděno ve třech kolech proti sítu, takže síto už není nezávislý test.

**Soubory:** `scripts/archive/gen_d.py`, FAKTA L

### Návod pro písaře z výslovných pravidel
**Výsledek:** **slabé** jako důkaz. 19–21 z 21 faktů, ale z větší části kruh: tabulky jsou spočítané na měřeném textu (pytel slov B 13, tabulky bez voleb 15). Na A 13 z 21.

**Soubory:** `scripts/archive/gen_e.py`, `docs/gramatika/navod_pisare.md`, FAKTA L, N16

### Míra návaznosti slov, která neoslepne u volných tvarů
**Výsledek:** **platí** (nula u rukopisu není slepota míry). Skutečný text v písmu s tvary 50:50: stará míra 0,002, nová 0,357, při velikosti jedné ruky nejméně 0,049 u všech 35 jazyků. Rukopis 0,001–0,002.

**Meze:** kryje jen písmo, kde má znak jeden volný druhý tvar.

**Soubory:** `scripts/archive/analysis/todo_scripts.py order`, FAKTA oddíl L

### Síto bez faktů, která má písmo zadarmo
**Výsledek:** **neplatí** (žádné písmo není blíž než prostý text). Podíl splněných 0,18–0,29, prostý text 0,24. Tvar písmene podle sousedního znaku ubere jen 0,03–0,17 bitu na znak.

**Soubory:** `scripts/archive/analysis/todo_scripts.py fair`, `scripts/archive/analysis/todo_scripts.py neighbour`

### Zkratka nad hesly: shluky a pokrytí častými slovy
**Výsledek:** **zčásti.** Shluky byly artefakt bloku po 300 u podkladů, které shluky mají; strop zůstal 19 z 21. Pokrytí sráží volná koncovka, a ta zároveň vyrábí šev. Viz [zkratka](docs/archiv/HYPOTEZY_2026-10-13.md#hesla-ve-zkratce).

**Soubory:** `scripts/archive/analysis/todo_scripts.py blocks`, `scripts/archive/analysis/todo_scripts.py coverage`

### Návod pro písaře na podobě A
**Výsledek:** **platí** (tentýž postup s jinými tabulkami). S větší zásobou jader 16 z 21 faktů do ± 20 %, stejně jako půlka A proti celé A. Nesedí šev (slabší) a návraty ob slovo (silnější).

**Soubory:** `scripts/archive/analysis/todo_anchors.py recipe`, FAKTA P42

## 14. Čtení očima a pokusy s agenty

### První pokus: slepé vzorky v přeházené abecedě
**Výsledek:** **platí** zčásti. Doběhly dva vzorky; latinský herbář agent rozluštil, Voynich ve stejném přestrojení ne. Pokus zastaven jako další statistika.

**Soubory:** `scripts/archive/agent_samples.py`, `data/results/2026-10-02_agent_grammar/`

### Sedm čtenářů: čtení očima
**Výsledek:** **platí.** Všech sedm nezávisle: [písmeno navíc před prvním slovem řádku](EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic), `p/f` v prvním řádku odstavce, `-m` na konci řádku, „barva“ koncovek stránky. Četnosti jsou dojmy; 30 citovaných řádků ověřeno.

**Soubory:** `scripts/archive/reading_files.py`, `data/cteni/`, `docs/pozorovani/SOUHRN.md`, FAKTA P

### Tři lingvisté: pokus o gramatiku
**Výsledek:** **platí.** Všichni tři: tvarosloví ano, skladba ne; žádné nepravidelné slovo; pravidla, která se nerozbila, jsou všechna o poloze v řádku a odstavci.

**Soubory:** `docs/gramatika/herbar_ruka1.md`, `docs/gramatika/lazne_ruka2.md`, `docs/gramatika/recepty_ruka3.md`, FAKTA P

### Slepé čtení výstupů přísného lamače
**Výsledek:** **platí** s omezením. Skutečný text s 8 % překlepů přečetlo 6 ze 6 čtenářů, rozlomený Voynich odmítlo 6 ze 6 (jistota 97–99 %). Platí jen pro [přísnou záměnu](EXPERIMENTY_do_2026-10-29.md#lamac-prisne-zameny-proti-463-textum).

**Soubory:** `scripts/archive/read_samples_strict.py`, `data/results/2026-10-02_substitution_read/`, `data/results/2026-10-02_substitution_read/substitution_read_key.txt`

### Slepé čtení výstupů lamače s více znaky na písmeno
**Výsledek:** **slabé.** Voynich ani [text návodu](docs/gramatika/navod_pisare.md) nikdo nepřečetl, skutečný text s překlepy ano; Voynich není čitelnější než text bez obsahu. [Lamač](EXPERIMENTY_do_2026-10-29.md#lamac-s-vice-znaky-na-pismeno-i-bez-mezer) sám není spolehlivý.

**Soubory:** `scripts/archive/read_samples_variants.py`, `scripts/archive/read_samples_nospace.py`, `data/homophone_read/`, `data/nospace_read/`, FAKTA L

### Poznají čtenáři jazyk pod napůl špatným klíčem?
**Výsledek:** **slabé.** Jazyk se 40–63 % zaměněných písmen poznali a věty obnovili ve 3 nezávislých případech, Voynich odmítli.

**Meze:** záměna je pořád 1:1; pro klíč, který písmena slévá a štěpí, kontrola chybí.

**Soubory:** `scripts/archive/read_samples_partial.py`, `data/results/2026-10-02_partial_read/`

### Slepé srovnání rukopis × návod
**Výsledek:** **platí.** Devět čtenářů ve třech kolech: osm poznalo rukopis (jistota 65–88 %), devátý označil za rukopis text návodu.

**Soubory:** `data/results/2026-10-02_turing/`, `data/results/2026-10-02_turing/turing_key.txt`, `scripts/archive/gen_e.py`

### Tři recenze noční práce
**Výsledek:** **platí.** Každá našla přehnaná tvrzení: lamač vylučuje jen přísnou záměnu, [opakované řady nechybějí u ruky 2](EXPERIMENTY_do_2026-10-29.md#opakovane-rady-slov-ruky-2-co-to-je), [akrostich je vyloučen jen slabě](EXPERIMENTY_do_2026-10-29.md#akrostich-zprava-v-prvnich-znacich-radku), [návod je z větší části kruh](EXPERIMENTY_do_2026-10-29.md#navod-pro-pisare-z-vyslovnych-pravidel), [míra návaznosti podhodnocuje pětkrát](EXPERIMENTY_do_2026-10-29.md#mira-navaznosti-slov-ktera-neoslepne-u-volnych-tvaru).

**Soubory:** `docs/archiv/log_08.md`, FAKTA N12–N17

### Syntéza gramatiky: dají se odvodit slovní druhy?
**Výsledek:** **platí** jako rozbor. Tvarosloví bez skladby; většina je pravopis polohy (začátek slova je [šev](PROPERTIES.md#seam-between-words) a značka místa v řádku), zbývá jádro a rodina koncovky. Jméno od slovesa odlišit nejde: všechny třídy slov berou stejné konce a stojí v libovolném pořadí.

**Soubory:** `docs/gramatika/SYNTEZA.md`

### Je `chol daiin` u ruky 1 pořadí slov?
**Výsledek:** **platí** (není). Slovo na `-l` stojí před slovem na `d-` 165 proti 91 (0,64 při základu 0,55); je to šev znaků `-l` → `d-`. `chol` před `daiin` 21× a za ním 5×, ale od ostatních slov na `-l` se průkazně neliší.

**Soubory:** `scripts/archive/analysis/grammar_tests.py`, FAKTA P9

### Je popisek jen slovo, za kterým nic nenásleduje?
**Výsledek:** **slabé.** Popisek má koncovku jako poslední slovo řádku a začátek jako první slovo řádku. Rozdíl v jádrech je délka slova: při stejné délce mají vysoký znak stejně často jako ostatní slova. 99 popisků z 11 stránek.

**Soubory:** `scripts/archive/analysis/grammar_tests.py`, FAKTA P10

### Chovají se slova stavěná jako popisky jako obsahová slova?
**Výsledek:** **slabé.** Slova s vysokým znakem 0,93, slova na `ch`/`sh` 0,90, ostatní 0,93 (podíl stránek proti náhodnému rozmístění), žádný rozdíl.

**Meze:** test by poznal jen to, kdyby se stránek držela aspoň třetina slov třídy; menšinu jmen nevylučuje.

**Soubory:** `scripts/archive/analysis/grammar_tests.py`, FAKTA P11

### Řadí koncovka slovo do nějaké třídy?
**Výsledek:** **platí** (neřadí). Podobnost okolí je ve Voynichu hlavně vpravo (B 1,47 proti 1,10 vlevo), tedy šev; jazyky to mají obráceně. Zbývající malý signál vlevo je ozvěna téže koncovky u sousedů.

**Soubory:** `scripts/archive/analysis/grammar_tests2.py`, FAKTA P12

### Je `-edy` v B přilepené `d`, které v A stojí volně?
**Výsledek:** **platí** (není). Součet volného a přilepeného `d` roste od čisté A po čistou B skoro dvakrát (14,5 → 27,8 na 100 slov); `-edy` je z větší části nová koncovka. Uvnitř A součet drží.

**Soubory:** `scripts/archive/analysis/grammar_tests2.py`, FAKTA P13

### Drží se v receptech slovo jednoho odstavce?
**Výsledek:** **platí** (nedrží). Slov vázaných na odstavec je stejně jako v zamíchaném textu (391 proti 384); skutečný herbář je má 17 směrodatných odchylek nad zamícháním.

**Meze:** test by viděl, kdyby vlastní slovo měla čtvrtina odstavců a víc.

**Soubory:** `scripts/archive/analysis/grammar_tests2.py`, FAKTA P14

### Začne text dávat smysl, když se popisková slova nahradí věcmi?
**Výsledek:** **platí** (nezačne), čtení bez počítání dvou čtenářů nad osmi stránkami lázní. Popisková slova jsou z velké části nejběžnější slova oddílu a totéž slovo stojí u ženy i u trubky; text u kresby o kresbě nemluví. Dojem, že [popisky jedné kresby jsou obměny jednoho jádra](EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedne-kresby-sourozenci-vic-nez-da-mala-zasoba-t7), se počtem nepotvrdil.

**Soubory:** `docs/pozorovani/popisky_lazne_1.md`, `docs/pozorovani/popisky_lazne_2.md`, `docs/popisky/SLOVA.md`, `scripts/label_pages.py`, FAKTA P15

### Stojí slovo z popisku kořene u rostliny, která takový kořen má?
**Výsledek:** **platí** (nestojí), čtení jedněma očima. Z 25 dvojic (13 vzácných slov) nemá 22 žádnou podobu kresby; totéž slovo stojí u tří nepodobných kusů a slouží jako popisek i u hvězd. [Dvakrát stálo slovo na líci listu a podobná rostlina na rubu](EXPERIMENTY_do_2026-10-29.md#stoji-slovo-popisku-na-druhe-strane-listu-kde-je-podobna-rostlina); to je k ověření počtem.

**Soubory:** `docs/pozorovani/popisky_farmacie.md`, `docs/popisky/SLOVA.md`, FAKTA P16

### Dají se najít číslovky psané slovy?
**Výsledek:** **slabé.** Hledání číslovky nenajde ani ve skutečných textech se zamaskovanými slovy (2 z 35) ani zasazené ve Voynichu (5 z 39), takže „nenašla se“ nic neříká (272 textů).

**Soubory:** `scripts/archive/analysis/numerals_hunt.py`, `docs/pozorovani/cisla.md`

### Pátá recenze: hesla ve zkratce, strom, zodiak, názvy
**Výsledek:** **neprošla** (hesla ve zkratce). Šum bez jazyka dá přes tutéž zkratku 18 z 21; na jádrech zůstává pořadí hesel (0,03–0,06 bitu, rukopis 0,003); čtvrtina až třetina napsaných slov v rukopisu existuje. Zodiak a názvy: závěry drží v užší podobě; strom: drží.

**Soubory:** `HYPOTHESES.md`, `docs/FACTS.md` oddíl L, I18, I20; `scripts/archive/analysis/core_gain.py`

### Zůstává po zkratce nad hesly pořadí hesel v jádrech?
**Výsledek:** **platí** (zůstává, a rukopis ho nemá). Se značkami medián 0,047 bitu, nejméně 0,009; zamíchané 0,000–0,002; rukopis 0,000–0,003. S vynechanými běžnými slovy je rozdíl menší (sedm textů z 62 pod 0,010).

**Soubory:** `scripts/archive/analysis/core_gain.py`, FAKTA oddíl L

### Drží „tvarosloví ano, skladba ne“ i po rozdělení slitých slov?
**Výsledek:** Slévání pořadí řeči neschová: jazyky si ho po řezu udrží, rukopis ho nemá (pořadí tříd nad šev v tisícinách bitu: rukopis 58 / 93 / 112 psaný, opatrný a volný řez, ale jen 49 až 58 mezi celými psanými slovy; osm jazyků 334 až 759, po slití a rozdělení 380 až 703). Koncovka ani začátek slovo do třídy neřadí (začátek vpravo 1,00 až 1,02; jazyky 1,24 až 1,94). Slévání je zvyk v psaní mezer, ne dlouhá slova.

**Meze:** po páté recenzi opraveno: číslo „93 proti 380 až 703“ platí jen mezi častými slovy; test mince není doklad slití. Řez u jazyků vrací jen 44 až 86 % hranic; FAKTA P12 uvádí „asi 35 tisícin“, skript dává 54.

**Soubory:** `scripts/archive/cut_texts.py`, `cut_grammar_tests.py`, `cut_classes.py`, `cut_endings.py`, `cut_parallels.py`, `data/cut_*_run.txt`, [dokument](docs/gramatika/po_rezu.md), FAKTA P44 až P49

## 15. Obrázky, rostliny, popisky

### Prohlídka kreseb lázní
**Výsledek:** **platí** jako pozorování, bez měření (f77r, f78r: trubky, tekutiny, bazény, [popisky](PROPERTIES.md#labels-and-pictures) u konců trubek).

**Soubory:** `images/f77r.jpg`, `images/f78r.jpg`, `docs/archiv/log_08.md`

### Abeceda z obrázků, milník 1
**Výsledek:** **platí** s velkým šumem (25–40 % chybných štítků); 28 skenů, 4026 výřezů znaků. Žádná dvojice znaků přepisu nesplynula.

**Soubory:** `scripts/glyphs/analysis.py`, `scripts/glyphs/calibrate.py`, `docs/reserse/glyph_results.md`, `docs/reserse/glyph_alphabet.md`

### Abeceda z obrázků, milník 2
**Výsledek:** **platí.** `a/o` jsou dvě písmena (0,93–0,96); `k/t` 0,78 a `ch/sh` 0,71–0,78 jsou tvarem různé, chováním stejné; počet tahů = počet `i` u 93–100 %. Písaři 2, 3, 5 píšou gallows stejně, písař 1 jinak.

**Meze:** písmena ze stejných tahů linka naslepo nerozliší.

**Soubory:** `scripts/glyphs/analysis2.py`, `scripts/glyphs/hand.py`, `scripts/glyphs/iruns2.py`, `scripts/glyphs/gothic_run.py`, `docs/reserse/glyph_results.md`, FAKTA B6

### Skrývá některý znak dvě písmena? (z obrázků, milník 3)
**Výsledek:** **platí** (nenašlo se). Žádný znak se neblíží kontrole `a+o`; `t` a vzácné znaky jsou pod prahem síly.

**Soubory:** `scripts/glyphs/hidden_run.py`, `scripts/glyphs/hidden_lib.py`, `scripts/glyphs/hidden_probe.py`, `docs/reserse/glyph_results.md`, FAKTA B7

### Jsou popisky jedno slovo?
**Výsledek:** **platí.** 87 % z 1029 popisků je jednoslovných (farmacie 94 %, zodiak 86 %).

**Soubory:** `docs/archiv/log_08.md`, FAKTA I1

### Jsou popisky z častých slov?
**Výsledek:** **platí** (nejsou). 13 % mezi 100 nejčastějšími typy (náhodné slovo 45 %); 47 % se v textu nevyskytuje.

**Soubory:** `docs/archiv/log_08.md`, FAKTA I2

### Jsou popisky zodiaku čísla?
**Výsledek:** **platí** (nejsou). Na dvou a více stránkách 15 % popisků (náhodná slova 22 %); v jednom prstenci se opakují (`okaly` 3× na f72r2). Test podobnosti sousedů v kruhu nerozhodl.

**Soubory:** `docs/archiv/log_08.md`, FAKTA I3, I15

### Odkazují popisky na text vlastní stránky?
**Výsledek:** **slabé.** Lázně 3,86 proti 3,08 (p = 0,006, po korekci na hraně); farmacie nic. 60 % popisků je někde v textu, 16 % na vlastní stránce.

**Soubory:** `scripts/archive/analysis/label_links.py`, FAKTA I5, I10, I11

### Lázně: liší se popisky postav a popisky vody?
**Výsledek:** **platí** (neliší). Druh z tvaru uhodnut v 46,6 % (zamíchané 48,5 %). Vazbu na text vlastní stránky mají popisky postav (1,54×, p 0,003), ne vody; dělají ji běžná slova.

**Soubory:** `scripts/archive/analysis/balneo_labels.py`, `scripts/archive/analysis/label_links.py`, FAKTA I12, I13, I14

### Táž rostlina dvakrát: podobá se popisek slovu na herbářové stránce?
**Výsledek:** **slabé.** U 5 silných [párů z literatury](docs/reserse/pharma_herbal_matches.md) ano (21. percentil, p = 0,005), u 24 slabých ne (0,52).

**Meze:** čtyři z pěti silných párů test původně inspirovaly.

**Soubory:** `scripts/plants/label_test.py`, `scripts/plants/hires.py`, `scripts/plants/view.py`, `docs/reserse/pharma_herbal_matches.md`, FAKTA I4

### Obrazové párování farmacie ↔ herbář
**Výsledek:** **platí** zčásti. Model DINOv2 na [9 silných párech](EXPERIMENTY_do_2026-10-29.md#pary-rostlin-v-literature-a-urceni-rostlin): medián pořadí 8 ze 129 (náhoda 65); nové páry neurčí a popisky ke kresbám nepřiřadí (0 ze 4).

**Soubory:** `scripts/plants/match.py`, `scripts/plants/embed.py`, `scripts/plants/report.py`, `data/plants/pairs.tsv`, `docs/reserse/plant_matches.md`, FAKTA I6

### Předregistrovaný test párů rostlin
**Výsledek:** **otevřené.** Na 8 nových párech žádná podobnost (0,53 / 0,46 / 0,50); [dřívější nález](EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) se nepotvrdil.

**Meze:** signál by test viděl, jen kdyby byla většina párů pravá (5 z 8: 92 %, 3 z 8: 27 %); tři posuzovatelé jsou běhy téhož modelu.

**Soubory:** `scripts/plants/rating_sheets.py`, `scripts/plants/prereg_test.py`, `data/plants/rating/`, FAKTA I17

### Končí herbářová stránka jménem rostliny?
**Výsledek:** **platí** (ne). Rozdíl dělá [tvar slova „o samotě“](EXPERIMENTY_do_2026-10-29.md#jaky-tvar-ma-slovo-o-samote-popisky); proti posledním slovům jiných řádků není průkazný (p 0,12).

**Soubory:** `docs/archiv/log_08.md`

### Jsou popisky zodiaku číselná řada (stupně, dny)?
**Výsledek:** **platí** (nejsou). Všechny míry leží do 1,6 směrodatné odchylky od zamíchaných popisků; na kontrolách (římské a latinské číslovky s pětinou chyb) vychází 11 až 83 odchylek. `ok` a `ot` nejsou desítky, střídají se náhodně. Jen 9 % popisků je na víc než jedné stránce.

**Soubory:** `scripts/archive/analysis/zodiac_order.py`, FAKTA I18, `docs/reserse/anchors.md`

### Stojí slovo popisku na druhé straně listu, kde je podobná rostlina?
**Výsledek:** **slabé.** Na 28 párech vychází pořadí na druhé straně listu 0,39–0,42 místo 0,5 (p 0,008–0,039), ale bez dvou párů, ze kterých domněnka vznikla, 0,41–0,45 (p 0,035–0,14), a testů bylo osmnáct. Spolehlivý vztah tam není.

**Soubory:** `scripts/plants/leaf_test.py`, `scripts/plants/label_test.py`, FAKTA I19

### Vypadnou z popisků názvy měsíců, znamení nebo hvězd?
**Výsledek:** **platí** (nevypadnou). 651 názvů v jedenácti seznamech; nejlepší klíč přečte 4–7 popisků z 380, stejně jako u náhodných slov textu, zatímco zasazených deset názvů metoda najde skoro vždy. `doaro` = Taurus nepřečte žádný další popisek.

**Meze:** platí pro prostou záměnu znak ↔ písmeno; zkratky a slabičný zápis by metoda neviděla.

**Soubory:** `scripts/archive/label_crib.py`, `data/names/`, `data/results/2026-10-02_label_crib/label_crib.tsv`, `data/crib_read/`, FAKTA I20

### Sedm otázek o popiscích spočítaných
**Výsledek:** **platí** (ne, ve všech bodech). Popisky jedné skupiny sdílejí jádro stejně často jako náhodné (7,0 proti 7,1 % v lázních); jen sousedé v prstenci zodiaku dvakrát častěji. Přebytek popiskového slova na vlastní stránce je stejný jako u slov téže rodiny, která popiskem nejsou. Většina slov, která jsou popiskem víckrát, stojí u více druhů věcí.

**Meze:** u postav v lázních samotných test nemá sílu.

**Soubory:** `scripts/archive/analysis/todo_labels.py`, FAKTA P17–P20

### Co je nakresleno na stránkách lázní
**Výsledek:** **popis, ne test.** Asi 231 postav na 20 stránkách; dva typy stránek (plné bazény bez předmětů; málo postav s trubkami a předměty); tři opakovaná uspořádání; f78r a f84v skoro zrcadlové. Popis, ne test.

**Soubory:** `docs/pozorovani/obrazky_lazne.md`, `data/results/2026-10-02_lazne_obrazky/lazne_obrazky.tsv`, FAKTA P33

### Zodiak a astronomie čtené s vyznačenými popisky
**Výsledek:** **neplatí** (smysl nevychází). Vedlejší pozorování: text prstence začíná slovem sousedního popisku; popisky nosí módu stránky; vzácné popisky se opakují na témže složeném listu.

**Soubory:** `docs/pozorovani/popisky_zodiak_astro.md`, `scripts/label_pages.py`

### Začíná text prstence popiskem své stránky?
**Výsledek:** **slabě**, a dělá to tvar slova. Zodiak: 22 % prstenců má mezi prvními třemi slovy popisek vlastní stránky, proti 12 % pro cizí; po odříznutí začátku slova 17 proti 17 %. V astronomii nic (4 % proti 8–12 %).

**Soubory:** `scripts/archive/analysis/ring_start.py`, FAKTA P34

### Písařské opravy na skenech
**Výsledek:** **nerozhodnuto** (oprav je málo a nic neříkají). Jistý zásah na třech místech, žádný nemění běžné slovo na běžné; chybí druhy oprav typické pro opisování (přeškrtnutí, slovo dopsané nad řádek).

![Vymazané slovo na f78r.29: setřená plocha mezi chy a ol](images/opravy/f78r.29.jpg)

**Soubory:** `docs/pozorovani/opravy.md`, `images/opravy/`, FAKTA P35

### Tři kontroly očima: kusy rostlin, sloupec na f66r, paralely
**Výsledek:** **neplatí** ve všech třech. Kusy rostlin se stejným popiskem: 3 podobné z 19, náhodné dvojice 4 z 19. Znaky na f66r stojí u řádků, ale s jejich obsahem nesouvisejí. Z deseti nejsilnějších paralelních míst žádné opis, tři „možná“.

**Soubory:** `docs/pozorovani/ocima_kontroly.md`, `images/ocima/`, FAKTA P36–P38

### Má herbářová stránka slovo, které je jen na ní?
**Výsledek:** **neplatí.** V celém herbáři pět takových slov, skutečný herbář jich má šestkrát až desetkrát víc na heslo. Stránky s jistějším určením rostliny se neliší; stránky se stejným rodem vzácná slova nesdílejí.

**Soubory:** `scripts/archive/analysis/todo_anchors.py plants`, FAKTA P39

### Počítají stupnice uvnitř kreseb?
**Výsledek:** **nepočítají.** f67r2: 12 hřebenů po 4 až 8 zoubcích a nejméně 23 skupin po 2 až 4 čárkách, bez pravidla; f67v: 24 rámečků, v každém čtyři značky do kříže; rozety 8 skupin po třech čárkách; f70r1 9 kroužků; f69r 6 znaků v 6 polích. Žádná řada počtů neroste po jedné a sedmnáctka se neobjevuje nikde.

![Rámečky ve vnějším prstenci f67v: 24 viditelných, v každém čtyři značky do kříže](images/znacky/f67v_ramecky_24.jpg)

**Soubory:** `docs/pozorovani/skeny_dluhy.md` (oddíl C), `docs/pozorovani/okraje_skenu.md`, `images/znacky/`, FAKTA I26

### Jsou popisky jedné kresby sourozenci víc, než dá malá zásoba? (T7)
**Výsledek:** **neplatí:** popisky nejsou řada ani jména po jednom, jsou to slova ve stavu stránky. Proti popiskům oddílu jsou si popisky jedné kresby o něco bližší (vzdálenost 0,68 proti 0,70; doslova stejných dvojic 22 proti 10,2). Proti slovům textu téže stránky stejné délky je vzdálenost stejná (0,67 proti 0,66) a stejných jader míň (3,65 % proti 4,89 %). Kontrola se jmény 0 stejných dvojic, počítání od jedné −15,2 odchylky, třídy +8,4. 62 skupin, 3 117 dvojic.

**Soubory:** `scripts/archive/analysis/todo_mechanism.py t7`, `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T7), FAKTA I27

### Stojí stejný popisek u stejné věci? (všech 121 opakovaných popisků očima)
**Výsledek:** Stejné slovo stojí u úplně jiných věcí u 75 slov ze 121 (62 %), u slov s aspoň třemi výskyty u 39 z 45; u žádného celého slova stejná věc. Na jedné stránce stojí stejné slovo u dvou různých věcí (`oky` na f99r, `okeody` na f102v1, `daldy` a `dal` na f75v).

**Meze:** posuzovala jedna čtenářka, ne naslepo; mezi „obecná slova“ a „klíč podle stránky“ oči nerozhodnou.

**Soubory:** `scripts/label_crops.py`, `docs/pozorovani/popisky_opakovane.md`, `images/popisky_opakovane/`, FAKTA I28

### Jsou popisky jména věcí zapsaná klíčem podle stránky?
**Výsledek:** **neplatí** v silné podobě, ve slabších test nemá sílu. Žádná z pěti zkoušek pravidlo nenašla (koncovka na stejném místě dvou stránek v zodiaku +0,9 odchylky, zasazený klíč +48,9; 40 párů rostlin pořadí 0,50). Stránky sdílejí celá slova (367 proti 300), ne slova s vyměněnou částí; popisek se opakuje hlavně uvnitř své stránky (35 proti 17,6 ± 3,8, opraveno recenzí).

**Meze:** test nevidí klíč nad celým slovem, jiný seznam věcí na každé stránce a klíč, kterého se drží míň než polovina popisků. Nezávislou [recenzí](docs/pozorovani/recenze_2026-10-05_a.md) neprošlo.

**Soubory:** `scripts/archive/analysis/label_key.py`, `data/results/2026-10-05_label_key/label_key_run.txt`, `docs/pozorovani/popisky_klic.md`, FAKTA I29

### Jsou popisky běžná slova s jedním nebo dvěma znaky navíc vpředu?
**Výsledek:** **ne.** popisky znak navíc vpředu nemají. Po sejmutí jednoho znaku zbyde běžné slovo u 7,9 % popisků (1 038), u slov uvnitř řádku 7,3 %, u prvního slova řádku 33,1 %; po sejmutí dvou 19,1 % proti 10,9 %, ale slova psaná jednou mají 24,4 %, takže je to vlastnost vzácných slov.

**Meze:** vidí jen znak před slovem, které je v textu běžné; zkouška „stejný zbytek pod různým prvním znakem na jedné stránce“ (0 z 82) je bez síly.

**Soubory:** `scripts/archive/analysis/label_first_glyph.py`, `data/results/2026-10-05_label_first_glyph/label_first_glyph_run.txt`, FAKTA I34

### Co vidí v lázních člověk z roku 1450? (šest čtenářů naslepo)
**Výsledek:** Popis kreseb je opakovatelný (počet postav se liší nejvýš o jednu na 16 listech z 20, barva vody shodně na 18 z 20), výklad se sbíhá ke dvěma čtením známým z literatury a o písmu nic nového.

**Meze:** šest běhů téhož modelu, proti skenu nekontrolováno.

**Soubory:** `scripts/archive/analysis/readers_1450.py`, `data/results/2026-10-05_readers/readers_1450_run.txt`, FAKTA I30

## 16. Rešerše

### Aljamiado a směr čtení
**Výsledek:** **platí.** Vyvracející studie nenalezena; návrh je jen na osobním blogu. Parisel 2026: uvnitř slov struktura zprava doleva, na hranicích zleva doprava.

**Soubory:** `docs/archiv/log_08.md`

### Záchytné body a priorita nálezu na hranici slov
**Výsledek:** **platí.** Názvy měsíců jsou pozdější ruka, severní francouzština; f116v a poznámky k barvám ukazují na německy mluvícího přispěvatele. Jev na [hranici slov](PROPERTIES.md#seam-between-words) je publikovaný; nové je měření uvnitř téhož jádra a kalibrace.

**Soubory:** `docs/reserse/anchors.md`, FAKTA J

### Která nářečí mají všechny rysy?
**Výsledek:** **platí.** Z 17 románských variet žádná nemá všech šest rysů; dělí se podél linie La Spezia–Rimini.

**Soubory:** `docs/reserse/dialect_survey.md`, FAKTA J

### Literatura k pořadí slov
**Výsledek:** **platí.** Jádro [nulového zisku slova](EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) je publikované (Reddy & Knight 2011, Rozanova & Temerev 2026); naše je held-out test na celé slovo a kontroly.

**Soubory:** `docs/reserse/word_order_literature.md`

### Literatura k nálezům z 1. 10.
**Výsledek:** **platí.** Většina je známá (Layfield & Davis 2026, Zandbergen, Stolfi, Tiltman, Ponzi). Nové je šíře srovnání a test [gallows jako oddělovače](EXPERIMENTY_do_2026-10-29.md#je-vysoky-znak-skutecny-oddelovac-slov).

**Soubory:** `docs/reserse/literatura_2026-10-01.md`, FAKTA O

### Páry rostlin v literatuře a určení rostlin
**Výsledek:** **platí.** 38 publikovaných párů, 9 silných. Určení: 124 stránek, shoda silná u 13 a střední u 24.

**Meze:** středověká jména jsou z paměti agenta, neověřená.

**Soubory:** `docs/reserse/pharma_herbal_matches.md`, `docs/reserse/plant_identifications.md`

### „Hlavně proč“: dobové obdoby postupu
**Výsledek:** **slabé.** Rozbor (Lullovy kruhy, Fontana, paměťová slova, knihy losů) je z paměti agenta, neověřený; k čemu text byl, z něj vyčíst nejde.

**Soubory:** `docs/archiv/hypotezy_agenti/historik.md`, `docs/archiv/log_08.md`

### Úvahy z první noci bez měření
**Výsledek:** **otevřené.** Datování ([podvrh pro Rudolfa II.](docs/archiv/HYPOTEZY_2026-10-13.md#podvrh-pro-rudolfa-ii)) je vnější fakt; úvaha proti textu bez obsahu neplatí jako závěr: [postup bez čitelného obsahu](HYPOTHESES_2026-10-29.md#procedure-without-readable-content) je jedna z možností ve hře.

**Soubory:** `docs/archiv/log_08.md`, `HYPOTHESES.md`

## Jak pokusy spustit

Skripty jsou ve `scripts/`, každý má v hlavičce, co měří. Pouštějí se ze složky `data/`, protože cesty k datům jsou relativní k ní:

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py
uv run pytest tests
```

Závislosti jsou v `pyproject.toml` (`uv sync`). Testy ve `tests/` jsou [síto faktů](EXPERIMENTY_do_2026-10-29.md#sito-faktu): 21 změřených vlastností Voynichu B s rozsahy, kterými musí projít obě půlky textu.

Sdílené moduly, na kterých stojí skoro všechno:

- `scripts/q_marker.py`: čtení přepisu (formát IVTFF).
- `scripts/lines.py`: odstavce, řádky a dělení slova na znaky.
- `scripts/pages.py`: stránky s oddílem, rukou, složkou a archem.
- `scripts/word_parts.py`: dělení slova na začátek, jádro a koncovku.
- `scripts/variants.py`: slučování volných tvarů.
- `scripts/archive/facts.py`: síto faktů.
- `scripts/lm_gain.py`: návaznost slov a čtení srovnávacích textů.

Generované stránky: `scripts/archive/part_catalog.py` ([katalog částí slova](docs/gramatika/KATALOG.md)), `scripts/archive/analysis/parallels.py` ([paralelní místa](docs/gramatika/PARALELY.md)), `scripts/label_pages.py` ([popisky](docs/popisky/PREHLED.md)), `scripts/archive/gen_e.py recipe` ([návod pro písaře](docs/gramatika/navod_pisare.md)), `scripts/corpus_table.py` (přehled srovnávacích textů). Prezentaci staví `uv run python scripts/build_site.py` z kořene projektu; po změně dokumentů se pouští znovu.

## Pasti při měření

- Bootstrap po stránkách s vracením je u měr o opakování slov a dvojic nepoužitelný: opakované stránky samy vyrobí opakovaná slova. Místo něj náhodné půlky stránek bez opakování.

Na čem jsme se spálili a co je dobré vědět, než se něco přeměří:

- Graph matching dvou půlek Voynichu je nestabilní (±10–20 bodů); nic nevyvozovat z menších rozdílů.
- Vzorek jazyka slepený z více děl kolísá víc než jednotlivý text (dvakrát to už zkreslilo závěr).
- EVA ≠ glyfy (`ch`, `sh`, `cth`, `iin`); mezera `.` jistá, `,` nejistá; `<->` přerušení obrázkem; odstavec `<%>`; lokus `P` odstavec, `L` popisek, `C` kruh, `R` paprsek; proměnné stránky `$L` jazyk, `$H` ruka, `$I` sekce (H herbář, B lázně, S hvězdy, P farmacie, Z zodiak, C kosmo, A astro, T text), `$Q` složka, `$B` arch, `$F` list.
- Model s volnými parametry si najde rytmus stavby slova a vydává ho za jazyk (útok `parts_hmm.py`, první běh): útok vždy s kalibrací a s kontrolou na textu bez obsahu.
- Wikimedia API vrací 429: jen s User-Agentem, po jednom, s pauzami.
- `.venv` se mezi stroji nepřenáší (Syncthing): `uv run` ho na novém stroji vytvoří znovu.
- Sloupec `letter` korpusu (znak navíc před řádkem) je prázdný u lokusů o jednom slově, protože pravidlo se počítá jen z delších řádků. Prázdno tam neznamená „znak navíc nemá“ (I48, noc na 7. 10. 2026: „1 z 29“ nebylo měření).
- Nula pro podmnožinu se rozdává uvnitř té podmnožiny. Rozdat přes celý text a pak vybrat druhá slova řádku dá falešný rozdíl, protože druhé slovo má jiné začátky než zbytek řádku (I59, první běh).
- „Rozdíl proti textu rozdanému znovu“ není zisk hádání. Stav s mnoha hodnotami (stránka) hádání samo zhorší a číslo jen říká, že stav nese něco, co vyváží řídké počty; a nula, která ruší všechno, připíše stavu i to, co má společného se stránkou nebo rukou (I57).
- Poměr šancí není poměr četností: „0,10“ u začátku `o` po `-o` je čtyřikrát řidčeji, ne desetkrát (I47).
- Jeden běh lamače na jednom rozdělení řádků kolísá o desítky procentních bodů (I58); stejně tak jedno rozdání zasazené kontroly o polovinu (I50, I51). Kontrolu aspoň třikrát.
- Zasazená kontrola se srovnává s náhodnými děleními téhož zasazeného textu, ne jen s pár jmenovanými špatnými (I50, I51).
- Než se něco změří, přečíst pozorování k témuž listu: mezery značek na kole stály v `docs/pozorovani/f57v_kotouc.md` od 2. 10. (I60).
