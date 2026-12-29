# Experimenty — všechno, co se zkoušelo

Seznam všech pokusů na Voynichově rukopisu od 28. 9. do 3. 10. 2026, včetně slepých uliček, pokusů s agenty a rešerší. Každá položka je jedna otázka: co se zkoušelo, na čem se ověřilo, že test funguje, a jak to dopadlo. Stav na začátku výsledku: **platí** (test má kontrolu a závěr drží), **slabé** (test má malou sílu nebo metoda nerozlišuje, závěr se nesmí brát jako důkaz), **staženo** (závěr byl později opraven nebo zrušen, důvod je uveden), **otevřené** (nerozhodnuto). Čísla jsou opsaná z `docs/FACTS.md` (platný stav, řádky jako „FAKTA A1“) a z `docs/log.md` (chronologický záznam); kde se liší, platí FAKTA. Krátký přehled, kde to celé stojí, je v `KARTA.md`.

Slovníček: „mbit“ je tisícina bitu. „Zamíchaný text“ je tentýž text se slovy v náhodném pořadí; slouží jako nula. „Held-out“ znamená, že se pravidlo naučí na jedné půlce textu a zkouší na druhé. „Zisk slova“ říká, o kolik bitů se zlepší odhad dalšího slova, když znám předchozí slovo. „[Šev](PROPERTIES.md#seam-between-words)“ je vazba mezi koncem slova a začátkem dalšího. „A“ a „B“ jsou [dvě podoby textu](MANUSCRIPT.md#two-forms-of-the-text-a-and-b) (Currierovy „jazyky“). „[Síto](#sito-faktu)“ je sada 21 naměřených faktů o Voynichu B jako automatický test.

## 1. Znaky a stavba slova

### Stojí `q` jen na začátku slova?
Spočítaly se pozice `q` v odstavcovém textu přepisu ZL3b.

**Výsledek:** **platí.** `q` je na začátku slova v 5326 z 5359 výskytů (99,4 %); za ním následuje `o` v 97,6 %.

**Soubory:** `scripts/q_marker.py`, FAKTA A1

### Je `q` skrytá mezera mezi slovy?
Oddělovač by se neopakoval dvakrát po sobě a měl by pravidelné rozestupy. Srovnáno se zamíchaným textem.

**Výsledek:** **platí** (není to oddělovač). Po q-slově přijde q-slovo častěji než průměr (A 13,3 % proti 9,3 %, B 21,4 % proti 18,6 %), rozestupy jsou jako v zamíchaném textu a četnost se mezi A a B liší dvakrát (9,9 % a 18,0 % slov).

**Soubory:** `scripts/q_marker.py`, `docs/log.md`

### Mají znaky pevné místo ve slově?
Pro každý znak se spočítalo, jak často stojí na začátku, uprostřed a na konci slova. Pevnost pozic pak změřena i na 503 skutečných textech.

**Výsledek:** **platí.** Na konci `n` 98,8 %, `m` 96,2 %, `y` 86,6 %; uprostřed `i` 99,8 %, `e` 99,0 %. Pevnost pozic 0,80; běžné texty 0,58–0,71, čínština po slabikách 0,96, vietnamština 0,80, sanskrt 0,81. Původní „nemá to žádný text“ bylo opraveno.

**Soubory:** `scripts/q_marker.py`, `scripts/forward.py`, `scripts/sieve_scan.py`, FAKTA A1, A3, N11

### Jsou slova psaná pozpátku?
V latině jsou začátky slov pestré a konce jednotvárné; obrácená slova by to otočila. Změřen rozdíl pestrosti prvního a posledního znaku.

**Výsledek:** **platí** pro jazyky s jednotvárnými koncovkami. Latina +0,76, italština +1,11, španělština +0,71, Voynich A +0,76, B +1,00, tedy stejný směr jako tyto jazyky čtené normálně. U češtiny (−0,05 a +0,05) test směr nerozliší.

**Soubory:** `docs/log.md`

### Kolik informace nese jeden znak?
Jak dobře jde uhodnout další znak z předchozího, na Voynichu a na jazycích; později na 503 textech.

**Výsledek:** **platí.** Voynich B 2,12 bitu na znak (po sloučení variant 1,89–1,95); z 503 textů mají podobně málo jen tři texty klasické čínštiny v pinyinu po slabikách (2,11–2,15), ostatní od 2,69. Původní „nemá žádný text“ platilo jen na hláskových písmech.

**Soubory:** `scripts/variants.py`, `scripts/sieve_scan.py`, FAKTA A2, N11

### Je nízká informace na znak způsobená výplní po jednotlivých znacích?
Spočítal se podíl znaků, které jsou skoro jisté z předchozího znaku.

**Výsledek:** **platí** (není). Skoro jistých znaků je 8 % (`q→o` 98 %, `i→n` 86 %), v jazycích 0–3 %; na úroveň jazyka by jich muselo být asi 40 %. Z toho odvozený odhad „1,6–1,8 glyfu na písmeno“ je jen hrubý dopočet z první noci.

**Soubory:** `docs/log.md`

### Výplň typu „la/ma“: které části slova nesou informaci?
Jak dobře jde znak uhodnout ze zbytku slova. Kontrola: čeština s dětskou výplní la/ma (výplň musí vyjít 0, obsah ne).

**Výsledek:** **platí.** Kontrola: výplň 0,00 bitu, obsah 0,70. Voynich: `i` 0,03, `n` 0,20, `q` 0,30 (skoro určené zbytkem slova); začátek slova 1,25, `l` 1,62, `r` 1,91. Po odstranění `qo-` a `-ey` stoupne informace na znak jen z 1,95 na 2,08 (čistá výplň by dala asi 2,24), takže to čistá výplň není.

**Soubory:** `scripts/padding.py`, `scripts/slot_info.py`, FAKTA A10

### Má slovo stavbu předpona + jádro + koncovka?
Slova se dělí na předponu z malé sady, jádro a jednu z 16 koncovek.

**Výsledek:** **platí.** Předpony `qo o q d y s`; koncovky `edy eedy dy ey eey y ain aiin ol ar or al am n l r`. Rozklad informace slova (B): předpona 1,41 + jádro 5,26 + koncovka 2,24 bitu.

**Soubory:** `scripts/word_parts.py`, FAKTA A4, A11

### Katalog částí slova: je slovo políčko v mřížce?
Vypsány všechny předpony, jádra a koncovky a co se s čím pojí.

**Výsledek:** **platí.** 34 315 slov, 7 předpon, 16 koncovek, 2 219 jader; polovinu slov pokryjí čtyři jádra (`k`, prázdné, `ch`, `kch`), 80 % slov 51 jader. U jádra `k` je obsazeno 74 ze 112 políček předpona × koncovka.

**Soubory:** `scripts/part_catalog.py`, `docs/gramatika/KATALOG.md`, FAKTA G11

### Jsou slova skoro stejně dlouhá?
Délka slova a její rozptyl proti zápisům přirozených slov.

**Výsledek:** **platí.** 4,38 ± 1,54 glyfu (rozptyl/průměr 0,35); zápisy přirozených slov 0,5–0,6.

**Soubory:** `scripts/forward.py`, FAKTA A6

### Je vysoký znak (gallows) obyčejné písmeno?
Jak často je `k t p f` ve slově dvakrát, proti stejně častým písmenům latiny a italštiny; a jestli se u sousedních slov střídá.

**Výsledek:** **platí** (není). Dvakrát ve slově jen v 1 % (latina `e` 15 %, `t` 7 %); má ho 43–54 % slov; rytmus mezi sousedy žádný (0,541 proti zamíchanému 0,526).

**Soubory:** `docs/log.md`, FAKTA A7

### Které znaky jsou samohlásky? (Suchotinův algoritmus)
Algoritmus, který pozná samohlásky ze střídání znaků. Kontrola: na italštině, latině a okcitánštině vrátil a e i o u.

**Výsledek:** **platí.** Samohlásky `o e a y (n)`, souhlásky `k ch d l i r q s p ckh m`. Tím padla domněnka, že `ch/d/s` jsou „samohláskové začátky“.

**Soubory:** `docs/log.md`, FAKTA A9

### Zdvojené souhlásky a souhláskové shluky
Podíl slov se stejnou souhláskou dvakrát za sebou a podíl shluků, proti dobovým jazykům.

**Výsledek:** **platí.** Zdvojení 0,3 % slov (jazyky 4,0–12,6 %); shluky 0,09 (jazyky 0,11–0,17).

**Soubory:** `docs/log.md`, FAKTA A8

### `p` a `f` před `e`
Co následuje po každém ze čtyř vysokých znaků. Všimli si toho čtenáři při [slepém srovnání rukopisu s návodem](#slepe-srovnani-rukopis-navod).

**Výsledek:** **platí.** Po `k` následuje `e` v 39 %, po `t` ve 28 %, po `p` pod 1 %; po `p` je `ch` v 54 %, po `f` ve 49 %. V prvním řádku odstavce se tedy mění jen `kch` na `pch`. V literatuře známé.

**Soubory:** `docs/log.md`, FAKTA A12

### Jsou „písmena“ ve skutečnosti skupiny glyfů? (rozvláčná záměna)
Slova se rozřezala na jednotky slučováním nejčastějších dvojic. Kontrola: italština zapsaná šifrou, kde je písmeno pevná skupina 1–3 glyfů; po rozřezání se má vrátit otisk italštiny.

**Výsledek:** **platí** (není). Na kontrole se otisk vrátí (3,11 proti 3,14 bitu na jednotku). Voynich zůstane daleko: při 30 jednotkách 2,27 bitu, 3,28 jednotky na slovo. Stopka podle nejkratšího popisu (MDL) selhala, slučuje až k celým slovům.

**Soubory:** `scripts/chunks.py`, FAKTA L, K

### Skrývá jeden znak dvě písmena? (jen ze statistiky okolí)
Model s jednou a se dvěma „osobnostmi“ znaku. Kontrola: uměle slité dvojice písmen v italštině a latině.

**Výsledek:** **slabé.** Metoda selhala na kontrole: slitá dvojice nemá vyšší zisk (352–1324 mbit) než skutečné písmeno (512–2238), takže čísla pro Voynich nic neznamenají.

**Soubory:** `scripts/split_test.py`, FAKTA K

### Jsou koncové znaky jen koncové tvary písmen?
Hledaly se dvojice znaků, které se liší jen pozicí a jinak se chovají stejně. Kontrola: italština přepsaná arabským písmem s pozičními tvary (správný dvojník první u 5 z 8 písmen), prostá italština (0 falešných).

**Výsledek:** **platí** (nejsou). Ve Voynichu má skoro každý znak ze středu slova jako „koncový tvar“ totéž `y`. Koncovky jsou malá společná sada zakončení, ne tvary jednotlivých písmen.

**Soubory:** `scripts/posforms.py`, `docs/log.md`

### Slepená slova: je slovo nejmenší jednotka?
Kolik slov jde rozříznout na dvě slova, která se běžně vyskytují samostatně. Kontrola: tatáž písmena zamíchaná a 337 textů.

**Výsledek:** **platí** (není). Slova s jediným výskytem jdou rozříznout ve 33,5 % (A) a 41,2 % (B), zamíchaná písmena 4,9 % a 4,1 %, texty medián 5,7 %. Běžná delší slova jdou rozříznout v 79–80 % (texty medián 12,4 %).

**Soubory:** `docs/log.md`, `PROPERTIES.md`

### Písařské opravy v přepisu
Kotva navržená agentem-kodérem: kdo píše výplň, nemá co opravovat. Spočítána místa, která přepis značí jako opravu.

**Výsledek:** **otevřené.** Přepis značí asi 20 míst na 38 tisíc slov; bez srovnání s jinými rukopisy a bez [prohlídky skenů](docs/pozorovani/opravy.md) to nerozhoduje.

**Soubory:** `docs/log.md`, `KARTA.md`

### Je slovo řada malých kroužků, z nichž každý má pár poloh?
Otázka RemoteFox. Slovo [rukou 1, 2 a 3](SCRIBES.md#who-wrote-what) rozřezáno na deset míst (začátek, lavice, vysoký znak, druhá lavice, počet `e`, a/o, počet `i`, `d`, koncový znak, `y`). Měřeno, kolik bitů každé místo nese, kolik sdílejí dvě místa téhož slova nad zamícháním uvnitř stránky, kolik říká místo o místě dalšího slova a jestli počty `e` a `i` mezi sousedními slovy krokují. Pak totéž pro tři větší části: přední kus (všechno před `e`), počet `e`, zadní kus (všechno za `e`).

**Výsledek:** **kroužky neplatí, tři části platí jako popis tvaru, ne jako doklad pomůcky.** Vzorec pokryje 78, 75 a 69 % slov. Deset volných míst by dalo 12,5 až 13,1 bitu na slovo a desítky tisíc nastavení; text má 7,8 až 8,5 bitu a 935 až 1 317 nastavení. Místa uvnitř zadního kusu jsou svázaná 0,3 až 0,66 bitu, uvnitř předního 0,27 až 0,40. Přes tři ruce má přední kus 17 nastavení nad 1 % slov a zadní 15, ale sedmnáctka závisí na prahu a na ruce (nad 0,5 % 29, nad 2 % 11; ruka 1 nad 1 % 24, ruka 3 15). Přední a zadní kus nejsou nezávislé: sdílejí 0,56 až 0,74 bitu. Počty `e` a `i` nekrokují. [Značka na okraji](docs/pozorovani/rada_znacek.md) f49v neříká, které místo slova je v jejím řádku rušné (−0,038; při zamíchání stejně nebo víc 4 029 z 5 000).

**Soubory:** `scripts/slot_rings.py`, `data/slot_rings_run.txt`, `data/slot_pieces_run.txt`, `docs/pozorovani/krouzky.md`, `images/mechanismus/m7_krouzky.svg`, FAKTA A13–A15

## 2. Volné varianty (dva tvary, jedno písmeno)

### Které dvojice znaků jsou zaměnitelné?
Podobnost okolí dvou znaků. Kontrola: čeština zašifrovaná šifrou se známými dvojníky (nalezeno 30 z 31) a nešifrovaná čeština a latina.

**Výsledek:** **platí.** `ch/sh` 0,989, `k/t` 0,983, `ckh/cth` 0,969, `p/f` 0,965; nejlepší dvojice v češtině 0,937, v latině 0,920. Jediná trojice je `i/ii/iii`.

**Soubory:** `scripts/glyph_pairs.py`, FAKTA B1

### Co rozhoduje mezi `k` a `t`?
Pravidlo naučené na sudých stránkách, zkoušené na lichých. Kontrola: české `é/ý`, kde koncovka dalšího slova volbu předpoví.

**Výsledek:** **platí** (nic). Nic nepředpoví `k/t` líp než „vždycky `k`“ (62,7 %): rám slova 7 % informace, sousední slova 2–3 %, [písař](SCRIBES.md) 0 %. U českého `é/ý` dá koncovka dalšího slova 42 %. Totéž `ch/sh`.

**Soubory:** `scripts/kt_rule.py`, FAKTA B2

### Volí se `k/t` kostkou, nebo rukou?
Kostka nemá paměť; člověk, který se snaží o náhodu, střídá moc. Změřeno opakování stejné volby na řádku.

**Výsledek:** **platí.** Opakování 62,5 % proti 57,5 % náhody, slábne se vzdáleností (+5, +2, +1, 0 bodů). Ani kostka, ani vědomá snaha o náhodnost; setrvačnost ruky.

**Soubory:** `scripts/coin_test.py`, FAKTA B3

### Je počet čárek `i` (`ain/aiin`) zvyk písaře?
Podíl `ii` podle písaře a jestli ho předpoví jádro slova.

**Výsledek:** **platí.** Písař 1 píše `ii` v 76 %, písaři 2 a 3 v 55 %; jádro nepředpoví (−3 až −7 %).

**Soubory:** `scripts/coin_test.py`, FAKTA B4

### Je i počet `e` a volba `a/o` v koncovce volná?
Předpoví jádro slova, jestli bude `e` nebo `ee`, `al` nebo `ol`?

**Výsledek:** **platí** (není volná). Jádro odstraní chyb: `e/ee` +23 %, `al/ol` +37 %, `ey/eey` +35 %, `ar/or` +10 % (B); v A slabé.

**Soubory:** `docs/log.md`, FAKTA B5

### Sloučení volných variant a testy znovu
Sloučeno `t→k, f→p, cth→ckh, sh→ch, ii→i` a zopakována měření.

**Výsledek:** **platí** jen zčásti. Různých slov 7202 → 5635, informace na znak 2,13 → 1,95. Tvrzení, že sloučení přiblíží Voynich jazyku, je **staženo**: rozdíl byl v šumu metody (±10–20 bodů).

**Soubory:** `scripts/variants.py`, FAKTA N5

### Jsou všechna slova na `qok-` jedna jednotka?
Sloučení rodiny `qok-` (173 tvarů, 11 % textu B) a nové porovnání dvou půlek textu. Nula: sloučení náhodných slov se stejným podílem.

**Výsledek:** **staženo.** První běh vypadal jako slabá podpora (46 % proti 30 %), druhý dal opak (38 % proti 42 %); rozdíl je v šumu optimalizátoru.

**Soubory:** `scripts/merge_test.py`, `scripts/hop_match.py`, FAKTA N5

### Detektor variant na úrovni slov
Hledání slov, která se liší o znak a mají stejné sousedy. Kontrola: čeština s náhodným `e→ee` a čeština v šifře se dvěma zápisy.

**Výsledek:** **slabé.** Na kontrole je správně jen polovina sloučení; na Voynichu první verze slepila nejčastější slova do jedné třídy. Jediná silná dvojice přísné verze je `qokedy ↔ qokeedy`.

**Soubory:** `scripts/agglutinative.py`, `scripts/strict_variants.py`

## 3. Hranice slov (šev)

### Závisí začátek slova na konci předchozího?
Vazba posledního znaku slova na první znak dalšího, nad zamíchaným textem.

**Výsledek:** **platí.** B 0,24 bitu (245 mbit), A 0,13; jazyky kolem 0,10. Po `-y` přijde `qo-` v 31 %, jinak v 5–9 %. Jev je publikovaný (Currier 1976, Smith & Ponzi 2019, Rozanova & Temerev 2026).

**Soubory:** `scripts/lines.py`, `scripts/padding.py`, FAKTA D1

### Je to jen mezera na špatném místě u „…y qo…“?
Všechna `y|qo` se spojila do jednoho slova a změřilo se, jestli je text přirozenější. Zvlášť se měřilo, jestli pravidlo platí u slov s jediným výskytem.

**Výsledek:** **platí** (není). Vazba přes mezeru klesne jen z 0,24 na 0,20, rozptyl délky slov vyskočí z 1,54 na 3,27. U slov s jediným výskytem je `qo` po `-y` ve 14 % proti 7 %, tedy pravidlo na úrovni znaků.

**Soubory:** `scripts/spaces_test.py`, FAKTA D7

### Soustava střídání začátku slova uvnitř téhož jádra
Vzalo se totéž jádro a sledovalo se, jak začíná podle konce předchozího slova. Kontrola: tatáž tabulka přes konec řádku je plochá.

**Výsledek:** **platí.** B: po `-y` `qo-` 1,69×, `ch-` 0,64×; po `-n` `ch-` 1,63×, `qo-` 0,39×; po `-r/-s` holé jádro 1,4–2,2×. Je to celá soustava, ne jedno pravidlo.

**Soubory:** `docs/log.md`, `docs/pozorovani/hranice_slov.md`, FAKTA D4

### Tři podoby jader na `k`; jádra na `ch` bez předpony
Podíl tvarů `k… / ok… / qok…` podle konce předchozího slova.

**Výsledek:** **platí.** B po `-y` 12/29/59 %, po `-n` 3/74/23, po `-o` 53/16/31. Jádra na `ch` jsou v 99–100 % bez předpony; předponu berou jádra na `k l r p e`.

**Soubory:** `docs/log.md`, FAKTA D2, D3

### Rozhoduje poslední znak, nebo to, jaké slovo předchází?
Co předpoví první znak slova líp: celé předchozí slovo, nebo jen jeho poslední znak. Kalibrace: řečtina (pravidla na hranici slov) a římská kronika Anonimo Romano s psaným zdvojením (*a llui*).

**Výsledek:** **platí.** Poměr „poslední znak / celé slovo“: Voynich B 1,38, A 1,26; jazyky 0,28–0,58; řečtina 1,37; psané italské zdvojení 0,36 (spouští konkrétní slova). Ve Voynichu rozhoduje znak.

**Soubory:** `docs/log.md`, FAKTA D5

### Který směr: mění se začátek dalšího slova, nebo konec předchozího?
Test uvnitř téhož typu slova. Kalibrace: řečtina, kde pohyblivé ν působí zpětně, vyšla správně.

**Výsledek:** **platí.** V B má totéž slovo `qo-` po `-y` v 52 %, jinak v 17 %; směr je dopředný. V A jsou oba směry podobné.

**Soubory:** `scripts/boundary_direction.py`, FAKTA D6

### Je šev stejný u všech písařů?
Tabulka švu zvlášť pro [písaře 1, 2, 3](SCRIBES.md#who-wrote-what) a pro sekce.

**Výsledek:** **platí** s upřesněním. Písaři 2 a 3 mají tabulku skoro totožnou; A a B se liší v řádku po `-n` a v chování `-y`. Pozdější měření po rukách ukázalo, že síla švu je věc ruky (viz oddíl 8).

**Soubory:** `docs/log.md`, FAKTA D8, H11

### Jaký tvar má slovo o samotě? (popisky)
Popisky nemají souseda. Změřen tvar jader na `k` v [jednoslovných popiscích](docs/popisky/PREHLED.md).

**Výsledek:** **platí.** `ok` 92 %, `qok` 2 %, holé `k` 6 % (zodiak 99 % `ok`). Předponu `o-` dostává v popiscích stejná třída jader jako v textu, takže to není obecná značka jména.

**Soubory:** `docs/log.md`, FAKTA D9

### Nepovinné mezery u krátkých kousků
Tentýž řetězec psaný dohromady i zvlášť a vazba mezi dlouhými slovy.

**Výsledek:** **platí.** `sain` 142× proti `s ain` 41×. Asi polovina vazby přes mezeru je kolísání mezer; mezi slovy o 5 a více glyfech zbývá 0,121 bitu (jazyky 0,013–0,054).

**Soubory:** `docs/log.md`, FAKTA D10

### Drží šev i na jistých mezerách a v syrovém přepisu?
Přepis rozlišuje jisté a nejisté mezery. Měření zopakováno jen na jistých a bez slučování variant.

**Výsledek:** **platí.** Jen jisté mezery: `qo` po `-y` 3,88× (B). Nejisté mezery se chovají jako spoje uvnitř slova (vazba 559 mbit). Syrový přepis: zisk slova B 0,001, A 0,002.

**Soubory:** `docs/log.md`, FAKTA C8

### Co přesně spouští `qok`, `ok` a holé `k`?
Podíl tvarů podle posledních tří glyfů předchozího slova.

**Výsledek:** **platí.** `qok` po každém koncovém `y` podobně (`-edy` 66 %, `-chey` 59 %, `-ody` 58 %); `ok` po `-ain` 74 %, `-air` 73 %; holé `k` po `-ol` 64 %. V A se koncové `y` chová jinak (po `-chy` holé `k` 75 %).

**Soubory:** `docs/log.md`

### Co je `q`: ruší střet samohlásek, nebo otvírá úsek?
Dvě hypotézy s předpovědí: `qo-` má být vzácné u osamoceného slova a na začátku řádku; začátky řádků se mají podobat slovům po `-y`.

**Výsledek:** **staženo.** V popiscích je `qo-` vzácné (2 %), ale na začátku řádku ho má 39 % jader na `k` (B) bez ohledu na konec předchozího řádku. Ani jedna hypotéza nevysvětlí obojí.

**Soubory:** `docs/log.md`

### Kolik švu vysvětlí pravidlo předpon?
Slova uvnitř odstavců se přeházela a předpony se přelosovaly podle nového souseda.

**Výsledek:** **platí.** Pravidlo předpon vrátí asi čtvrtinu vazby (hranice 245 → 60 mbit). Zbytek je volba druhu slova podle konce předchozího: po `…n` slovo na `ch…` 1,61×, po `…y` 0,66×.

**Soubory:** `scripts/order_null.py`, FAKTA D11

### Odříznutí spuštěných předpon
Zkusilo se odříznout předpony, které šev „přidal“, a změřit text znovu.

**Výsledek:** **slabé.** Test je kruhový: odříznutí podle předchozího slova samo vyrobí vazbu. Čisté je jen to, že se slovník nezmenší (podíl různých slov zůstane 0,19).

**Soubory:** `docs/log.md`

### Italská obdoba: pomocná samohláska podle souseda
Stará toskánština píše *in iscuola*, ale *la scuola*. Změřeno na 1,28 mil. slov a na dalších románských jazycích.

**Výsledek:** **platí** jako shoda typu pravidla. `i-` po souhlásce 54,6 %, po samohlásce 9,7 %; iberské jazyky a latina bez rozdílu; sardinština taky (malý vzorek). Jako doklad jazyka **staženo** (FAKTA N2): pravidlo na švu je konvence zápisu.

**Soubory:** `scripts/candidate_check.py`, `docs/pozorovani/hranice_slov.md`, FAKTA D12, N2

### Jak přísný je šev?
O kolik pomůže poslední znak při hádání začátku dalšího slova. Totéž na 503 textech.

**Výsledek:** **platí.** B: úspěšnost odhadu prvního znaku 25,4 % → 33,6 %, tvaru předpony 44 % → 59–60 %; další okolnosti nepřidají nic. A: 29,8 → 29,5 %. Texty: medián +1,2 bodu, 95 % +4,9. Šev je sklon, ne tvrdé pravidlo.

**Soubory:** `scripts/seam_rule.py`, FAKTA D14, D15

### Závisí koncovka na tom, jestli za slovem něco následuje?
Koncovky uprostřed řádku, na konci řádku a v jednoslovných popiscích.

**Výsledek:** **platí.** B uprostřed / konec řádku / popisek: `-y` 9,5 / 20,3 / 19,6 %; `-ey` 6,2 / 2,8 / 0,4 %; `-am` 0,5 / 15,2 / 2,9 %.

**Soubory:** `scripts/pausal_endings.py`, FAKTA D16

### Dá se tvar „o samotě“ popsat jednoduchým přepisem koncovky?
Hledal se přepis typu „`-ey` se o samotě píše bez koncovky“. Kontrola: 503 textů s umělými řádky (nejvýš 0,009).

**Výsledek:** **slabé.** U popisků přepis `ey → bez koncovky` zlepší předpověď o 0,15 bitu (B); u konců řádků žádný jednoduchý přepis nepomáhá.

**Soubory:** `scripts/pausal_endings.py`, FAKTA D17

### Vyrobí šev lidé, kteří píšou nesmysly?
Vzorky od [35 dobrovolníků (Gaskell & Bowern 2022)](docs/reserse/word_order_literature.md#3-human-gibberish-gaskell-bowern-2022-and-word-order), stejná míra hranice.

**Výsledek:** **platí.** Medián 73 mbit, tedy jako jazyk; Voynich B 207. Úroveň B mají jen 3 z 35 lidí, každý svým trikem. Voynich má jeden systém napříč písaři.

**Soubory:** `data/gibberish/`, FAKTA L

### Vyrobí šev některý publikovaný generátor?
Vlastní opisovací generátor a údaje z literatury pro [Naibbe](docs/archiv/hypotezy_agenti/kralyk.md#the-naibbe-cipher) a Timm–Schinner.

**Výsledek:** **platí** (ne). Generátory 0,006–0,05 bitu proti 0,20–0,24.

**Soubory:** `scripts/self_citation.py`, `docs/reserse/anchors.md`, FAKTA D13

### Kde ve slově sedí vazba na souseda?
Vazba sousedních slov zvlášť pro začátky, jádra a konce (první měření, 30. 9.).

**Výsledek:** **staženo.** Vyšlo, že jádra nesou vazbu jako kmeny slov (100–113 mbit) a „smysl sedí v jádrech“. Pozdější přísnější měření dalo zisk slova na jádrech 0,001; jediná vazba vede z konce slova do začátku dalšího (FAKTA F2, F17).

**Soubory:** `docs/log.md`

### Je skutečná mezera až před jádrem dalšího slova?
Otázka RemoteFox. Konec slova říká něco o začátku dalšího (šev). Kdyby začátek (`q`, `o`, `d`, `y`, `s`) patřil ke slovu před sebou, stála by mezera ve skutečnosti až před jádrem a začátek by se vázal na předchozí koncovku víc než na vlastní jádro. Změřilo se, co která část slova říká o které, v bitech nad zamíchanými částmi.

**Výsledek:** **ne. Začátek patří ke svému slovu.**

| co o čem | A, jak je psán | B, jak je psán | A, opatrně rozdělený | B, opatrně rozdělený |
|---|---|---|---|---|
| začátek ~ vlastní jádro | 0,579 | 0,571 | 0,587 | 0,474 |
| jádro ~ koncovka | 0,904 | 1,007 | 1,058 | 1,180 |
| začátek ~ koncovka téhož slova | 0,114 | 0,089 | 0,190 | 0,140 |
| koncovka ~ začátek dalšího slova | 0,037 | 0,116 | 0,044 | 0,154 |
| koncovka ~ jádro dalšího slova | 0,067 | 0,117 | 0,082 | 0,138 |
| jádro ~ začátek dalšího slova | 0,044 | 0,072 | 0,039 | 0,104 |

Začátek je s vlastním jádrem svázaný třikrát až patnáctkrát silněji než s koncovkou slova před sebou. Šev je skutečný, ale proti vazbám uvnitř slova malý. A přes mezeru nejde jen z koncovky na začátek: koncovka říká o jádru dalšího slova stejně nebo víc než o jeho začátku.

**Soubory:** `scripts/word_joints.py`, `data/word_joints_run.txt`, FAKTA D19

## 4. Mezera a oddělovače

### Je mezera daná okolními znaky?
Mezery se smazaly a vracely jen podle dvou znaků vlevo a dvou vpravo. Srovnání s 503 texty.

**Výsledek:** **platí.** Přesnost 94–96 %; okolí odstraní 68–80 % nejistoty mezery. Texty: medián 58 %, víc než Voynich B jen čínština v pinyinu (88–89 %) a kastilské astronomické tabulky (83 %). [V literatuře známé](docs/reserse/literatura_2026-10-01.md#5-predictability-of-spaces-from-surrounding-glyphs).

**Soubory:** `scripts/space_info.py`, `data/space_info.tsv`, FAKTA E11

### Je vysoký znak skutečný oddělovač slov?
Mezery zahozeny, text řezán před každým gallows. Kontrola: 450 textů bez mezer řezaných před stejně častým písmenem (medián zisku 0,094).

**Výsledek:** **platí** (není). Zisk kusu B 0,000, A 0,001; řez před `ch` nebo `d` vyjde stejně.

**Soubory:** `scripts/gallows_split.py`, `data/gallows_split.tsv`, FAKTA I9

### Gallows jako hranice slabik: vyjde po rozdělení jazyk?
Slova rozdělena před gallows a dosazena do slabik jazyků.

**Výsledek:** **staženo.** Okcitánština vypadala nadějně (14,1 % zásahů), ale férová kontrola se zamíchanými celými slovy dá 14,2 %; tři častá slova dělala 47 % zásahů.

**Soubory:** `scripts/split_gallows.py`, `docs/log.md`

### Mezery srovnané podle okolních znaků
Mezery přepsány podle většiny případů se stejným okolím a změřeno opakování znovu.

**Výsledek:** **platí.** Změní se 3,4 % (A) a 2,8 % (B) mezer; opakované trojice B stoupnou z 35,9 na 64,2 z tisíce. Nestálá mezera část opakování schovává.

**Soubory:** `scripts/agent_tests.py`, `docs/log.md`

## 5. Řádek, odstavec, stránka

### Je řádek zalomená próza?
Vazby uvnitř řádku a přes konec řádku. Kontrola: italština zalomená do stejných řádků a italština s úsekem věty na řádek.

**Výsledek:** **platí** (není). Znak → znak uvnitř / přes konec: B 247 / 5 mbit, A 138 / 4; zalomená italština 67 / 44. Publikováno i jinde.

**Soubory:** `scripts/lines.py`, FAKTA E1

### Je řádek verš?
Rým posledních slov řádků (kontrola Dalimil) a délka posledního řádku odstavce.

**Výsledek:** **platí** (není). Rým 1,06–1,21 (Dalimil 3,5–6,3); poslední řádek odstavce je kratší (0,56–0,71), verše mají řádky stejné.

**Soubory:** `scripts/lines.py`, FAKTA E6

### Vyplňují řádky šířku stránky?
Délka řádků v sekci receptů proti italštině sázené do šířky a proti úseku věty na řádek.

**Výsledek:** **platí.** 61,2 ± 6,4 glyfu (kolísání 0,10); úsek věty na řádek 0,61. Jestli je řádek samostatný obsah, nebo se zápis na začátku řádku jen resetuje, test vazby ob jedno slovo nerozhodl (signál v šumu).

**Soubory:** `scripts/line_shape.py`, FAKTA E2

### Má první slovo řádku znak navíc?
První slova řádků hledána ve slovníku slov ze středu řádků, celá a bez prvního znaku.

**Výsledek:** **platí.** `y s d p` jsou na začátku řádku 2,2–7× častější; po odříznutí je to běžné slovo v 88–96 %. Hypotéza „`y-/s-/d-` je jiné `qo-`“ neprošla.

**Soubory:** `scripts/line_start.py`, FAKTA E3

### Podle čeho se vybírá písmeno navíc?
Písmeno navíc zvlášť od slova pod ním.

**Výsledek:** **platí.** Před `t` je to `y` v 93 %, před `k` `y` 75 %, před `l` `o` 84 %, před `a` `s` 50 %. První znak základu dává o písmenu 0,63–0,80 bitu, řádek nad ním nejvýš 0,09.

**Soubory:** `scripts/extra_letter.py`, FAKTA E14

### `-am` a `g` na konci řádku
Podíl slov na `-m` na konci řádku a uprostřed.

**Výsledek:** **platí.** Na konci řádku A 11 %, B 20 %; uprostřed 1,8 a 0,6 %. `-am` bere místo více koncovkám najednou. Publikováno (Bowern & Lindemann 2021).

**Soubory:** `docs/log.md`, FAKTA E4

### Značí zdobné `p/f` začátek odstavce?
Podíl prvních slov odstavce začínajících na `p/f`.

**Výsledek:** **platí.** Recepty 59 %, herbář 43 %, jiné řádky 1 %.

**Soubory:** `scripts/recipes.py`, FAKTA E5

### Začínají recepty formulí nebo číslem?
První až čtvrté slovo 292 odstavců sekce receptů.

**Výsledek:** **platí** (ne). První slovo je ze 77 % různé, pět nejčastějších pokryje 10 %; na druhém a třetím místě žádná malá sada slov.

**Soubory:** `scripts/recipes.py`, FAKTA E10

### Mají recepty závěrečnou formuli?
Poslední slova odstavců.

**Výsledek:** **platí** (ne). Pět nejčastějších posledních slov pokryje 13 % (všechna slova 12 %); poslední dvojice jsou skoro všechny jedinečné.

**Soubory:** `docs/log.md`, FAKTA E10

### Formule v herbáři
Nejčastější trojice slov podle počtu stránek. Kontrola: kastilský Macer a italský Crescenzi.

**Výsledek:** **platí** (chybí). Voynich 4 z 95 stránek; Macer 37 ze 107, Crescenzi 23 ze 130. Ani po odloupnutí předpon a koncovek se formule neobjeví.

**Soubory:** `docs/log.md`, FAKTA E10

### Je první slovo stránky herbáře jméno rostliny?
Opakuje se první slovo na stránce víc než jiná slova? Opakovaná první slova prohlédnuta na skenech.

**Výsledek:** **platí** (není). Opakuje se 1,8× (druhé slovo 2,9×); po odříznutí iniciály je to běžné slovo. `pchor` stojí nad třemi různými rostlinami (f19r, f21r, f52v).

**Soubory:** `docs/log.md`, FAKTA E9, I16

### Je první slovo odstavce nadpis?
Podíl jedinečných slov na prvním místě odstavce a co zbyde po odříznutí prvního znaku.

**Výsledek:** **platí** (není). Jedinečnost (44–52 %) dělá přilepená gallows; pod ní je slovo, které se jinde vyskytuje v 61–78 %.

**Soubory:** `docs/log.md`

### Text zapsaný do tabulky a čtený po sloupcích
Vazba slov vedle sebe a pod sebou. Kontrola: latina v řádcích a latina transponovaná.

**Výsledek:** **platí** (není). Voynich B vedle 178, pod sebou 20 mbit; transponovaná latina 8 a 166.

**Soubory:** `scripts/transposition.py`, FAKTA E8

### Přeházená slova uvnitř řádku
Vazba na vzdálenost 1, 2, 3. Kontrola: jazyky s přeházenými slovy v řádku mají plochou křivku.

**Výsledek:** **platí** (nejsou). B 146 / 45 / 33 mbit, poměr 0,31 jako jazyky (0,21–0,32); přeházené jazyky 0,75–1,02.

*Novější (6. 10.): vrchol u sousedů dělá šev, a ten může vznikat až při psaní. Se švem odečteným a mezi vnitřními slovy řádku závěr neplatí: u rukou 2 a 3 je vazba o slovo dál skoro stejná jako u souseda a u ruky 3 se skutečné pořadí od přeházeného neliší ([zápis](#je-poradi-slov-v-radku-necim-vic-nez-svem), F25).*

**Soubory:** `docs/log.md`, FAKTA E7

### Čte se text pod sebou nebo šikmo?
Vazba slova na slovo o řádek níž s posunem −3 až 3. Kontrola: 517 textů zapsaných po sloupcích.

**Výsledek:** **platí** (nečte). Voynich −0,010 až 0,008; texty po sloupcích medián 0,186, tedy nejvýš dvacetina. Míra ukazuje asi pětinu skutečné vazby, platí jen srovnání.

**Soubory:** `scripts/grid_order.py`, FAKTA E15, N17

### První písmena řádků: abeceda nebo číslování?
Sloupec prvních znaků řádků v odstavcích.

**Výsledek:** **platí.** Abeceda ani číslování to není: řádky začínají skoro jen na `o s d y q t sh` a znaky se opakují. Je tam ale svislé pravidlo: stejný znak pod sebou A 5,5 % (zamíchané 14,2 %), po `o` chodí `q` 2,1×. Kalibrace na jiných rukopisech chybí.

**Soubory:** `scripts/line_initials.py`, FAKTA E12, E13

### Akrostich: zpráva v prvních znacích řádků
Tři kola: pořadí ve sloupci, paměť delší než jeden řádek, přímý pokus sloupec rozlomit proti 66 jazykům.

**Výsledek:** **slabé.** Sloupec má fakticky 8 znaků, takže záměna nad plnou abecedou to není. Zprávu se slitými písmeny test zachytí jen u 70 % jazyků (A) a 85 % (B). Dvě dřívější „uzavření“ byla po recenzích stažena.

**Soubory:** `scripts/acrostic.py`, `scripts/acrostic_order2.py`, `scripts/acrostic_solve.py`, FAKTA E16, N14

### Kolo na f57v a sloupce značek na f49v a f66r (přestěhováno)
Všechny zápisy (k 8. 10. je jich 64) o kole na f57v, o sloupcích jednotlivých znaků na f49v a f66r a o strojích postavených podle nich je od 5. 10. 2026 na jednom místě, v [zápisech pokusů](remotefox_analyza_kola_pokusy.md). Tady zůstává jen seznam:

- [Sloupce písmen na okraji stránek](remotefox_analyza_kola_pokusy.md#columns-of-letters-at-the-page-margins): platí.
- [Kruh na f57v](remotefox_analyza_kola_pokusy.md#the-circle-on-f57v): platí.
- [Jsou v rukopisu číslice jako zvláštní znaky?](remotefox_analyza_kola_pokusy.md#are-there-numerals-in-the-manuscript-as-special-signs): platí.
- [Je sloupec na f49v táž řada jako kruh na f57v? A sloupec na f66r?](remotefox_analyza_kola_pokusy.md#is-the-column-on-f49v-the-same-row-as-the-circle-on-f57v-and-the-column-on-f66r): společná zásoba tvarů platí, pořadí staženo.
- [Co ukáže sken f49v v plném rozlišení?](remotefox_analyza_kola_pokusy.md#what-does-the-full-resolution-scan-of-f49v-show): `e` ze sloupce není znak 16. místa řady na f57v.
- [Říká sloupec znaků na f49v něco o svých řádcích? (T5)](remotefox_analyza_kola_pokusy.md#does-the-column-of-signs-on-f49v-say-anything-about-its-lines-t5): o obsahu řádku nic měřitelného; řada sama je pevná.
- [Jsou v přepisu nebo na okrajích skenů další zapsané značky?](remotefox_analyza_kola_pokusy.md#are-there-further-written-marks-in-the-transcription-or-at-the-margins-of-the-scans): další řada značek není.
- [Je f57v nákres kotouče, na kterém se proti značce čte slovo?](remotefox_analyza_kola_pokusy.md#is-f57v-a-sketch-of-a-disc-on-which-a-word-is-read-against-a-mark): neplatí jako tabulka čtená po paprsku; obstojí jako výčet značek s textem.
- [Je f66r slovník? (znak ↔ slovo)](remotefox_analyza_kola_pokusy.md#is-f66r-a-dictionary-sign-word): slabé.
- [Šifry nad řadou sedmnácti značek (M8 až M11)](remotefox_analyza_kola_pokusy.md#ciphers-over-a-row-of-seventeen-marks-m8-to-m11): padá.
- [Je f57v doslovný nákres kotoučů? (F1 až F3)](remotefox_analyza_kola_pokusy.md#is-f57v-a-literal-sketch-of-discs-f1-to-f3): neplatí jako pomůcka na text.
- [Co říkají položky „značky a slovo“ na f57v?](remotefox_analyza_kola_pokusy.md#what-do-the-items-marks-and-word-on-f57v-say): slovo za značkami ze značek složené není a značky ho viditelně neurčují. Čtení „souřadnice v tabulce“ ani „klíč značka → hodnota“ položky nepodporují.
- [Střed f57v očima pěti čtenářů naslepo: z které strany je která postava a kdo na koho ukazuje](remotefox_analyza_kola_pokusy.md#the-centre-of-f57v-through-the-eyes-of-five-blind-readers-which-figure-is-seen-from-which-side-and-who-points-at-whom): „jedna postava otočená čtyřikrát“ se nepotvrdila, ani ukazování dokola.
- [Kolo postavené přesně podle f57v a rodina strojů nad ním (zkušební běh)](remotefox_analyza_kola_pokusy.md#a-wheel-built-exactly-after-f57v-and-a-family-of-machines-over-it-trial-run): skoro žádný výklad nejde přečíst zpět a skutečné kolo nedopadá líp než kontrolní.
- [Říká kolo, které znaky jsou písmena? (kostry slov ze znaků kola a ze zbytku)](remotefox_analyza_kola_pokusy.md#does-the-wheel-say-which-signs-are-letters-word-skeletons-from-the-signs-of-the-wheel-and-from-the-rest): padlo pro obě podoby „kostra je písmeno, zbytek výplň“.
- [Je střed kola návod k přeskládání slov?](remotefox_analyza_kola_pokusy.md#is-the-centre-of-the-wheel-a-guide-to-rearranging-words): trasa přes 17 poloh a 4 čtvrtiny padá, volné přeházení uvnitř řádku je otevřené.
- [Otáčí tabulku poslední znak předchozího slova?](remotefox_analyza_kola_pokusy.md#does-the-last-sign-of-the-previous-word-turn-the-table-state-from-the-seam): u rukou 2 a 3 ne, u ruky 1 nerozhodnuto.
- [Jsou dvojice značek záměna, a jsou to znaky ze začátků slov?](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-and-are-they-signs-from-word-beginnings): záměna na kraji slova to není; druhá značka je většinou znak z konce slova.
- [Poslední značka a první znak slova za ní k sobě patří](remotefox_analyza_kola_pokusy.md#the-last-mark-and-the-first-sign-of-the-word-after-it-belong-together): patří k sobě; nastavení, nebo odtržený první znak slova, nerozhodnuto.
- [Pomůcka podle teorie kola na krátkém textu (rychlý pokus)](remotefox_analyza_kola_pokusy.md#an-aid-after-the-wheel-theory-on-a-short-text-quick-experiment): otáčení schová pořadí řeči a jde číst zpět; šev pomůcka nedělá.
- [Pomůcka s krokem 2: začátek slova podle nastavení](remotefox_analyza_kola_pokusy.md#an-aid-with-step-2-the-start-of-a-word-by-setting): šev vznikne, protože je vložený; rukopisu se pomůcka blíží jen zčásti.
- [Jde pomůcka rozlousknout z vlastního výstupu? (první lamač)](remotefox_analyza_kola_pokusy.md#can-the-aid-be-cracked-from-its-own-output-the-first-cracker): nerozlouskl; nepravé kolo skóruje líp než pravé.
- [Mění stav to, co následuje po slově? Vrstvy teorie jednotlivě a uvnitř archu](remotefox_analyza_kola_pokusy.md#does-a-state-change-what-follows-a-word-layers-of-the-theory-singly-and-inside-a-sheet): vrstvy jednotlivě u rukou 2 a 3 nejsou; obě kola naráz otevřené.
- [Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu)](remotefox_analyza_kola_pokusy.md#is-the-seam-a-turn-of-the-wheel-one-division-of-starts-shifted-along-a-circle): padá spolehlivě.
- [Je sada znaků na kole táž jako sada znaků, které v knize stojí na okraji?](remotefox_analyza_kola_pokusy.md#is-the-set-of-signs-on-the-wheel-the-same-as-the-set-of-signs-that-stand-at-the-margin-in-the-book): sady se shodují (21 z 23); výklad „nastavení“ otevřený, sloupce nad jiné seznamy nevyčnívají.
- [Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?](remotefox_analyza_kola_pokusy.md#do-lone-signs-in-ordinary-text-stand-apart-like-the-marks-on-the-wheel): dvě třetiny visí na sousedním slově; o třetině měření nerozhodlo.
- [Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?](remotefox_analyza_kola_pokusy.md#does-a-line-start-avoid-the-start-of-the-line-above-it-and-which-part-of-it): platí u všech rukou; patří prvnímu znaku řádku jako takovému.
- [Chybí začátek slova tam, kde by zdvojil znak před sebou?](remotefox_analyza_kola_pokusy.md#is-a-word-start-missing-where-it-would-double-the-sign-before-it): platí pro `o` a `s`; celý šev to nevysvětlí.
- [Krátké řádky a zbytky popisků: dvě měření ke znaku na začátku](remotefox_analyza_kola_pokusy.md#short-lines-and-label-remnants-two-measurements-on-the-sign-at-the-start): znak navíc má i řádek o jednom slově (první výsledek stažen); první znak popisku klíč není.
- [Stačilo by prvnímu lamači víc textu?](remotefox_analyza_kola_pokusy.md#would-more-text-be-enough-for-the-first-cracker): při kolech naplno nepomůže, při kolech točených málo pomalu.
- [Je kolo stránky nějaké jednoduché dělení stránek?](remotefox_analyza_kola_pokusy.md#is-the-page-wheel-some-simple-division-of-pages): u rukou 2 a 3 nevyčnívá; padá slabě.
- [Je v textu rozvrh nastavení po řádcích?](remotefox_analyza_kola_pokusy.md#is-there-in-the-text-a-schedule-of-settings-by-lines): u rukou 2 a 3 není jako cyklus, který sám mění tabulku; u ruky 1 stopa cyklu tří.
- [Dá se dělení archů najít hledáním, bez hádání?](remotefox_analyza_kola_pokusy.md#can-the-division-of-sheets-be-found-by-search-without-guessing): nerozhodnuto.
- [Kolik textu by test obou kol naráz potřeboval?](remotefox_analyza_kola_pokusy.md#how-much-text-would-a-test-of-both-wheels-at-once-need): dvakrát až čtyřikrát víc slov na každý arch; z rukopisu rozhodnout nejde.
- [Druhý lamač: jde pomůcka rozlousknout z návaznosti?](remotefox_analyza_kola_pokusy.md#the-second-cracker-can-the-aid-be-cracked-from-linkage): zčásti: se známou čtvrtinou stránky a 48 tisíci slov; křehké.
- [Je začátek slova plně daný koncem předchozího slova a zbytkem slova?](remotefox_analyza_kola_pokusy.md#is-the-start-of-a-word-fully-given-by-the-end-of-the-previous-word-and-the-rest-of-the-word): ne; zčásti u rukou 2 a 3, slaběji u ruky 1.
- [Je koncovka slova daná zbytkem slova a stavem?](remotefox_analyza_kola_pokusy.md#is-the-word-ending-given-by-the-rest-of-the-word-and-the-state): ne; zbytek slova určí třetinu, předchozí slovo nic.
- [Který stav říká něco o začátku a o koncovce slova?](remotefox_analyza_kola_pokusy.md#which-state-says-something-about-the-start-and-the-ending-of-a-word): předchozí slovo (začátek) a stránka (koncovka); první znak řádku u rukou 2 a 3 nic, u ruky 1 slabá stopa.
- [Třetí lamač: posun stránky jako další neznámá](remotefox_analyza_kola_pokusy.md#the-third-cracker-the-page-shift-as-another-unknown): zčásti a nespolehlivě; čísla jednoho běhu kolísají o desítky bodů.
- [Je sloupec slov na f66r latina nebo jiný evropský jazyk přepsaná znak za písmeno?](remotefox_analyza_kola_pokusy.md#je-sloupec-slov-na-f66r-latina nebo jiný evropský jazyk-prepsana-znak-za-pismeno): ne, v 18 jazycích; jazyk pod záměnou by test poznal (I92).
- [Je řada abeceda po pořádku a zobáček prstence 4 nastavení?](remotefox_analyza_kola_pokusy.md#is-the-row-an-alphabet-in-order-and-is-the-beak-of-ring-4-a-setting): ne, ve třech podobách (I93).
- [Jsou páry značek záměna, kterou je vidět ve slovníku?](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-that-can-be-seen-in-the-vocabulary): dvojího druhu, nerozhodnuto (I94).
- [Jde čtvrtina kola po řádku dopředu?](remotefox_analyza_kola_pokusy.md#does-a-quadrant-of-the-wheel-go-forward-along-the-line): slabě ano, ale jako místo v řádku, ne stav (I95).
- [Jde s místem v řádku i počet `e` a smyčka vysokého znaku?](remotefox_analyza_kola_pokusy.md#does-the-count-of-e-and-the-loop-of-the-gallows-also-go-with-the-place-in-the-line): počet `e` ne, `k`/`t` ano (I96).
- [Je osm nápisů ve středu kola jazyk přepsaný znak za písmeno?](remotefox_analyza_kola_pokusy.md#are-the-eight-inscriptions-in-the-centre-of-the-wheel-a-language-transcribed-sign-for-letter): ne, v 10 jazycích a 6 čteních (I97).
- [Jsou slova na prstencích kola jazyk přepsaný znak za písmeno?](remotefox_analyza_kola_pokusy.md#are-the-words-on-the-rings-of-the-wheel-a-language-transcribed-sign-for-letter): ne; prstenec 1 jen tam, kam dosáhne nula (I98).
- [Je písmeno navíc na začátku řádku totéž co poslední znak slova před?](remotefox_analyza_kola_pokusy.md#is-the-extra-letter-at-the-start-of-a-line-the-same-as-the-last-sign-of-the-word-before): zčásti; stejný směr, ostřejší, nikdy před `q`; f49v ne (I99).
- [Vyrábí některé nastavení kola podle znaku slovo vedle něj?](remotefox_analyza_kola_pokusy.md#does-some-setting-of-the-wheel-make-the-word-next-to-a-sign-by-that-sign): ne, 825 teorií, listy náhoda, kniha jen tabulka písmene navíc (I100).
- [Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?](remotefox_analyza_kola_pokusy.md#is-the-transition-graph-of-the-centre-a-step-of-a-machine-and-is-the-word-an-output-of-the-transition-or-of-the-state): ne; Moore + šev, posun jde s řádkem (I101).
- [Je některý text stranou jen jazyk přepsaný znak za písmeno, bez šifry?](remotefox_analyza_kola_pokusy.md#is-some-text-on-the-side-only-a-language-transcribed-sign-for-letter-without-a-cipher): ne, 126 jednotek, 20 jazyků (I102).
- [Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?](remotefox_analyza_kola_pokusy.md#do-the-repeated-words-of-a-state-hold-and-which-features-of-a-word-are-the-key-and-which-the-content): skoro jen švem; klíč začátek a vysoký znak, obsah spíš konec (I103).
- [Říká znak před řádkem na f49v, f76r a f66r něco o celém řádku?](remotefox_analyza_kola_pokusy.md#does-the-sign-before-a-line-on-f49v-f76r-and-f66r-say-anything-about-the-whole-line): ne (I104).
- [Chová se některý glyf jako mezera?](remotefox_analyza_kola_pokusy.md#does-some-glyph-behave-like-a-space): vysoké znaky a lavice přerušují paměť víc než mezera (I105).
- [Je vysoký znak v lavici `e` + vysoký znak + `e`?](remotefox_analyza_kola_pokusy.md#is-the-gallows-in-a-bench-e-gallows-e): sedí se složeninou (I106).
- [Jsou lavice `ch` a `sh` běhy `e`?](remotefox_analyza_kola_pokusy.md#are-the-benches-ch-and-sh-runs-of-e): `ch` jako `ee`/`e`; `sh` jako `ee`/`e` s něčím navíc, `eye` se nepíše (I107).
- [Nese nevázaná část slova jazyk, jedno písmeno na slovo?](remotefox_analyza_kola_pokusy.md#does-the-unbound-part-of-a-word-carry-a-language-one-letter-per-word): ne (I108).
- [Čte řada jako abeceda po pořádku s některým otáčením list f66r?](remotefox_analyza_kola_pokusy.md#does-the-row-as-an-alphabet-in-order-with-some-turning-read-folio-f66r): ne, 7040 hypotéz (I109).
- [Má obsah slov v pořadí po řádku stavbu, bez jazyka?](remotefox_analyza_kola_pokusy.md#does-the-content-of-words-in-order-along-the-line-have-a-construction-without-a-language): ano, malá; jádro jako číslo drží asi čtyři slova, řádek má barvu (I110).
- [Je holé `c` přepisu `e`?](remotefox_analyza_kola_pokusy.md#is-bare-c-a-transcription-of-e): ne, je to načatá lavice kolem vysokého znaku (I111).
- [Odkud se bere barva řádku: z řádku, nebo ze stránky?](remotefox_analyza_kola_pokusy.md#where-does-the-colour-of-a-line-come-from-from-the-line-or-from-the-page): ze stránky (I112).

- [Stojí znak `v` jinde než na kole?](remotefox_analyza_kola_pokusy.md#does-the-sign-v-stand-anywhere-other-than-on-the-wheel): skoro ne, 14 z 15 výskytů je na f57v; bez kontroly.
- [Je na začátku prstenců nakreslená čára, a kde leží hranice čtvrtin?](remotefox_analyza_kola_pokusy.md#is-there-a-line-drawn-at-the-start-of-the-rings-and-where-does-the-boundary-of-the-quadrants-lie): ano, tři tahy na jedné přímce mimo střed; odečteno okem.
- [Co leží na jedné loukoti se znaky řady a kam míří nápisy středu?](remotefox_analyza_kola_pokusy.md#what-lies-on-one-spoke-with-the-signs-of-the-row-and-where-do-the-inscriptions-of-the-centre-point): prstence zarovnané nejsou; čáry od `d` skrz nápisy se sejdou, bez kontroly.
- [Která slova kola stojí i jinde v knize, a kde stojí `dairal`?](remotefox_analyza_kola_pokusy.md#which-wheel-words-stand-elsewhere-in-the-book-and-where-does-dairal-stand): 24 z 60 jen na kole; `dairal` nerozhodnuto; vzácná slova na stránkách s kruhy, bez kontroly.
- [Jsou prstence 1 a 3 jeden text, který se čte od třetího?](remotefox_analyza_kola_pokusy.md#are-rings-1-and-3-one-text-read-from-the-third): spoj drží (`v` a `v`, `saiin` a `daiin`), pořadí nerozhodnuto, „nevešel se“ ne.
- [Je první čtvrtina třetího prstence zápis přepisovacího pravidla se dvěma příklady?](remotefox_analyza_kola_pokusy.md#is-the-first-quadrant-of-the-third-ring-a-write-up-of-a-rewriting-rule-with-two-examples): dva příklady jsou na kole jediné, dvojčata v knize mají jen po sloučení `k`/`t`; jinde na kole ani v textu pravidlo není.
- [Čtou se prstence 1 a 3 zprava doleva?](remotefox_analyza_kola_pokusy.md#are-rings-1-and-3-read-right-to-left): ne, ani písmena ve slovech, ani položky za sebou; kontrola směr pozná.
- [Jdou sloupce listu f66r po některém prstenci kola?](remotefox_analyza_kola_pokusy.md#do-the-columns-of-folio-f66r-follow-some-ring-of-the-wheel): sloupec slov po čtvrtém prstenci pozpátku, 8 z 15; není nález: po kalibraci 4,3 % náhodných listů, a háčky, na kterých stojí dvě shody, jsou jeden tvar (I79).
- [Co stojí ve sloupci znaků f66r a odkud z kola to je?](remotefox_analyza_kola_pokusy.md#what-stands-in-the-column-of-signs-on-f66r-and-where-on-the-wheel-does-it-come-from): `sh`, 169 a 172; odkud z kola sloupec bere, nejde rozhodnout; `169v` jsou dva znaky.
- [Co dělá znak před řádkem s textem řádku na f66r a f49v?](remotefox_analyza_kola_pokusy.md#what-does-the-sign-before-a-line-do-with-the-text-of-the-line-on-f66r-and-f49v): nic čitelného, 147 měr; kontrola by plné pravidlo viděla.
- [Liší se čtvrtiny kola, a jdou nápisy středu se čtvrtinami, které spojují?](remotefox_analyza_kola_pokusy.md#do-the-quadrants-of-the-wheel-differ-and-do-the-inscriptions-of-the-centre-go-with-the-quadrants-they-join): ne víc, než unese počet rysů; bez kontroly.
- [Jdou přechody v textu téhož písaře najít na kole?](remotefox_analyza_kola_pokusy.md#can-the-transitions-in-the-text-of-the-same-scribe-be-found-on-the-wheel): podklad k dívání hotový; úhlopříčka v pořadí řady není (slabé), u čtvrtého prstence test nevidí.
- [Je šev pootočení prstenců skutečného kola?](remotefox_analyza_kola_pokusy.md#is-the-seam-a-turn-of-the-rings-of-a-real-wheel): u rukou 2, 3 a 5 ne jako krok po prstenci (do 7 až 13 % slov), u ruky 1 slabá stopa závislá na čtení; jako dva prstence proti sobě slabé.
- [Děje se s dvojicemi značek z kola něco v textu téhož písaře?](remotefox_analyza_kola_pokusy.md#does-anything-happen-in-the-text-of-the-same-scribe-with-the-pairs-of-marks-from-the-wheel): jsou to sousedé uvnitř slov, v obou pořadích; rozdíl mezi rukama, záměnu a oblek test nevidí (slabé).
- [Co říkají sloupce f66r o sobě navzájem, bez řádků textu?](remotefox_analyza_kola_pokusy.md#what-do-the-columns-of-f66r-say-about-each-other-without-the-lines-of-text): znaky nejsou varianty slova a sloupec není běžící text; slova se šablonou mají právě dva znaky a poslední souhlásku mezi nimi (slabé); slova sloupce psaná položkami kola jsou stopa na hraně (3 proti 0,7).
- [Jsou řádky f66r varianty jedné věty a proč mají stejný počet slov?](remotefox_analyza_kola_pokusy.md#are-the-lines-of-f66r-variants-of-one-sentence-and-why-do-they-have-the-same-number-of-words): ne víc než na jiných stránkách; počet slov dává šířka řádku (slabé).
- [Jsou háčky čtvrtého prstence, které přepis čte r a s, jeden tvar?](remotefox_analyza_kola_pokusy.md#are-the-hooks-of-the-fourth-ring-which-the-transcription-reads-r-and-s-one-form): ano, jeden tvar (čtyři běhy jednoho čtenáře, shoda 24 z 24); jestli `r`, nebo `s`, arch nerozhodl.
- [Je šev řada a čtvrtý prstenec pootočené proti sobě?](remotefox_analyza_kola_pokusy.md#are-the-seam-row-and-the-fourth-ring-turned-against-each-other): ne, od 10 až 20 % slov; pod tím otevřené.
- [Říká krok po čtvrtém prstenci šev ruky 1, a stojí to na tom, jak se prstenec čte?](remotefox_analyza_kola_pokusy.md#does-a-step-along-the-fourth-ring-say-the-seam-of-hand-1-and-does-it-stand-on-how-the-ring-is-read): slabá stopa, která stojí na jednom slově prstence (`teodar`; s ním 0,75 a 2,25 %, bez něj 7 a 14 %); ruce 2 a 3 nic.
- [Kde v odstavcích f66r a f49v stojí číslované znaky a co stojí u druhých řádků?](remotefox_analyza_kola_pokusy.md#where-in-the-paragraphs-of-f66r-and-f49v-do-the-numbered-signs-stand-and-what-stands-at-the-second-lines): 169 a 172 u druhých řádků odstavců na `t`, 195 ne; `sair` u druhých řádků jen na tomhle listu (slabé).
- [Je znak sloupce f66r počet nebo úhel na kole?](remotefox_analyza_kola_pokusy.md#is-the-sign-of-the-f66r-column-a-count-or-an-angle-on-the-wheel): počet od konce prvního prstence je stopa na hraně (3,6 %), na f49v nezopakováno; úhel nic.
- [Jsou slova sloupce f66r blíž tomu, co je psáno na kole, než stejně vzácná slova knihy?](remotefox_analyza_kola_pokusy.md#are-the-words-of-the-f66r-column-closer-to-what-is-written-on-the-wheel-than-equally-rare-words-of-the-book): tři slova jsou na kole celá (`saiin`, `sa` `l` `y`, `y` `dar`) a mají ve sloupci sourozence, ostatních osm blíž není; táž věc jako teorie 18, síla 1 : 15 až 1 : 170.
- [Je sloupec slov f66r blízko právě kolu f57v, a záleží na pořadí položek na kole?](remotefox_analyza_kola_pokusy.md#is-the-word-column-of-f66r-close-precisely-to-the-wheel-of-f57v-and-does-the-order-of-the-items-on-the-wheel-matter): první z 26 kruhových textů, ale jen díky značkám vedle sebe; na pořadí záleží a nese to `sa` `l` `y` (0,6 %; po započtení patnácti slov asi 3 %), pokud se to místo čte jako tři položky; přepis má `sal,y`; mezery v inkoustu to nerozhodnou (obě na hraně).
- [Jsou slova sloupce f66r slova z okrajů řádků?](remotefox_analyza_kola_pokusy.md#are-the-words-of-the-f66r-column-words-from-the-edges-of-lines): šablona sedmi slov končí hlavně na `-ry`/`-ly`, a to je známý konec slova z konce řádku (A28); šablona k tomu nic nepřidává, sloupec jako celek ne, slova kola ne.
- [Stojí značky ve skupinách od sebe jako položky, nebo jako písmena slova?](remotefox_analyza_kola_pokusy.md#do-the-marks-in-groups-stand-apart-as-items-or-as-letters-of-a-word): mezi obojím, blíž k položkám (medián 27 bodů proti 7 uvnitř slov a 39 až 41 mezi položkami): skupiny jsou na skenu skupiny.

### Je řádek záznam s políčky?
Kolik říká místo v řádku o slově, které tam stojí.

**Výsledek:** **platí** (není). 20,5 ± 2,3 mbit (hvězdy), 17,1 (herbář A), 6,5 (lázně); generátor bez obsahu −0,4.

**Soubory:** `scripts/line_fields.py`, FAKTA F15

### Opisoval písař z řádku nad sebou?
Podobnost slova ke slovům nad ním proti slovům jinde v předchozím řádku.

**Výsledek:** **platí** (nepotvrzeno). Efekt byl polohou v řádku: bez krajních pozic B +0,004, jazyky +0,023.

**Soubory:** `docs/log.md`

### Proud písmen v jednom rysu slova nebo po řádcích
Nese některý jednoduchý rys (poslední znak, délka, počet `e`…) proud písmen? Kontrola: písmena italštiny +0,58 bitu.

**Výsledek:** **platí** (nenese). Zisk rysu nejvýš 0,05 bitu; po řádcích nic kromě délky řádku, kterou dělá rozvržení kolem kreseb.

**Soubory:** `docs/log.md`, FAKTA F9

### Je řádek přeskládaný pytel termínů?
Srovnáno, jak „vyladěné“ je skutečné pořadí řádku proti 200 přeskládáním.

**Výsledek:** **otevřené.** B 0,786, generátor slovo po slově 0,787; test nerozhodl.

**Soubory:** `docs/log.md`

### Skáče slovník na hranici odstavce?
Sbírka hesel by měla mít skok slovníku mezi hesly. Kontrola: 71 textů s odstavci.

**Výsledek:** **slabé.** Metoda nerozlišuje: skutečné sbírky hesel mají skok malý nebo žádný a generátor má stejný jako Voynich B.

**Soubory:** `scripts/paragraph_step.py`

### Paralelní místa: vrací se úsek se změnou?
Zarovnání okolí všech dvojic výskytů vzácných slov; srovnání se stránkami se zamíchanými slovy.

**Výsledek:** **slabé.** Silných míst je 32 proti 7 u zamíchaných, nejdelší doslovně shodný běh jsou tři slova. Kalibrace na skutečných textech chybí.

**Soubory:** `scripts/parallels.py`, `docs/gramatika/PARALELY.md`

### Pravidla polohy, která viděli čtenáři
[Čtenáři](EXPERIMENTY_do_2026-10-29.md#sedm-ctenaru-cteni-ocima) a [tři gramatiky](EXPERIMENTY_do_2026-10-29.md#tri-lingviste-pokus-o-gramatiku) vypsali desítky pravidel typu „tohle slovo neotvírá řádek“. Každé spočítáno pro ruce 1, 2, 3 zvlášť proti náhodnému rozmístění na téže stránce, kde to šlo se zasazeným signálem.

**Výsledek:** **zčásti platí**. Drží: před `q` žádná řádková značka; `dy` a holé `aiin` neotvírají řádek; volné `s` před `a`/`o` a nikdy před `q`; otvírák `y cheeo l` + `k`/`t` v receptech; druhý řádek odstavce na `d`. Většina je důsledek už známých pravidel řádku a [švu](PROPERTIES.md#seam-between-words). Nedrží: `s` jako spojka, `dain`/`daiin` jako počítadlo, `daiin shey` jako formule, dlouhé odstavce jako slepená hesla.

**Soubory:** `scripts/todo_rules.py`, FAKTA P21–P32

### Je počet čárek v `ain`/`aiin` zvyk písaře, nebo archu?
Ruka 2 píše `ain` v lázních v 53 %, v herbáři v 19 %. Je to jiný písař, nebo jiné místo?

**Výsledek:** **nerozhodnuto, ale zvyk písaře to není**. U rukou 2 a 3 podíl kolísá mezi archy (lázně 27–69 %), u ruky 1 ne. Jednotkou je stránka až arch. Herbář ruky 2 se v několika rysech podobá ruce 5; rozhodlo by jen písmo na skenech.

**Soubory:** `scripts/todo_rules.py`, FAKTA P29

### Jdou začátky řádků pod sebou po kruhu? (T6)
Tabulka přechodů „první znak řádku → první znak řádku pod ním“ pro osm nejčastějších znaků. Zkoušeno všech 5 040 kruhových pořadí na polovině odstavců; měřen podíl přechodů o jedno nebo dvě místa po kruhu na druhé polovině. Proti řádkům zamíchaným v odstavci, pouhému vyhýbání stejnému znaku, zasazenému kruhu a náhodným oblibám dvojic bez kruhu.

**Výsledek:** **kruh se nepotvrdil, pouhé vyhýbání ale nestačí.** Krok po kruhu +0,100 (A) a +0,064 (B); zamíchání nejvíc +0,076 a +0,051, jen vyhýbání +0,005 a +0,002. Kotouč, který by nesl celou vazbu, dává +0,19 a +0,16. Stejný krok jako rukopis dají náhodné obliby dvojic bez kruhu (+0,097 a +0,087; rukopisu dosáhne 18 a 32 běhů ze 40). Úspornější popis je několik oblíbených dvojic (`o→q`, `q→ch`, `y→o`) a vyhýbání stejnému znaku.

**Soubory:** `scripts/todo_mechanism.py t6`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T6), FAKTA E21

### Jdou znaky navíc před řádky pod sebou v pevném pořadí?
Staré testy řady značek (T5, T6) braly první znak každého řádku, ale znak přidaný navíc je to jen u čtvrtiny řádků (A21). Test se zopakoval jen na oddělených znacích: 174 odstavců s aspoň dvěma takovými řádky, 508 znaků (`d p s t y`), 334 dvojic „označený řádek a nejbližší další označený“. Šest měr, každá proti týmž řádkům zamíchaným uvnitř odstavce; a tytéž míry na zasazené řadě, která se posouvá s každým označeným řádkem nebo s každým řádkem (30 % znaků náhodných), a na náhodných znacích, které se jen vyhýbají znaku nad sebou.

**Výsledek:** **řada to není. Znak navíc se neřídí znakem o řádek výš; zčásti jde za slovem, před kterým stojí, z větší části není určený ničím, co jsme měřili.**

| míra (odchylka od zamíchaného) | rukopis | zasazená řada, krok po značce | zasazená řada, krok po řádku | jen vyhýbání |
|---|---|---|---|---|
| stejný znak pod sebou | 29 % (−1,6) | 10 % | 15 % | 0 % (−7,5) |
| jednostrannost dvojic | −0,6 | +12,1 | +3,0 | 0,0 |
| nejlepší kruhové pořadí, krok o jedno | −1,8 | +11,2 | +3,8 | +0,6 |
| totéž, když pořadím hýbe každý řádek | +1,7 | +3,5 | +14,9 | +1,2 |
| co znak říká o dalším (bity) | 0,070 (−1,2) | 0,547 (+21,9) | 0,079 (+4,1) | 0,385 (+12,1) |

- **Pořadí kruhu z f57v** mezi znaky, které mají oba (`d p t y`): druhé místo ze šesti možných pořadí, odchylka +0,2. Sloupec z f49v má se znaky řádku společné jen `p` a `y`, takže se zkoušet nedá.
- **Znaky se ani nevyhýbají.** Stejný znak pod sebou stojí ve 29 % dvojic, tolik co při zamíchání. Vyhýbání a směr, které se dřív našly u prvních znaků řádků, tedy patří začátkům slov, ne znakům navíc.
- **Znak před odstavcem** o znaku prvního označeného řádku pod sebou nic neříká (0,084 bitu, zamíchané 0,124 ± 0,039).
- **Po rukách** vychází totéž; test tam zasazenou řadu najde s odchylkou 4 až 8.
- **S čím znak jde:** s prvním znakem slova za sebou 0,447 bitu (zamíchané 0,039), s rukou 0,103, s druhem stránky 0,095, s délkou řádku 0,009.

| slovo začíná na | `y` | `d` | `t` | `s` | `p` | řádků |
|---|---|---|---|---|---|---|
| `ch` | 40 % | 33 % | 16 % | 6 % | 6 % | 343 |
| `o` | 6 % | 2 % | 29 % | 58 % | 5 % | 199 |
| `sh` | 32 % | 51 % | 7 % | 9 % | 1 % | 175 |
| `a` | 18 % | 4 % | 57 % | 4 % | 16 % | 49 |

**Konec slova, které tam není, to taky není.** Uvnitř řádku stojí před slovy na `ch` slovo končící na `y` (29 %), `n` (24 %), `l` (20 %) nebo `r` (18 %); před slovy na `o` na `y` (35 %), `n` (23 %), `r` (19 %). Znak navíc je před `ch` `y` nebo `d` a před `o` `s` nebo `t`; `n`, `l` a `r` jako znak navíc nestojí nikdy. Znak navíc tedy není levá půlka švu.

**Náhodný znak, od kterého se pak píše dál jako od konce slova, to taky není** (tip RemoteFox). Kdyby znak navíc hrál roli konce předchozího slova, začínalo by slovo za ním tak, jak uvnitř řádku začínají slova po stejném znaku. Nezačíná: po slově na `-y` začíná další slovo na `q` ve 28 % a na `ch` ve 13 %; po znaku navíc `y` na `ch` v 58 %, na `sh` ve 24 % a na `q` nikdy. Rozdíl rozdělení je 0,66 u `y`, 0,72 u `d` a 0,51 u `s` (0 = stejné, 1 = nic společného) a není menší než proti jakémukoli slovu. Náhodná volba znaku s tím v rozporu není; v rozporu je jen to, že by se na něj slovo navazovalo švem.

**Čím řádek začíná.** První slovo bez znaku navíc začíná na `ch` v 6 % (uvnitř řádku 18 %) a na `a` v 1 % (6 %), zato na `y` ve 14 % (4 %), na `d` v 16 % (9 %) a na `s` v 10 % (3 %). Řádek tedy holým `ch`, `sh` nebo `a` skoro nezačíná; takové slovo dostane znak před sebe.

**Kolik z něj je určené.** Znak navíc nese 2,16 bitu. Začátek slova za ním z toho vezme asi 0,45, začátek slova a ruka dohromady asi 0,6. Zbývá kolem 1,6 bitu na označený řádek, které nevysvětluje slovo za ním, ruka, druh stránky, znak o řádek výš ani znak před odstavcem.

Znak navíc tedy není značka s vlastním pořadím, není to obdoba švu a není to ani tvar, který by slovo za ním jednoznačně určovalo. Má oblibu podle slova a jinak je volný. Výhrada: pravidlo, které znak odděluje, bere jen znak před běžným slovem, takže část dvojic (`t` a `s` před `o`, `t` před `a`) můžou být obyčejná slova na `to-`, `so-`, `ta-`, která uvnitř řádku stojí zřídka.

**Soubory:** `scripts/marks_order.py`, `data/marks_order_run.txt`, FAKTA A23, [spis Kolo a značky](remotefox_analyza_kola_pokusy.md)

### Dva klíče naráz: znamená znak řádku něco uvnitř své stránky?
Tip RemoteFox: klíče jsou dva, znak na začátku řádku a stránka. Stejný znak by pak na různých stránkách znamenal různé věci a počítání přes celý rukopis by to smazalo. Zkoušelo se to přímo: jsou si uvnitř jedné stránky (archu, ruky) dva řádky se stejným znakem podobnější než dva řádky s různým? Podobnost ve čtyřech pohledech: koncovky slov za prvním slovem, jejich jádra, slova sama, a jestli první slova začínají stejně. Nula: znaky zamíchané uvnitř stránky. Kontrola: zasazený klíč, kde znak × stránka nastaví koncovku u poloviny, pětiny nebo desetiny slov řádku. Dvě čtení klíče: znak přidaný navíc (717 řádků) a první znak každého řádku (3 578 řádků), to druhé i bez prvních řádků odstavců.

**Výsledek:** **klíč „znak × stránka“ v textu není, aspoň ne takový, který by měnil četnosti.**

| odchylka od zamíchaného, koncovky / jádra / slova | stránka | arch |
|---|---|---|
| znak navíc | −0,6 / +1,4 / +1,1 | +1,7 / +2,2 / +2,0 |
| první znak každého řádku | +3,4 / +3,0 / +3,6 | +5,1 / +5,4 / +6,0 |
| totéž bez prvních řádků odstavců | +2,0 / +1,2 / +2,4 | +2,4 / +2,4 / +3,3 |
| zasazený klíč, 10 % slov (koncovky) | +3,4 až +15,8 | +6,5 až +26,8 |
| zasazený klíč, 20 % slov (koncovky) | +10,7 až +54,7 | +18,0 až +70,3 |

- **Znak navíc:** na stránce nic. Klíč, který by nastavoval pětinu koncovek, by test viděl s odchylkou +10,7; desetinu už jen na hraně (+3,4), na archu jistě (+6,5).
- **První znak každého řádku:** malý signál, ale dělají ho hlavně první řádky odstavců, které začínají vysokým znakem a mají vlastní slova. Bez nich zbyde +1 až +3 a velikost rozdílu je dvacetina až desetina toho, co udělá klíč nad desetinou slov.
- **Co v pohledu „první slovo“ vychází silně** (+9 až +33), je známá věc: znak jde s tím, jak začíná slovo za ním (A23).
- **U ruky jako celku** mají řádky se stejným znakem navíc o něco podobnější koncovky (+4,8). Na stránce to mizí, takže to dělá rozdíl mezi archy: obliba koncovek i obliba znaků se mezi archy liší.

Test vidí jen klíč, který mění četnosti koncovek, jader nebo slov řádku. Klíč, který by měnil význam a četnosti nechal, nevidí; a u znaků navíc je na stránku průměrně šest řádků.

**Soubory:** `scripts/marks_page.py`, `data/marks_page_run.txt`, FAKTA A24, [spis Kolo a značky](remotefox_analyza_kola_pokusy.md)

### Čím řádek začíná: slovem se začátkem, nebo holým?
Znak navíc jde sejmout u čtvrtiny prvních slov řádku (A21), což vypadá jako ozdoba dávaná nahodile. Námitka RemoteFox: člověk nezdobí nahodile; dělá to u všech, u žádného, nebo u většiny. Spočítalo se to proto obráceně, na slovech, jak jsou psána: co stojí na místě, kde slovo může mít začátek (`q`, `o`, `d`, `y`, `s`). Každé slovo odstavců v řádcích o čtyřech a více slovech je buď se začátkem, nebo bez něj a začíná vysokým znakem, nebo holé (začíná na `ch`, `sh`, `a` nebo jinak).

**Výsledek:** **dělá se to u většiny řádků. Řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů, slovo uvnitř řádku v 60 %.**

| místo slova | se začátkem | vysoký znak | holé `ch`, `sh` | holé `a` | holé jiné | slov |
|---|---|---|---|---|---|---|
| uvnitř řádku | 51 % | 9 % | 27 % | 5 % | 8 % | 22 127 |
| první slovo řádku | 75 % | 9 % | 10 % | 0 % | 5 % | 3 161 |
| druhé slovo řádku | 39 % | 9 % | 39 % | 6 % | 7 % | 3 875 |
| poslední slovo řádku | 55 % | 8 % | 17 % | 9 % | 11 % | 3 875 |
| první slovo odstavce | 13 % | 85 % | 2 % | 0 % | 1 % | 714 |

- **Všechny tři ruce stejně:** první slovo řádku má začátek v 75, 74 a 77 % případů.
- **Čtvrtina se znakem navíc je jen viditelná část.** U většiny řádků už první slovo začátek má samo; přídavek je vidět jen tam, kde by ho jinak nemělo.
- **Druhé slovo řádku má začátků míň než jinde** (39 % proti 51 %) a holých `ch`, `sh` víc (39 % proti 27 %).
- **Odstavec totéž s vysokým znakem:** 85 % prvních slov odstavce začíná vysokým znakem, holé jsou 3 %.

Zbývá desetina řádků, které začínají holým `ch` nebo `sh`. Jestli jsou to výjimky s důvodem (krátké řádky, řádky u kresby, určitá slova), změřeno není.

**Soubory:** `scripts/line_start.py`, `data/line_start_run.txt`, FAKTA A25

### Co říká místo slova v řádku o slově?
Pro každé místo v řádku (první, druhé, třetí, uvnitř, třetí od konce, předposlední, poslední; řádky aspoň šesti slov, bez prvních řádků odstavců) se měřil podíl slov se začátkem, délka, podíl slov psaných jednou a slitých, a co místo říká o začátku, jádru a koncovce. Nula: slova zamíchaná uvnitř řádku. Čtyři korpusy, ruce 1, 2, 3. Kontrola: slovo se začátkem přesunuté na třetí místo v desetině až šesti desetinách řádků.

**Výsledek:** **zvláštní jsou okraje řádku, vnitřek skoro ne.**

| co místo říká (bity nad zamíchaným, ruce 1 / 2 / 3) | všechna místa | bez prvního a posledního slova |
|---|---|---|
| o začátku slova | 0,044 / 0,024 / 0,064 | 0,017 / 0,006 / 0,006 |
| o jádru | 0,067 / 0,067 / 0,089 | 0,016 / 0,008 / 0,023 |
| o koncovce | 0,064 / 0,060 / 0,090 | 0,007 / 0,006 / 0,016 |

- **Poslední slovo řádku:** psané jednou v 16,1 / 11,4 / 18,9 % případů (uvnitř 7,6 / 3,7 / 6,3 %) a slité v 18 / 34 / 38 % (uvnitř 9 / 15 / 18 %).
- **Druhé slovo řádku** má začátek ve 33 / 48 / 37 % případů, slovo uvnitř ve 48 / 56 / 49 %. Ze švu by vyšlo 47 / 55 / 47 %, šev to tedy není.
- **U ruky 2 záleží na prvním slově:** za prvním slovem se začátkem má druhé začátek ve 43,7 %, za prvním bez začátku v 56,6 % (−3,7 odchylky; na řádcích bez slitých slov −5,2). U rukou 1 a 3 je druhé slovo chudé vždy. Podle recenze se ale proti zvyku ruky uvnitř řádku okraj posouvá u všech tří rukou stejně (o −6,2 / −7,3 / −5,6 bodu); zvláštní na ruce 2 je jen znaménko jejího zvyku.
- **Kontrola:** posun o 11 až 18 bodů na jednom místě test vidí (5 až 16 odchylek), posun o 4 až 5 bodů ne.

**Soubory:** `scripts/line_unit.py place`, `data/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA A26, A27

### Dělá se na konci řádku se slovem něco jako na začátku?
Dvojče pravidla pro znak navíc: konec slova je označený, když jím poslední slovo řádku končí aspoň 1,5krát častěji než slovo před koncem. U takového slova se poslední znak sejme nebo zamění, když výsledek stojí před koncem řádků aspoň pětkrát a desetkrát častěji než slovo, jak je psáno; třetí druh doplňuje koncovku (zkrácené slovo). Plané zásahy: totéž na předposledním slově. Kontrola: nalezené změny zasazené obráceně na předposlední slova.

**Výsledek:** **na konci řádku stojí víc slov s určitými konci (`am`, `m`, `ry`, `ly`); že se tam znak přidává nebo zaměňuje, je čtení, které test neprokázal. Zkrácení vidět není. Přebytek slov psaných jednou nezmizí.**

[Recenze](docs/pozorovani/recenze_2026-10-05_a.md) ukázala, že tabulka níž neměří to, co jsem z ní četla. Konce se vybírají jako častější u posledního slova a pravidlo smí zasáhnout jen je; označený konec má 30,8 % posledních slov a 8,6 % předposledních. Slovo s takovým koncem je přitom „opravitelné“ skoro stejně často na konci řádku jako jinde (`m`: 48 % u posledního slova, 56 % u předposledního, 42 % uvnitř). Jistý fakt je tedy jen to, že na konci řádku je těch konců třikrát až čtyřikrát víc. Se stejnou referencí pro obě místa vychází planých zásahů 4,4 %, ne 3,5 %.

| zásah | poslední slovo | předposlední slovo (plané zásahy) | příklady |
|---|---|---|---|
| sejmutí znaku | 7,6 % | 1,4 % | `oly` → `ol` 39krát, `ary` → `ar` 16krát |
| záměna znaku | 8,9 % | 1,4 % | `m` → `r` 146krát, `m` → `l` 115krát |
| doplnění koncovky | 1,3 % | 1,4 % | |
| vše | 15,7 % | 3,5 % | |

- **Označené konce:** `am` 20krát častěji, `m` 18krát, `ry` a `im` 12krát, `om` 10krát, `ly` 5krát.
- **Kontrola:** zasazené sejmutí pravidlo vrátí v 69 % (u běžných slov v 91 %). Záměnu pozná v 52 % a správné slovo vrátí ve 32 %, protože `okam` jde číst jako `okal` i `okar`. Jako vrstva korpusu se proto hodí sejmutí `y` a jen označení `m`.
- **Slova psaná jednou, poslední slovo proti slovu uvnitř:** 17,3 proti 7,1 % (18,5 odchylky). Po pravidlu 15,9 %, po opatrném řezu 8,4 proti 3,8 %, po volném 6,7 proti 2,1 %. Délka slova nevysvětlí nic. Zbylá slova jsou z větší části slepence: 61 % jich opatrný řez dělí (uvnitř 40 %).

Pravidlo nezasáhne u vzácných slov a neví, co `m` nahrazuje.

**Soubory:** `scripts/line_unit.py end`, `data/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA A28, A29

### Je signál testu mřížky po řezu něco víc než místo slova v řádku?
Po rozdělení slitých slov dával test mřížky u rukou 2 a 3 signál vázaný na řádek (9 až 17 odchylek). Stejná statistika se změřila proti pěti nulám: zamíchaná celá stránka; slova rozdaná mezi stejná místa od začátku řádku; totéž a poslední slovo zůstává poslední; stejné místo a délka řádku napříč rukou; stejné místo a šev napříč rukou. Kontrola: rukopis sám přeskládaný mřížkou o devíti oknech ve čtvrtině, polovině a ve všech blocích.

**Výsledek:** **signál je místo slova v řádku. Vyloučení mřížky tím ale nezesílilo.**

- **Proti zamíchané stránce:** až +11,8 odchylky. **Proti nule, která drží místo od začátku řádku:** −0,3 až +5,3. **Když drží i to, jestli je slovo poslední:** −1,2 až +1,0. Zbytek signálu tedy dělalo poslední slovo řádku.
- **Napříč rukou** (délka řádku, šev): −3,1 až +0,2.
- **Kontrola je slabá:** proti nule držící místo je vidět jen mřížka přes všechny bloky (+2,6 až +5,4), ve čtvrtině a polovině bloků ne. Mřížka nad textem, kde slova na sebe nenavazují, nebyla tímhle testem dobře vidět ani dřív.

**Soubory:** `scripts/line_unit.py grille`, `data/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`, FAKTA E23

### Začíná písař za kresbou znovu jako na začátku řádku?
Otázka RemoteFox při úvaze o fragmentovaných stránkách: nedělá se u kreseb něco jiného než v souvislém textu, třeba nový začátek po každém přerušení? Třetina řádků na stránkách bylin je přerušená kresbou: text skončí, v cestě stojí rostlina a text pokračuje za ní. První slovo řádku je zvláštní (začíná na `d`, `y`, `s` dvakrát častěji než slovo uvnitř). Patří to levému okraji, nebo každému začátku psaní? Každé slovo textu odstavců, jak je psán, dostalo jedno z pěti míst; první řádky odstavců zvlášť.

> !! **Oprava po recenzi z 6. 10.** ([recenze](docs/pozorovani/recenze_2026-10-06_b.md)). První verze skriptu počítala slova na `sh` jako slova na `s` a začátky odstavců poznala jen z části. Tabulka a čísla níž jsou z opraveného běhu. Jev drží, ale „stejně často“ neplatilo, a z přepisu neplyne, že znak navíc není značka psaná do sloupce podél kresby.

**Výsledek:** **první slovo za kresbou začíná na `d`, `y`, `s` skoro tak často jako první slovo řádku (42 proti 48 %, uvnitř týchž řádků 16 %). Zvláštnost začátku nepatří jen levému okraji stránky.**

| místo | slov | začíná na `d`, `y`, `s` | psané jednou | končí na `m` | končí na `ly`, `ry` |
|---|---|---|---|---|---|
| první v řádku | 3 250 | 47,9 % | 18,7 % | 0,3 % | 0,3 % |
| první za kresbou | 750 | 41,7 % | 18,7 % | 1,9 % | 1,3 % |
| uvnitř (jen přerušené řádky) | 2 697 | 15,9 % | 10,5 % | 1,4 % | 0,7 % |
| uvnitř (všechny řádky) | 25 127 | 12,1 % | 11,1 % | 0,9 % | 0,9 % |
| poslední před kresbou | 658 | 32,4 % | 18,1 % | 2,9 % | 5,2 % |
| poslední v řádku | 3 855 | 24,0 % | 24,2 % | 15,6 % | 6,8 % |

- **Po rukou:** první v řádku / první za kresbou / uvnitř týchž řádků: ruka 1 42,1 / 42,9 / 17,4 %; ruka 2 46,0 / 37,1 / 12,4 %; ruka 3 56,7 / 39,1 / 8,5 % (jen 23 slov ze čtyř stránek). U ruky 1 stejně často, u rukou 2 a 3 o něco míň.
- **Proti slovům zamíchaným uvnitř kusu řádku:** +5,5 odchylky (ruka 1 +1,4, ruka 2 +5,6, ruka 3 +2,2).
- **Znak navíc podle pravidla korpusu** (z recenze): na začátku řádku 18,4 %, za kresbou 10,4 %, na druhém slově řádku 1,0 %. Tedy asi polovina, ne stejně.
- **Jev sedí jen na prvním slově:** druhé slovo za kresbou má 16,4 % proti 15,7 % uvnitř; krátké kusy psaní ani slovo `daiin` ho nedělají (z recenze).
- **Konec před kresbou** je konec jen napůl: slova na `-ly`, `-ry` tam stojí skoro jako na konci řádku (5,2 proti 6,8 %), slova na `-m` ne (2,9 proti 15,6 %). To sedí s A32.

Co z toho plyne a co ne: zvláštnost začátku se váže i na začátek psaní za kresbou, nejen na levý okraj stránky. Neplyne z toho, že znak navíc není značka psaná do sloupce: text vpravo od kresby má vlastní levý okraj přes několik řádků v 718 ze 751 případů, takže sloupec značek podél kresby vyloučený není. Stránky s kresbami v textu mají na slovo víc začátků a konců než souvislý text. Přepis značí přerušení jako `<->` (746×) a `<~>` (6×); obojí se bere jako kresba, na skenech to ověřené není.

**Soubory:** `scripts/drawing_restart.py`, `data/drawing_restart_run.txt`, FAKTA A35


### Přidává se na konci řádku znak, nebo tam stojí jiná slova?
Test, který podle recenze chyběl u konce řádku. Když se znak přidává nebo zaměňuje, musí na konci řádku obyčejného tvaru ubýt o tolik, o kolik pozměněného přibude. Rodina je kmen se svými tvary: pro `y` slovo na `-l` nebo `-r` a totéž s `y`; pro `m` tvary na `-r`, `-l` a `-m`. Jen rodiny, jejichž obyčejné tvary stojí uvnitř řádků aspoň pětkrát. Měří se, kolik slov rodiny stojí na daném místě řádku na tisíc slov a kolik z nich je pozměněný tvar; proti slovům zamíchaným uvnitř řádku. Očištěný korpus, řádky aspoň šesti slov bez prvních řádků odstavců.

**Výsledek (opraven týž den, viz [další zápis](#stoji-m-na-konci-radku-opravdu-misto-r-nebo-l-po-kmenech)):** **součet rodiny na konci řádku sedí, ale záměnu `m` za `r` nebo `l` to nedokazuje.** Původní závěr „`m` stojí místo `r` nebo `l`: to platí; přidané `y` se nepotvrdilo“ byl silnější než čísla.

| na tisíc slov, všechny ruce | poslední slovo | předposlední | uvnitř řádku |
|---|---|---|---|
| rodina `-r`, `-l`, `-m` celkem | 270 | 279 | 275 |
| z toho tvar na `-m` | 114 | 15 | 6 |
| z toho tvary na `-r`, `-l` | 156 | 263 | 269 |
| rodina `X`, `Xy` celkem | 206 | 280 | 282 |
| z toho tvar s `y` | 55 | 9 | 6 |

- **`m`:** váha rodiny je na konci řádku stejná jako jinde (270 proti 275, odchylka +0,1 od zamíchaného), jen se v ní tvar na `-m` zvedne z 6 na 114 a tvary na `-r` a `-l` klesnou o 113. Přibude přesně tolik, kolik ubude. U rukou 2 a 3 to sedí stejně (252 proti 249 a 229 proti 222); u ruky 1 rodiny na konci řádku ubývá (232 proti 320).
- **`y`:** tvarů s `y` je na konci řádku devětkrát víc (55 proti 6), ale úbytek obyčejných tvarů už celý vysvětlí `m`. Když se obě změny vezmou dohromady, přibude pozměněných tvarů 158 a obyčejných ubude 121; rodina je na konci řádku těžší (328 proti 292, +4,8 odchylky). Slova na `-ly` a `-ry` tam tedy z větší části stojí navíc, ne místo slov na `-l` a `-r`.

Co `m` nahrazuje (`r`, nebo `l`), z toho nevyplývá. Rodiny jsou vybrané podle slov uvnitř řádků, takže vzácné kmeny v testu nejsou.

**Soubory:** `scripts/line_end_shift.py`, `data/line_end_shift_run.txt`, FAKTA A30

### Stojí `m` na konci řádku opravdu místo `r` nebo `l`? (po kmenech)
Dotažení předchozího zápisu a čtyři úkoly k němu: vrstva korpusu pro `m` na konci řádku, co jsou slova na `-ly` a `-ry`, proč se ruka 1 chová jinak, a oprava kontrol v `scripts/line_unit.py` podle recenze. Váha rodiny se počítá zvlášť pro každý kmen a porovnává se s textem, kde je záměna zasazená (`r`/`l` → `m` na zamíchaném textu), a s textem, kde na konci řádku stojí jiná slova.

**Výsledek:** **rovnováha 270 proti 275 je součet dvou opačných posunů. Záměna z počtů neplyne a vyloučená není; u `y` vychází totéž.**

| na tisíc slov, všechny ruce | poslední slovo | uvnitř řádku |
|---|---|---|
| slova na `-am` | 135 | 5 |
| slova na `-ar` | 52 | 68 |
| slova na `-al` | 65 | 52 |
| slova na `-om` | 25 | 2 |
| slova na `-or` | 31 | 62 |
| slova na `-ol` | 45 | 105 |

- **Po kmenech:** nerovnost vah přes 39 kmenů dá chí kvadrát 401; zamíchaný text 48 ± 12. **Oprava po recenzi:** kontrola „zasazená záměna“ (47 ± 11) nic nezkouší, protože míra sčítá `r` + `l` + `m` a záměna ji změnit nemůže; a rodiny, které s `m` nesouvisejí, jsou na konci řádku stejně nerovné (7,3 až 8,9 na kmen proti 10,3). Věta, že ruce 2 a 3 vypadají jako text s jinými slovy, oporu nemá. Závěr „z počtů neplyne a vyloučeno není“ stojí.
- **Bez prahu na běžné kmeny** rodina na konci řádku přibývá (382 proti 327, +6,3): slova jako `ram`, `oram`, `alam`, `olkam`.
- **`y`:** stejný obraz (rukopis 224, zasazené `y` 50 ± 10, zasazená jiná slova 83 ± 18). U ruky 2 se součty pro `y` dokonce přesně vyrovnají (282 proti 279). Rozdíl „`m` je záměna, `y` je navíc“ byl jen volba, komu se připíše jediný úbytek slov na `-l` a `-r`.
- **Uhodnout `r`, nebo `l`:** z kmene, stránky a sousedního znaku 58 až 60 %, když „vždycky `r`“ dá 56 %. Vrstva `ends` v korpusu proto slovo jen označí: z 621 posledních slov na `-m` označí 381 a rozhodne 15. Na předposledním slově označí stejným pravidlem 55 ze 72, takže označení neznamená „tohle slovo bylo změněno“. Slovník se vrstvou skoro nezmění (B: 3 058 → 3 055 různých slov).
- **Slova na `-ly` a `-ry`:** 274 na koncích řádků, 118 různých, 69 % z nich stojí i jinde. Stojí všude, kde psaní končí: u okraje 71 na tisíc, na konci odstavce 63, před kresbou 52, jinde 8. Slova na `-m` hlavně u okraje (172, 89, 27, jinde 8,5). S délkou řádku ani se slovem před sebou nesouvisí (kontrola se zasazenou vazbou +11,2 odchylky, rukopis +0,1).
- **Ruka 1:** úbytek rodiny dělá složení, ne druh stránky, kresba ani délka řádku. Slova na `-ol` a `-or` se konci řádku vyhýbají u všech rukou (poměr konec ku vnitřku 0,33 / 0,74 / 0,43), slova na `-al`, `-ar`, `-am` tam přibývají (3,10 / 1,30 / 1,50); u ruky 1 je 83 % rodiny na `o`.
- **Opravené kontroly konce řádku** (`line_unit.py end`): „opravitelných“ posledních slov 17,7 % a předposledních 4,7 % (dřív 15,7 a 3,5). Pravidlo pro zkrácení by zkrácení nevidělo, takže „zkrácení vidět není“ je slabé.

Co z počtů nejde říct: jestli se na konci řádku znak mění, nebo tam stojí jiná slova. Kdyby konec řádku přitahoval slova na `a` + `r`/`l` a část z nich se psala s `m`, vyšla by stejná čísla.

**Soubory:** `scripts/line_end_m.py`, `scripts/line_end_y.py`, `scripts/line_end_hand1.py`, `scripts/corpus.py` (vrstva `ends`), `scripts/line_unit.py end`; výstupy `data/line_end_m_run.txt`, `data/line_end_y_run.txt`, `data/line_end_hand1_run.txt`, `data/line_unit_end_run.txt`; [dokument](docs/pozorovani/konec_radku_m.md); FAKTA A30 až A33

## 6. Pořadí slov

### Otisk jazyka přes graf „co za čím následuje“
Slova nahrazena čísly, porovnán graf přechodů mezi texty. Kontrola: dvě půlky téhož jazyka.

**Výsledek:** **slabé.** Mezi různými jazyky je metoda slepá: Voynich proti jazyku vyjde stejně jako zamíchaný Voynich (rozdíl ±0,02 u všech 24 jazyků) a porovnání půlek kolísá o 10–20 bodů.

**Soubory:** `scripts/markov_match.py`, `scripts/hop_match.py`, `scripts/cross_match.py`, `scripts/period_battery.py`, FAKTA K

### Dosazení: co kdyby slova Voynichu byla slova jazyka X?
Párování naučené na sudých stránkách, dosazené do lichých. Kontrola: čeština „přeložená“ stejným postupem a zamíchaný Voynich.

**Výsledek:** **platí.** Skutečný text +0,60 až +1,42, přeložená čeština −0,64 až −0,73, Voynich −0,86 až −1,03, zamíchaný Voynich −1,00 až −1,13. Dosazený Voynich pořadím jazyk nepřipomíná.

**Soubory:** `scripts/substitute.py`

### Vysvětlí nízkou shodu půlek jazyk s příponami?
Maďarština, finština, baskičtina stejným testem.

**Výsledek:** **platí** (nevysvětlí), s výhradou nestabilní míry. Finština 74 %, baskičtina 59 %, maďarština 52 %, čeština 52 %, Voynich B 30 %.

**Soubory:** `scripts/agglutinative.py`

### Pomáhá předchozí slovo hádat další? (zisk slova)
Model učený na polovině textu a zkoušený na druhé; pak přes všechny srovnávací texty.

**Výsledek:** **platí.** Zisk slova B 0,005, A 0,003 bitu; 503 textů nejméně 0,020 (sanskrtský lékařský spis ve verších), medián 0,25. Platí i na jádrech (0,001) a v každé sekci. [Jádro je publikované](docs/reserse/word_order_literature.md) (Reddy & Knight 2011, Rozanova & Temerev 2026).

**Soubory:** `scripts/lm_gain.py`, `scripts/lm_scan.py`, `data/lm_scan.tsv`, `docs/pozorovani/poradi_slov.md`, FAKTA F1, F2

### Co nulový zisk slova nevylučuje
Simulovaná šifra „písmeno na slovo“ a opisovací generátor stejným testem.

**Výsledek:** **platí.** Šifra 0,011, generátor Timm–Schinner 0,000. Nulový zisk tedy neříká „nesmysl“; říká, že slovo Voynichu není slovo otevřeného textu.

**Soubory:** `scripts/class_search.py`, `scripts/lm_gain.py`, FAKTA F3

### Kolik vazby sousedů je slovní a kolik hraniční?
Rozklad vazby na „jak další slovo začíná“ a „které slovo to je“, očištěno od tématu.

**Výsledek:** **platí.** B: hraniční část 245 z 249 mbit; slovní část 14–21 mbit, texty 43–376. První zápis měl chybu ve výpočtu a byl opraven.

**Soubory:** `scripts/lexical_share.py`, FAKTA F4

### Chybějí Voynichu funkční slova?
Jazyky bez členů a předložek mají slovní vazbu stejně nízkou. Ověřeno na četnostech.

**Výsledek:** **platí** (nechybějí). Deset nejčastějších slov pokryje 20–23 % jako v jazyce s funkčními slovy; bez funkčních slov by to bylo 4–7 %.

**Soubory:** `scripts/lm_gain.py`, `scripts/word_typology.py`, FAKTA C4

### Opakované dvojice slov
Podíl opakovaných dvojic nad zamíchaný text, próza i verš.

**Výsledek:** **platí.** Voynich 1,24–1,28×, všechny skutečné texty 1,49–4,59×. Nejméně ze všech.

**Soubory:** `docs/log.md`, FAKTA F5

### Lokální opakování: text, nebo opisování?
Opakování dvojic do 200 slov proti jednotlivým textům a opisovacímu generátoru.

**Výsledek:** **platí** po opravě. Voynich 1,9–3,2×, jednotlivé texty 1,5–3,7×, opisovací generátor 11–16×. Původní „jazyky 4,5–11ד bylo artefakt vzorků slepených z více děl (FAKTA N9).

**Soubory:** `docs/log.md`, FAKTA F7, N9

### Je totéž slovo zapsané pokaždé jinak?
Sloučení obměn (bez předpony, `ee → e`, `o → a`) a opakované dvojice znovu.

**Výsledek:** **platí** (nepotvrzeno). Opakované dvojice po sloučení klesnou (B 1,24 → 1,09); slabé opakování je vlastnost textu, ne obměn zápisu.

**Soubory:** `docs/log.md`

### Schovávají se funkční slova v předponách?
Krátká slova v italských receptech přilepena k dalšímu slovu.

**Výsledek:** **platí** (neschovávají). Opakované dvojice po přilepení stoupnou na 3,9–18, ne klesnou.

**Soubory:** `docs/log.md`

### Opakování slova ob jedno (ABA)
Zarovnaná opakování na vzdálenost 1–4 a podíl sledů typu `chedy qokain chedy`.

**Výsledek:** **platí.** ABA: B 2,6×, A 1,9× nad očekávání; jazyky 0,5–1,15; Timm–Schinner 49×. Jinak jen hrbol na vzdálenosti 2 (B 1,97 / 1,11 / 1,03 / 1,06; generátor 4,1 / 5,7 / 4,2 / 4,9).

**Soubory:** `scripts/facts.py`, FAKTA F6, F8

### Zbytková vazba sousedů bez slučování
Plná vazba slovo → slovo po odečtení tématu a posledního znaku.

**Výsledek:** **otevřené.** B má asi 0,09 bitu, které held-out model nevidí; stejně vypadá simulovaná šifra. Nic nevylučuje ani neprokazuje.

**Soubory:** `docs/log.md`

### Sahá syntax tříd slov za souseda?
Vazba tříd na vzdálenost 2 nad to, co dá řetězec sousedů.

**Výsledek:** **slabé.** Přebytek B 28, A 13 mbit; jazyky 12–51. V rozsahu jazyků, nerozhoduje.

**Soubory:** `scripts/order_null.py`, FAKTA F10

### Slovosled: hledí častá slova dopředu, nebo dozadu?
Podíl informace, kterou nejčastější slova nesou o následujícím slově.

**Výsledek:** **staženo.** Vyšlo, že B má nerománský slovosled (0,48 proti 0,54–0,63). Na jádrech ale míra jazyky nerozlišuje a u Voynichu ji maskují hraniční jevy.

**Soubory:** `docs/log.md`, FAKTA N4, K

### Slabika s nástupem a kodou na okrajích slova
Kdyby okrajové znaky slov byly okraje slabik, třídy by na sebe navazovaly.

**Výsledek:** **platí** (není). Slabikové proudy textů mají zisk tříd kolem 1 bitu (0,95–1,06), Voynich 0,10 a 0,04.

**Soubory:** `docs/log.md`

### Smysluplná slova, pořadí v řádku zamíchané
Slova z téhož řádku by souvisela na všech vzdálenostech víc než slova z téhož odstavce. Kalibrace na zamíchané italštině a latině (+22 až +40 mbit).

**Výsledek:** **slabé.** Voynich kolem nuly ± 20; oslabeno, ne vyloučeno.

**Soubory:** `docs/log.md`, `HYPOTHESES.md`

### Většina slov jsou nuly, obsah je jen v označených slovech
Sled slov vybraných podle 16 rysů (začátek, gallows, konec, délka) a později proudy podle sedmi značek.

**Výsledek:** **slabé.** Žádný proud nenese jazykový sled (zisk nejvýš 0,004, později −0,007 až 0,035). U malých proudů test nemá sílu; libovolné podmnožiny nezkoušeny.

**Soubory:** `scripts/line_key.py`, `docs/log.md`

### Mají skutečné seznamy a tabulky návaznost slov?
Zisk slova u glosáře, tabulek, pozemkové knihy, kuchařek.

**Výsledek:** **platí** (mají). *Alphita* 0,15, algorismus 0,13, astrologické a astronomické tabulky 0,31–0,60, pozemková kniha 0,43. „Seznam“ dá nulu jen při náhodném pořadí položek.

**Soubory:** `scripts/lm_scan.py`, FAKTA F11

### Víc náhodných zápisů téhož slova
Každé slovo 503 textů dostalo 1, 4, 8, 16 zápisů; hledal se text, který dá zároveň 8,4–9,6 bitu na slovo a zisk slova do 0,025.

**Výsledek:** **platí** (nevyrobí). Do okna se netrefí žádný text při žádném počtu zápisů.

**Soubory:** `scripts/homophone_scan.py`, `data/homophone_scan.tsv`, FAKTA F12

### Je obsah jen ve vzácných slovech?
Vyhozeno 50 a 200 nejčastějších slov, změřen zbytek.

**Výsledek:** **platí** (není). Zisk slova 0,000 a 0,000 (texty 5 % 0,037 a 0,011); opakované dvojice 1,8–1,9× a 1,2–1,5× (texty medián 10× a 33×).

**Soubory:** `scripts/rare_stream.py`, `data/rare_stream.tsv`, FAKTA F13

### Má pořadí slov směr?
V jazyce má dvojice slov své pořadí („de la“, ne „la de“). Změřena asymetrie pořadí.

**Výsledek:** **platí.** B 0,176, A 0,138; zamíchané kolem −0,01; 503 textů nejméně 0,37, medián 0,59. Nejjednosměrnější dvojice jsou rozdělené kousky slov (`or ain` 64/3) a dvojice podle [švu](PROPERTIES.md#seam-between-words).

**Soubory:** `scripts/order_asymmetry.py`, `data/order_asymmetry.tsv`, FAKTA F14

### Přeskakování slov: je vazba ob jedno nebo dál?
Zisk ze slova o 1 až 12 míst zpět. Kontrola: 517 textů.

**Výsledek:** **platí.** Ruce 1–3: 0,021–0,047 na vzdálenosti 1, na vzdálenosti 2 už 0,001–0,004; texty medián 0,201 / 0,070 / 0,030. Míra ukazuje asi pětinu skutečné vazby.

**Soubory:** `scripts/word_distance.py`, FAKTA F16, N17

### Je pořadí rozbité pevným pravidlem na dálku?
Zisk ze slova až o 300 míst zpět. Kontrola: latina rozdaná do 17 sloupců má hrot na vzdálenosti 20.

**Výsledek:** **platí** (není). Žádný hrot, nejvýš 0,004.

**Soubory:** `scripts/agent_tests.py`

### Která část slova říká něco které části dalšího slova?
Každé slovo rozděleno na tři části, změřeno všech devět dvojic na vzdálenosti 1–4.

**Výsledek:** **platí.** Jediná vazba vede z koncovky do začátku hned dalšího slova (0,03–0,11); na vzdálenostech 2–4 je všech 81 políček v šumu. Začátek a konec téhož slova o sobě skoro nevědí (předpona → koncovka 0,04–0,11). Absolutní bity této míry byly staženy, platí srovnání.

**Soubory:** `scripts/part_attention.py`, FAKTA F17, G10, N17

### Opakované řady tří až šesti slov
Každý pevný zápis by zachoval opakované fráze. Kontrola: 517 textů.

**Výsledek:** **platí** jen pro ruce 1 a 3. Čtveřic z tisíce: syrový přepis 0,0–0,8, texty 5 % 13,8, medián 87. Po srovnání mezer a sloučení variant má ruka 2 čtveřic 29,3, tedy v rozsahu textů; její řady jsou z šesti nejčastějších slov. „V textu chybějí“ staženo.

**Soubory:** `scripts/repeats.py`, `scripts/order_beyond_seam.py`, FAKTA F18, N13

### Kolik pořadí zbývá nad rámec švu?
Kontrola, která šev zachová přesně: slova se prohazují jen mezi místy se stejným prvním a posledním znakem.

**Výsledek:** **platí.** Zisk nad šev 0,021 / 0,042 / 0,023 (ruce 1–3); texty nejméně 0,031, medián 0,111. U rukou 1 a 3 pod všemi texty, u ruky 2 na dolním okraji.

**Soubory:** `scripts/order_beyond_seam.py`

### Ozvěna: vrací se stejné jádro?
Vazba jádro → jádro u dvojic, kde se šev jader nedotýká.

**Výsledek:** **platí.** Jediná vazba mezi jádry je opakování téhož jádra do tří čtyř slov (`kch` po `kch` 2,3–3,2×, `pch` po `pch` 4–5×).

**Soubory:** `scripts/core_order.py`, `PROPERTIES.md`

### Hledání skrytých tříd slov
Stroj hledá jakékoli rozdělení slov do 12 tříd s vazbou ob jedno slovo. Kontrola: latina zasazená do textu návodu.

**Výsledek:** **slabé.** Zasazenou zprávu metoda nenajde ani při plné hustotě; nic nevylučuje.

**Soubory:** `scripts/hidden_class.py`

### Slovník stránek: pomalý drift, nebo obsah?
Podobnost slovníku stránek herbáře A podle vzdálenosti v pořadí čtení.

**Výsledek:** **platí.** Na vzdálenost 1/2/3/9/33 stránek 0,122 / 0,099 / 0,096 / 0,097 / 0,087; žádný pomalý drift.

**Soubory:** `docs/log.md`, FAKTA H10

### Kolik paralelních míst mají skutečné texty a text bez obsahu?
Hledání míst, která se vracejí s obměnou, puštěné na dvaceti skutečných textech stejné délky, na textu z generátoru bez obsahu a na zamíchaných stránkách se zasazenými kopiemi. K tomu: leží dvojice na témž archu, u téže ruky, a co se v nich mění.

**Výsledek:** **platí.** Skutečné texty mají proti vlastnímu zamíchání typicky dvacetkrát víc míst (rukopis 1,6×) a opakují doslova (85–97 % shodných slov, rukopis 53 %). Generátor bez obsahu má paralel stejně jako rukopis. Opisování uvnitř archu není vidět; dvojice drží u ruky a oddílu jen proto, že každá ruka má svou zásobu slov. V paralelách se nemění nic zvláštního.

**Soubory:** `scripts/todo_parallels.py`, `scripts/parallels.py`, `docs/gramatika/PARALELY.md`, FAKTA F21

### Existuje skutečný text se shluky jako rukopis a bez návaznosti slov?
Spojené dvě tabulky přes 505 textů: shluky častých slov, obliba koncovek po úsecích a zisk z předchozího slova.

**Výsledek:** **neplatí** (takový text v korpusu není). Shluky a obliba koncovek návaznost nesnižují; při stejně bohatém slovníku má nejbližší text zisk patnáctkrát až dvacetkrát vyšší než rukopis.

**Soubory:** `scripts/todo_anchors.py bursts`, FAKTA P40

### Opakované řady slov ruky 2: co to je
Výpis všech opakovaných čtveřic až šestic po srovnání mezer a sloučení tvarů, proti zamíchání, švu a generátoru.

**Výsledek:** **platí, že je jich víc** (29 z tisíce proti 18 ze švu a 3–4 z generátoru), ale jsou na dolním okraji skutečných textů a jsou to návraty několika slov, ne formule z obsahových slov.

**Soubory:** `scripts/todo_anchors.py runs`, `data/todo_anchors.tsv`, FAKTA P41

## 7. Koncovky

### Shodují se koncovky sousedních slov?
Podíl sousedů se stejnou koncovkou a různým jádrem. Umělé kontroly: „razítko“ (koncovka losovaná, vyjde 1,00) a „setrvačnost“ (3,26).

**Výsledek:** **platí** (neshodují). B 1,04, A 1,10–1,14; románské a slovanské jazyky 1,36–1,71, germánské 1,10–1,17, střední angličtina 0,98.

**Soubory:** `scripts/endings.py`, `scripts/ending_languages.py`, `scripts/period_battery.py`, `data/period_results.txt`, FAKTA G1

### Zúžení jazyků podle shody koncovek
Úvaha: jestli koncový znak nese skutečnou koncovku, zbývá germánský jazyk, angličtina, francouzština nebo italština a latina bez samohlásek.

**Výsledek:** **staženo.** Podmínka neplatí: koncovky nekopírují koncovky slov jazyka a slovo není slovo jazyka (FAKTA N2).

**Soubory:** `docs/log.md`, `data/period_results.txt`

### Odkud bere koncovka informaci?
Hádání koncovky z jádra, z předchozí koncovky a ze začátku dalšího slova.

**Výsledek:** **slabé.** Slepá ulička: kontrola „slovník s náhodnými koncovkami“ (0,54) padne mezi jazyky (0,34–0,67), test nic nerozliší.

**Soubory:** `scripts/ending_source.py`

### Řídí předchozí slovo koncovku dalšího?
V latině slovo *in* určuje koncovku dalšího slova. Kontroly: razítko a slovník s náhodnými koncovkami (0,9 %).

**Výsledek:** **platí** (neřídí). Voynich 0,6 % nejistoty konce; jazyky 0,8–14 %.

**Soubory:** `scripts/ending_government.py`, FAKTA G2

### Krátká slova přilepená dopředu (hebrejský pravopis)
Krátká slova evropských jazyků přilepena k dalšímu slovu, s i bez samohlásek.

**Výsledek:** **platí** (nepomáhá). Vzdálenost otisku od Voynichu se zhorší (italština 0,334 → 0,392 až 0,487).

**Soubory:** `scripts/glued.py`

### Nese koncovka něco o druhu slova?
Podobnost okolí slov se stejnou koncovkou.

**Výsledek:** **platí.** Koncovka nese 2,24 z 8,9 bitu slova; podobnost okolí při stejné koncovce 1,29× (italština 1,33×). Koncovky nejsou jen ozdoba, ale sousedy se neřídí.

**Soubory:** `docs/log.md`, FAKTA G3

### Profil konců slov: chybí `-s` a `-t`
Poslední znaky slov proti dobovým jazykům.

**Výsledek:** **platí** jako popis. B: `y` 45 %, `n` 17, `l` 14, `r` 14; žádný skutečný text tu kombinaci nemá. Výklad „italorománština“ je **staženo** (viz další položka).

**Soubory:** `scripts/candidate_check.py`, FAKTA G4

### Jsou konce `n/l/r` odpadlé samohlásky severoitalského nářečí?
Předpověď: nářeční text s psaným odpadáním samohlásek bude mít Voynichův profil. Agent sehnal starolombardštinu, janovštinu, furlanštinu, piemontštinu, rétorománštinu, sardinštinu.

**Výsledek:** **staženo.** Předpověď padla: žádný text nemá kolem 50 % souhláskových konců jen na `n/l/r` bez `-s/-t`. Janovština má správnou sadu, ale jen 26 % souhláskových konců.

**Soubory:** `scripts/candidate_check.py`, `data/period/MANIFEST_apocope.md`, `docs/log.md`, FAKTA N3

### Kdy zmizí shoda koncovek? (simulace severoitalského zápisu)
Italština a benátština s odhozenými koncovými samohláskami a s jedním znakem pro všechny koncové samohlásky.

**Výsledek:** **staženo** jako doklad jazyka. Shoda vyjde 0,98–1,02 (Voynich 1,04), u jazyků s `-s` 1,21–1,23. Měření drží, ale stálo na hypotéze „slovo = slovo jazyka“, která padla.

**Soubory:** `docs/log.md`

### Platí zkracování častých slov? (Zipf)
Délka nejčastějších slov proti průměru, na slovech a na jádrech.

**Výsledek:** **platí.** Na slovech ne: top 20 / průměr B 0,96, A 0,70 (jazyky 0,44–0,67). Na jádrech ano: korelace četnost × délka −0,39 jako v jazycích.

**Soubory:** `docs/log.md`, FAKTA C5, C6

### Typologie koncovek: kolik je konců a kolik jich bere jeden kmen
Nápad RemoteFox. Počet konců na 90 % slov a počet konců na kmen, 503 textů.

**Výsledek:** **platí.** Konců na 90 % slov 11–24; do rozsahu se dostane jen klasická čínština v pinyinu (19–21). Konců na kmen A 3,03, hvězdy 2,47, lázně 1,95; texty nejvýš 2,39. Nejbližší skupina je 2,7–3,5 daleko (dva různé jazyky 2,4).

**Soubory:** `scripts/ending_typology.py`, `scripts/burst_scan.py`, FAKTA G5, G6

### Mění se koncovky s místem v textu? („počasí“)
Kolik blok textu ví o koncovce. Nejdřív proti osmi herbářům, pak proti 450 textům.

**Výsledek:** **slabé.** 91–143 mbit; texty medián 62, 95 % 126, maximum 280. Voynich je nahoře mezi heslovitými texty, ne mimo. Tvrzení „1,5–4× víc než v herbářích“ staženo: platilo jen na osmi vybraných textech.

**Soubory:** `scripts/burst_scan.py`, `scripts/part_dispersion.py`, `data/burst_scan.tsv`, FAKTA G7, N7

### Jak volná je koncovka při známém zbytku slova?
Podíl nejistoty posledního znaku, který zbyde.

**Výsledek:** **platí.** Voynich 23–33 %; texty medián 8,5 %, nejvíc 22 % (čínština po slabikách 40–50 %); římské číslice 49 %.

**Soubory:** `scripts/ending_typology.py`, FAKTA G8

### Je zpráva v proudu koncovek?
Zisk z předchozí koncovky. Kontrola: proud písmen 503 textů (nejméně 0,22).

**Výsledek:** **platí** (není). Asi 0,03 bitu nad zamíchaný řádek. Místo v koncovce je (3,4–3,7 bitu na slovo), ale nemá pořadí.

**Soubory:** `scripts/ending_channel.py`, FAKTA G9

### Drží si kmen svou koncovku a začátek na jiném archu?
Návrh agenta-kodéra. Stejný kmen ve dvou různých blocích, podíl shody nad náhodu.

**Výsledek:** **platí** po opravě. Konec 0,28 / 0,35 / 0,34 (ruce 1–3), začátek 0,32 / 0,51 / 0,50; texty 5 % 0,48 a 0,68, medián 0,70 a 0,95. Původní „3× proti 7ד a „začátek si nedrží vůbec“ staženo (různé řezy).

**Soubory:** `scripts/ending_fidelity.py`, FAKTA G12, N15

### Mají koncovky třídy? (T4)
Podmínka pro zkratku hesla (M2): koncovky by měly tvořit třídy zaměnitelných podob. Jádra o aspoň třech znacích se 2 až 6 výskyty, dvojice výskytů na různých arších. Hledá se rozdělení koncovek do 4 až 6 tříd na polovině jader a měří se shoda na druhé, proti náhodným rozdělením stejného tvaru. Dvakrát: všech 16 koncovek, a jen 12 plných. Kontroly: `gen_e`, zkratka nad latinou a italštinou, třídy zasazené do ruky 3, 79 skutečných textů.

**Výsledek:** **skok, který čeká M2, nepřišel; slabé třídy jsou.** Se všemi koncovkami vyjde 0,63 až 0,67, ale dělá to rozdělení „skoro všechno v jedné třídě a `n`, `r`, žádná zvlášť“ (`gen_e` 0,48). Jen plné koncovky se 4 třídami: 0,47 / 0,34 / 0,40 u rukou 1 / 2 / 3 proti 0,30 / 0,23 / 0,23 bez slučování; `gen_e` 0,29; skutečné texty 5 % 0,65. Společné skupiny rukou 2 a 3 jsou `al ar am ain`, `ey edy`, `eey eedy`, tedy koncovky se stejným začátkem, ne zaměnitelné podoby jedné třídy. Kontrola na zkratce se známými třídami nevyšla; síla testu stojí na třídách zasazených do ruky 3.

**Soubory:** `scripts/todo_mechanism.py t4`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T4), FAKTA oddíl L

## 8. Slovník

### Kolik informace nese slovo?
Entropie slov proti jazykům a poměr k odhadu z informace na znak.

**Výsledek:** **platí.** B 8,91, A 9,11 bitu (jazyky 8,3–11,3). Slovo je skoro úplně popsané pravidlem „který znak smí po kterém“ (poměr 1,14–1,17; jazyky 1,6–2,0). Starší „slovo nese polovinu informace“ staženo.

**Soubory:** `scripts/facts.py`, FAKTA C1, A5, N1

### Je slovo slabika?
Slabiky mají malý uzavřený slovník; porovnán podíl jednorázových slov.

**Výsledek:** **platí** (není, podle slovníku). Podíl jednorázových slov 0,66 (italská slova 0,67, slabiky 0,33); typů na token 0,19 (slabiky 0,08).

**Soubory:** `scripts/forward.py`, FAKTA C2

### Proč je tolik jednorázových slov?
Délka a pravděpodobnost jednorázových slov.

**Výsledek:** **platí.** Jsou delší (6,0 proti 4,9 glyfu) a pro pravidla písma méně pravděpodobná; část krátkých jsou zlomky se vzácnými glyfy, tedy šum přepisu.

**Soubory:** `scripts/gen_a.py`, FAKTA C7

### Je slovník otevřený? (šifra „písmeno → slovo z tabulky“)
Růst slovníku s délkou textu. Kontrola: tabulková šifra se 40 slovy na písmeno.

**Výsledek:** **platí.** Heapsův exponent A 0,69, B 0,65 (jazyky 0,75–0,84), tabulková šifra 0,24. Šifra s konečnými tabulkami slov vyloučena.

**Soubory:** `docs/log.md`, FAKTA C3

### Kolik textu pokryje deset nejčastějších slov?
Srovnání s jazyky.

**Výsledek:** **platí.** 20–23 %; italština 0,20, kastilština 0,24, latina 0,16.

**Soubory:** `scripts/word_typology.py`, FAKTA C4

### Je text moc, nebo málo náhodný? (lidé píšící nesmysly)
Postřeh RemoteFox. Bohatost slovníku v oknech 150 slov u Voynichu, 481 textů a 36 lidí.

**Výsledek:** **platí.** Voynich 0,57–0,72, texty 0,57–0,82, lidé 0,47–0,98 (v pásmu textů 16 z 36). Voynich leží tam, kde skutečné texty; lidé se rozptylují na obě strany.

**Soubory:** `scripts/human_randomness.py`, FAKTA C9

### Jsou mezi častými slovy rovnoměrně rozložené značky? (T2)
Zkratka hesla (M2) čeká malou stálou množinu slov, která se neshlukují, i když se jejich části shlukují. Pro 60 nejčastějších slov každé ruky změřeno shlukování v blocích 200 slov a totéž předpovězené z četnosti jádra a koncovky. Kontroly: `gen_e`, `gen_d`, zamíchaná ruka 3, zkratka nad latinou a italštinou, čtyři pevná slova vložená do `gen_e`, 409 skutečných textů.

**Výsledek:** **předpověď M2 se nepotvrdila, test ale nerozhodl.** Značek: ruka 1 žádná, ruka 2 žádná, ruka 3 pět (`chedy`, `ol`, `chckhy`, `air`, `okair`); `gen_e` a `gen_d` po dvou, `gen_d` právě `ol` a `chckhy`. Rukám 2 a 3 není společná žádná. Vložená pevná slova test najde ve 26 případech ze 40, ale na zkratce M2 označí jen 3 z 55 a 3 z 59 značek, takže negativní výsledek M2 v téhle podobě nevylučuje. Ruka 2 má mezi 20 nejčastějšími slovy rovnoměrných 0,25 (medián textů 0,70).

**Soubory:** `scripts/todo_mechanism.py t2`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T2), FAKTA oddíl L

### Je slovo slabika, když se slitá slova rozdělí?
„Slovo je slabika“ se odložilo, protože slabiky mají malý uzavřený slovník a rukopis velký otevřený (C2). To se měřilo na textu, jak je psán. Po rozdělení slitých slov má rukopis polovinu až třetinu slovníku, takže se totéž změřilo znovu: jazyk B ve čtyřech korpusech proti proudu slabik 40 textů v latince (dělení u samohlásek, slabiky za sebou bez mezer) a proti slovům týchž textů. Vždy prvních 20 000 jednotek.

**Výsledek:** **slabika to není, ale z jiného důvodu než dřív.** Velikostí slovníku rozdělený rukopis mezi slabiky patří. Nepatří tam pořadím a tím, jak slovník roste.

| míra | rukopis, jak je psán | opatrně rozdělený | volně rozdělený | slabiky (nejméně / medián / nejvíc) | slova (nejméně / medián / nejvíc) |
|---|---|---|---|---|---|
| různých jednotek v 10 000 | 1 807 | 995 | 834 | 545 / 813 / 1 362 | 1 149 / 2 050 / 3 455 |
| z nich jednou | 65 % | 62 % | 55 % | 26 / 35 / 47 % | 44 / 59 / 70 % |
| jednou ze všech jednotek | 11,8 % | 6,2 % | 4,5 % | 1,6 / 2,9 / 5,7 % | 5,1 / 12,3 / 22,4 % |
| růst slovníku z 10 000 na 20 000 | 1,82krát | 1,72krát | 1,58krát | 1,23 / 1,30 / 1,47krát | 1,33 / 1,57 / 1,82krát |
| entropie jednotky (bity) | 8,91 | 7,50 | 7,38 | 7,38 / 7,86 / 8,69 | 7,83 / 8,96 / 10,51 |
| deset nejčastějších | 22 % | 32 % | 31 % | 17 / 24 / 29 % | 13 / 25 / 35 % |
| délka jednotky | 4,48 | 3,70 | 3,55 | 2,31 / 2,54 / 2,99 | 3,83 / 4,40 / 6,00 |
| opakované dvojice proti zamíchaným | 1,24krát | 1,13krát | 1,15krát | 1,57 / 1,90 / 2,69krát | 1,35 / 1,82 / 4,54krát |
| co jednotka říká o další (bity) | 0,142 | 0,286 | 0,350 | 0,350 / 0,547 / 0,920 | 0,144 / 0,426 / 0,869 |

- **Co se mezi slabiky vešlo:** počet různých jednotek, entropie a u volného řezu i podíl jednotek psaných jednou ze všech.
- **Co se nevešlo:** podíl různých jednotek psaných jednou (55 až 62 % proti nejvýš 47 %), růst slovníku (1,58 až 1,72krát proti nejvýš 1,47krát) a opakované dvojice (1,13 až 1,15krát proti nejméně 1,57krát).
- **Pořadí je slabší než u slabik i u slov.** Dvojice sousedů se v rukopisu opakují míň než ve kterémkoli ze 40 textů, ať se čtou po slabikách, nebo po slovech.

Rozdělený rukopis je tedy směs: slovník velký jako slabiky, otevřený jako slova, pořadí slabší než obojí. Výhrada: část slov psaných jednou jsou zbylá slití a šum (A20), takže otevřenost slovníku je zčásti věc přepisu a mezer. Dělení na slabiky je hrubé (jen podle samohlásek, bez pravidel jazyka).

**Soubory:** `scripts/syllable_units.py`, `data/syllable_units_run.txt`, FAKTA C10

## 9. A a B, písaři, arch

### Jsou A a B dva jazyky?
Tři měření: podobnost grafů slov, otisk chování slov a koncovky jader.

**Výsledek:** **platí** (jeden slovník [ve dvou podobách](MANUSCRIPT.md#two-forms-of-the-text-a-and-b)). Vzdálenost A–B 2,00 je menší než kolísání uvnitř A (2,66); jádra si drží preference koncovek (korelace 0,84–0,92), část `o`-koncovek A je v B `e`-koncovka (`chol` ↔ `chedy`).

**Soubory:** `scripts/word_typology.py`, `docs/log.md`, FAKTA H1, H2

### Shlukují se častá slova?
Počty téhož slova v sousedních blocích proti hodu mincí. Kontroly: šifra s pevným klíčem (0,9–1,0), generátor bez obsahu (1,0–1,2), 450 textů.

**Výsledek:** **platí.** 1,46–1,72; texty 1,05–1,80. Tímhle padla šifra „písmeno na slovo“ s pevným klíčem. Samo shlukování je běžná vlastnost textů.

**Soubory:** `scripts/dispersion.py`, `scripts/burst.py`, `scripts/burst_scan.py`, FAKTA H3

### Co se shlukuje: slova, nebo rodiny tvarů?
Která slova chodí po stránkách spolu a která se vytlačují.

**Výsledek:** **platí.** „Společníci“ mají stejný konec v 91 % (náhodné dvojice 26 %); 11 společníků proti 1 rivalovi (hvězdy), 8 : 0 (herbář A). Šifra s kolísající volbou zápisu by dávala rivaly.

**Soubory:** `scripts/burst_structure.py`, `scripts/pages.py`, FAKTA H4

### Která část slova nese stránku?
Kolísání četnosti předpon, jader a koncovek mezi bloky.

**Výsledek:** **platí** zčásti. Žádná část slova není rozprostřená rovnoměrně. Odhad informace u veličin s tisíci hodnot je nespolehlivý (vyšlo jádro + koncovka víc než celé slovo).

**Soubory:** `scripts/part_dispersion.py`, FAKTA H8, K

### Je jednotkou arch pergamenu?
Dva listy jednoho archu ležely písaři na stole spolu, v knize jsou daleko od sebe. Permutační test.

**Výsledek:** **platí.** Herbář A, rozdíl koncovek: tentýž list 1,66, tentýž arch 1,65, sousední list z jiného archu 2,15; p ≤ 0,0005. Platí ve všech 7 složkách herbáře A. Strana archu nerozhoduje. [V literatuře známé](docs/reserse/literatura_2026-10-01.md#1-the-sheet-bifolio-as-a-unit-of-text).

**Soubory:** `scripts/sheet_test.py`, FAKTA H5, O

### Jde text za obrázkem, nebo za výrobní dávkou?
Pozdní herbářové stránky proti ranému herbáři a proti farmacii.

**Výsledek:** **platí** (za dávkou). Vzácný slovník: pozdní herbář × farmacie 0,117, × raný herbář 0,060.

**Soubory:** `docs/log.md`, FAKTA H6

### Kolik „knoflíků“ má počasí archu?
Hlavní osy profilů archů proti slovům rozdaným náhodně.

**Výsledek:** **platí.** Celý rukopis: první osa 35× nad šum, 52 % kolísání; je to přechod A→B. Uvnitř herbáře A dvě stejně silné osy (7× a 9×).

**Soubory:** `scripts/sheet_climate.py`, FAKTA H7

### Je přechod A→B plynulý, nebo skokový? (přepínač `cho/che`)
Ověření [tvrzení z literatury](docs/reserse/literatura_2026-10-01.md#2-the-continuum-between-a-and-b) (Parisel 2026b) naším měřením po stránkách.

**Výsledek:** **platí** s protipříkladem. Dva hrby (0,2–0,3 a 0,8–1,0), ale 58 z 205 stránek leží mezi 0,3 a 0,7; naším měřením plynulý se dvěma hrby. Parisel měří jiný rys.

**Soubory:** `docs/log.md`, `docs/reserse/literatura_2026-10-01.md`, FAKTA O

### Dvě vrstvy slova: stálá kostra a proměnlivá výplň?
Které rysy slova se mění s archem a jestli je některý znak rozprostřený rovnoměrně.

**Výsledek:** **platí** (hypotéza neprošla). Nejvíc se s archem mění drobné volby (počet `e` před `y` 9,2 %, `a/o` před `l/r` 6,4 %), nejmíň délka slova (1,3 %). Rovnoměrný není žádný znak (`o`, `k` 11–14 %, `e` 21–60 %).

**Soubory:** `scripts/climate_features.py`, `scripts/layers.py`, FAKTA H8, H9

### Součet tvarů jednoho písmene musí být rovnoměrný
Šifra po písmenech nemůže skrýt stálou četnost písmen; hledaly se „tiché směry“.

**Výsledek:** **slabé.** Počet směrů se nedá spolehlivě určit: přísné kritérium napočítá 5, volné 34 tam, kde je jich 21.

**Soubory:** `scripts/stable_classes.py`, FAKTA K

### Pravidla písma po rukách
Co mají všichni [písaři](SCRIBES.md#what-all-have-in-common) společné a co je osobní.

**Výsledek:** **platí.** Společné: `q` na začátku 98–100 %, `n` na konci 97,5–100 %. Osobní: šev (ruka 1 +0,0, ruka 2 +10,9, ruka 3 +7,2 až +7,5 bodu), `-am` na konci řádku 6 / 11,5 / 20–21 %. Styl jde za rukou, ne za „jazykem“.

**Soubory:** `scripts/hands.py`, FAKTA H11

### Hlavní výsledky zvlášť pro každou ruku
[Síto](EXPERIMENTY_do_2026-10-29.md#sito-faktu) a hlavní míry pro ruce 1–5.

**Výsledek:** **platí.** Zisk slova 0,002 / 0,003 / 0,002; shluky 1,44 / 1,70 / 1,40; sítem B projde 16 / 21 / 20 z 21. Ruce se dělí na dvě skupiny podle švu (2 a 3 silný; 1, 4, 5 slabý). Z 52 archů píše 50 jedna ruka.

**Soubory:** `scripts/hands_full.py`, FAKTA H12

### Ruka 4: je prstenec řádek?
Ruka 4 píše hlavně do prstenců zodiaku. Stejné míry jako u ostatních rukou, prstenec jako řádek, proti stejně velkým vzorkům z rukou 1 až 3.

**Výsledek:** **neplatí** (prstenec není řádek). Písmo a stavba slova jsou společné, ale začátek prstence nemá značku, tři čtvrtiny prstenců začínají tvarem popisku a `qo-` skoro chybí. Slovníkem leží mezi A a B.

**Soubory:** `scripts/todo_debts.py hand_four`, FAKTA H13

### Dá se z obliby koncovek seřadit archy podle pořadí psaní?
Nejkratší cesta přes archy podle jejich profilu, proti pořadí v knize a ve složkách.

**Výsledek:** **neplatí**. Vidět jsou shluky podle oddílu a dávky, ne řada. Na skutečných textech rozřezaných na kusy metoda pozná pořadí jen u pětiny až čtvrtiny, takže slabší postup by přehlédla.

**Soubory:** `scripts/todo_debts.py seriation`, FAKTA H14

### Jak daleko jsou od sebe A a B, měřeno stálou mírou
Okna po 5 000 slovech: kolik bitů navíc stojí model jednoho okna na druhém, proti dvojicím skutečných textů (táž kniha, jiná kniha v jazyce, příbuzné jazyky).

**Výsledek:** **platí** (jeden slovník). A × B 2,0–3,7 bitu na slovo; táž kniha 0,7, jiná kniha v jazyce 4,2, příbuzné jazyky 8,4.

**Soubory:** `scripts/todo_debts.py similarity`, FAKTA H15

### Rozptyl faktů síta
Jsou rozsahy [v sítu](#sito-faktu) užší než chyba, se kterou míry měříme?

**Výsledek:** **platí** (rozsahy jsou dost široké). Skutečný rozptyl dělá to, že ruce nejsou stejné, ne výběrová chyba. Past: bootstrap s vracením stránek sám vyrobí opakovaná slova.

**Soubory:** `scripts/todo_debts.py spread`, FAKTA H16

### Popisky v textu proti Ponzimu a shluky slabik
Dvě dlužná srovnání: naše „47 % [popisků](PROPERTIES.md#labels-and-pictures) se v textu nenajde“ proti Ponziho „47 % se najde“; a jestli se slabiky skutečných textů shlukují jako slova rukopisu.

**Výsledek:** rozpor není (výskyty proti typům). Slabiky se shlukují míň: rukopisu dosáhne 7 % textů, s rovnoměrnou výplní žádný.

**Soubory:** `scripts/todo_debts.py labels`, `scripts/todo_debts.py syllables`, FAKTA I21, I22

### Je obliba koncovek archu poloha na kruhu? (T1)
Kotouč pootočený jednou za arch (M1) čeká, že obliby koncovek leží na prstenci a že existuje jedno kruhové pořadí koncovek, ve kterém má každý arch zvýšený jeden souvislý oblouk. Archy (nebo stránky od 150 slov) popsané podíly 16 koncovek; měřeny hlavní osy, prstenec v rovině prvních dvou os, oblouk na odložené polovině archů a korelace sousedů na kruhu. Vedle rukopisu zasazený kotouč, rodiny koncovek se společnou oblibou a nezávislé zvyky; k tomu `gen_e`, `gen_d` a 82 skutečných textů.

**Výsledek:** **otevřené; čistý kotouč se nepotvrdil.** Ruka 1: prstenec 0,35 jako zasazený kotouč, ale oblouk 0,09 proti 0,24 u kotouče, tedy pořadí, které by drželo na odložené polovině, se nenašlo. Ruka 2 si odporuje podle jednotky (po stránkách prstenec 0,50, po arších 0,13 z 11 bodů). U ruky 3 test nemá sílu. Proti mnoha nezávislým zvykům mluví ruce 1 a 2: obliby koncovek spolu drží (sousedé 0,20 a 0,14 až 0,29 proti 0,00 až 0,03 u zvyků). Nejblíž číslům je pár skupin koncovek se společnou oblibou.

**Soubory:** `scripts/todo_mechanism.py t1`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T1), FAKTA oddíl L

### Jsou za skupinami textu klíče nebo pootočené rotory? (počasí jako klíč)
Otázka RemoteFox: počasí archu je podezřelé; není to změna klíče? Text vzatý třemi způsoby: celá ruka, řádky podle prvního znaku řádku, stránky a archy. Dvě míry. (1) Zostří se text uvnitř skupin: index koincidence začátků, jader, koncovek a celých slov uvnitř skupin proti týmž řádkům rozdaným do stejně velkých skupin. (2) Je rozdíl přejmenování, nebo obliba: klíč mění, co tvar znamená, takže koncovka X jedné skupiny pak bere jádra, která v druhé bere koncovka Y; koncovky (a jádra) se mezi dvěma sadami řádků spárují podle profilu a počítá se, kolik jich dostalo jiného partnera než sebe. Kontrola: osm nejčastějších koncovek jedné sady pootočených o krok. Zvlášť i jen stránky bez kreseb (recepty a stránky jen s textem; ruka 3 má 11 119 slov, ruka 2 1 782).

**Výsledek:** **platí (klíč ani rotor to není), s jednou výjimkou u počtu čárek.** Uvnitř ruky se mezi stránkami z obou konců hlavní osy počasí nepřejmenuje nic: 0 přesunutých koncovek a 0 jader u všech tří rukou; zasazené pootočení o krok najde test s odchylkou přes +180. Arch proti ostatním: 40 srovnání, medián −0,2, nad +3 dva archy. Počasí je obliba: index koincidence koncovek je po arších o 12 až 16 % vyšší a celých slov o 27 až 36 %, po stránkách o 4 až 6 % a 10 %. Podle prvního znaku řádku se text nezostří (začátky a koncovky do +1 %, jádra +1 %); liší se jen první řádky odstavců (`p`: `edy` ↔ `ey`, `am` ↔ `ar`), což je známé pravidlo `p`/`f` před `e`. Co se přejmenovává: `ain` ↔ `aiin`. Na archu T3 ruky 3 (f105, f114) je `aiin` 17,7 % proti 10,7 % jinde a `ain` 3,1 % proti 7,1 %, a mezi rukou 1 a rukama 2 a 3 se `ain` ruky 1 chová jako `aiin` druhých (0,78 proti 0,49 se sebou), `or` jako `ol`, jádro `cho` jako `cheo` a `k` jako `chk`; šest koncovek z šestnácti, zisk 0,078 proti 2,2 u zasazeného rotoru. Stránky bez kreseb dávají totéž. Meze: test vidí přejmenování koncovek a jader, ne klíč nad celými slovy nebo začátky; index koincidence nemá zasazenou kontrolu.

**Soubory:** `scripts/group_keys.py`, `data/group_keys_run.txt`, `data/group_keys_run_text_only.txt`, FAKTA H17

## 10. Jazyky a korpusy

### První srovnávací texty (29. 9.)
Devět jazyků z Gutenbergu, Wikisource a Lipska.

**Výsledek:** **slabé.** Žánr ani doba neseděly (moderní okcitánština a katalánština, Caesar, verš). Později nahrazeno dobovými korpusy.

**Soubory:** `docs/log.md`

### Dobové korpusy
Agenti stahovali texty z let 1300–1500 a pak další jazykové rodiny.

**Výsledek:** **platí.** Nejdřív asi 30 mil. slov ve 24 skupinách, pak Středomoří (17 skupin) a exotické jazyky (37 skupin); podle tabulky 87 skupin a 675 textů. Staročeské texty a albánština jen pro soukromou analýzu.

**Soubory:** `scripts/period_battery.py`, `scripts/corpus_table.py`, `data/JAZYKY.md`, `data/period/MANIFEST_mediterranean.md`, `data/period/MANIFEST_exotic.md`

### Otisk z 12 rysů přes všechny jazyky
Vzdálenost otisku Voynichu od každého jazyka.

**Výsledek:** **slabé.** Otisk vidí písmo, ne jazyk: žádný prostý jazyk blíž než 0,305, nejblíž simulované písmo bez samohlásek u skoro všech jazyků stejně.

**Soubory:** `scripts/period_battery.py`, `scripts/forward.py`, FAKTA K

### Určení jazyka přes slabiky
Otisk posloupnosti slabik jazyka proti posloupnosti slov Voynichu. Kalibrace: 8 z 8 při jednom kódu na slabiku, 6 z 8 při dvou.

**Výsledek:** **slabé.** Nerozhodnutelné: náskok vítěze (0,002 a 0,012) je menší než náskoky, při kterých kalibrace chybovala.

**Soubory:** `scripts/syllable_id.py`, FAKTA K

### Dosazování slabik: „slovo, guláš, slovo“
Kolikrát dvě sousední dosazené slabiky dají skutečné slovo jazyka. Kontrola: zamíchaný Voynich.

**Výsledek:** **platí** (není slabika za slabiku s jedním kódem). Italština: text 20,9 %, Voynich 4,9 %, zamíchaný Voynich 4,9 %. FAKTA tuto metodu zároveň řadí mezi ty, které se nemají používat jako důkaz.

**Soubory:** `scripts/syllable_fill.py`, FAKTA K

### Určení jazyka podle chování slov
Rysy nezávislé na pravopisu. Kalibrace: 33 ze 48 půlek najde svou druhou půlku.

**Výsledek:** **slabé.** Zkreslené žánrem: u všech půlek Voynichu vyhrála francouzsko-italština, ale jen jako verš; kastilské a okcitánské verše vyšly ještě blíž. Pořadí se mezi půlkami mění.

**Soubory:** `scripts/word_typology.py`, `data/period/MANIFEST_candidates.md`, FAKTA K

### Stejný žánr: Voynich proti lékařským textům
Sekce Voynichu proti lékařské próze osmi jazyků.

**Výsledek:** **slabé.** Nestabilní: pořadí nejbližších se mezi půlkami mění; sekce jsou na tuto míru moc malé.

**Soubory:** `docs/log.md`

### Chová se některý skutečný text jako Voynich? (síto na každém textu)
Celé [síto](#sito-faktu) na 503 textech z 84 skupin; 18 faktů, které jdou měřit na jakémkoli písmu.

**Výsledek:** **platí** (nechová). Nejlepší text projde 9 z 18 (bretonská kázání), medián 4; Voynich B 18 z 18. Žádný text nemá dvě z těžkých vlastností najednou.

**Soubory:** `scripts/sieve_scan.py`, `data/sieve_scan.tsv`, FAKTA M

### Exotické jazyky: jednoslabičné, se sandhi, s mutacemi
Nápad RemoteFox. Čínština v pinyinu, vietnamština, tibetština, sanskrt, keltské jazyky a další.

**Výsledek:** **platí.** Mozaika: čínština po slabikách má stavbu slova, ale žádný [šev](PROPERTIES.md#seam-between-words) a zisk slova 0,23–0,75; sanskrt má šev řízený hláskou a nízký zisk (0,020–0,19), ale běžné znaky; keltské mutace spouští konkrétní slovo.

**Soubory:** `data/period/MANIFEST_exotic.md`, `scripts/sieve_scan.py`, FAKTA M, G5

### Esperanto jako kontrola pravidelné stavby slova
Staženo jako kontrola, mezi jazyky se nepočítá.

**Výsledek:** **platí.** Voynichu se nepodobá: zisk slova 0,12–0,22, konců na 90 % slov 53–54.

**Soubory:** `data/controls/esperanto_fundamenta_krestomatio.txt`, `docs/log.md`

### Skutečná písma: hebrejské a arabské, i nad románským jazykem
Skutečná hebrejština a arabština a italština přepsaná oběma písmy.

**Výsledek:** **platí** zčásti. Arabský typ písma (tvary podle pozice u všech písmen) dá pevnost pozic 0,78–0,81; hebrejský s pěti koncovými tvary jen 0,64–0,71. Starší „dobrá shoda se zápisem bez samohlásek“ staženo: simulace dala koncový tvar každému písmenu.

**Soubory:** `scripts/real_scripts.py`, `docs/log.md`, FAKTA A3, N10

### Sanskrt jako kandidát, po slovech a po slabikách
Otázka RemoteFox: nemůže to být sanskrt zapsaný zvláštním písmem? Z měřených jazyků je sanskrt se sandhi rukopisu nejblíž ve švu a ve slabém pořadí slov. Vlastní písmo by změnilo všechno, co se počítá na znacích, takže se bralo jen to, co žádné písmo nezmění: velikost a růst slovníku, jednotky psané jednou, opakované dvojice sousedů a co jednotka říká o další. Tři sanskrtské texty (dva lékařské, Paňčatantra), dva pálijské a tibetský lékařský svazek, po slovech a po slabikách, proti jazyku B ve třech podobách. Prvních 20 000 jednotek.

**Výsledek:** **nesedí ani po slovech, ani po slabikách, a padá na tomtéž co ostatní jazyky: sousedé se opakují.**

| | různých v 10 000 | z nich jednou | růst na 20 000 | délka | opakované dvojice | co jednotka říká o další |
|---|---|---|---|---|---|---|
| rukopis B, jak je psán | 1 807 | 65 % | 1,82krát | 4,5 | 1,24krát | 0,142 |
| rukopis B, opatrně rozdělený | 995 | 62 % | 1,72krát | 3,7 | 1,13krát | 0,286 |
| sanskrt, slova (tři texty) | 5 301 až 6 667 | 81 až 85 % | 1,71 až 1,92krát | 8,1 až 11,1 | 2,76 až 4,37krát | 0,024 až 0,153 |
| sanskrt, slabiky | 1 308 až 1 820 | 42 až 46 % | 1,33 až 1,39krát | 2,8 až 3,0 | 2,46 až 3,13krát | 0,229 až 0,381 |
| páli, slova | 3 175 a 5 261 | 62 a 77 % | 1,76 a 1,80krát | 7,8 a 9,5 | 4,16 a 6,62krát | 0,549 a 0,065 |
| páli, slabiky | 718 a 650 | 31 % | 1,24 a 1,38krát | 2,6 | 2,17 a 2,11krát | 0,749 a 0,502 |
| tibetština, slabiky | 1 211 | 34 % | 1,35krát | 3,2 | 1,75krát | 0,567 |

- **Po slovech** je sanskrt úplně jinde: slova jsou dvakrát delší (sandhi a složeniny je slévají), slovník trojnásobný a čtyři slova z pěti stojí jen jednou.
- **Po slabikách** se velikostí slovníku blíží rukopisu, jak je psán (1 308 až 1 820 proti 1 807), ale slabiky psané jednou jsou vzácnější (42 až 46 % proti 62 až 65 %) a slovník roste pomaleji.
- **Sousedé se opakují dvakrát až čtyřikrát častěji než v zamíchaném textu,** po slovech i po slabikách. Rukopis má 1,13 až 1,24krát. To je stejná překážka jako u všech jazyků (C10) a žádné písmo ji neodstraní.
- **Tibetština** po slabikách je z těchhle textů nejblíž v opakovaných dvojicích (1,75krát), ale slabika tam o další říká čtyřikrát víc než slovo rukopisu.

Dělení na slabiky je hrubé (přepis píše dlouhé samohlásky a přídechové souhlásky dvěma písmeny). Řádek jako jednotku tohle neměří; texty nemají zachované řádky.

**Soubory:** `scripts/sanskrit_check.py`, `data/sanskrit_check_run.txt`, FAKTA C11; tvary písem očima: `docs/pozorovani/sanskrt_pismo.md`

## 11. Šifry a převody „z hlavy“

### Prostá záměna písmen (úvaha z první noci)
Záměna nemění informaci na znak ani pozice znaků ve slově.

**Výsledek:** **platí** pro přísnou záměnu. Voynich má 2,12 bitu proti 3,05–3,70 a pevná místa znaků. Písmo s [volnými tvary](#2-volne-varianty-dva-tvary-jedno-pismeno) a pozičními znaky tím vyloučené není ([viz oddíl 12](#12-lamace-a-prime-utoky)).

**Soubory:** `docs/log.md`, FAKTA A1, A2, N12

### Generativní test: 17 středověkých šifer a písem
Nápad RemoteFox. Šifry proveditelné z hlavy nasazené na italštinu, latinu a okcitánštinu; [otisk z 12 rysů](#otisk-z-12-rysu-pres-vsechny-jazyky).

**Výsledek:** **platí** (žádná nesedí). Nejblíž zápis bez samohlásek s koncovými tvary (0,21 proti prostému textu 0,30); rozdíl je směr, ne důkaz.

**Soubory:** `scripts/forward.py`, `docs/log.md`, `data/forward_results.txt`, FAKTA L

### Ruční přeházení písmen ve slově
Obrácení, rotace, prohození dvojic, prokládání.

**Výsledek:** **platí** (není). Zvednou informaci na znak (3,2 → 3,5–3,6) a rozbijí pevné pozice; Voynich má obojí opačně.

**Soubory:** `scripts/forward.py`, `docs/log.md`

### Slitý text rozdělený na nová slova
Text bez mezer rozsekaný na „slova“ náhodné délky.

**Výsledek:** **platí** (není). Typů na token 0,84 proti 0,19, vazba sousedů 17 proti 177 mbit.

**Soubory:** `scripts/forward.py`, `docs/log.md`

### Šifra RemoteFox z dětství: dva zápisy na písmeno
Každé písmeno má dva zápisy, volí se náhodně.

**Výsledek:** **platí.** Shoda dvou půlek textu spadne na úroveň Voynichu i pod ni (čeština 52 → 16 %, španělština 98 → 16 %). Samo to nestačí, viz další položka.

**Soubory:** `scripts/agglutinative.py`

### Šifry RemoteFox proti sítu: dvojznaky kostkou a výplň
Písmeno → jeden ze 2–3 dvojznaků; písmeno + náhodný znak.

**Výsledek:** **platí** (nesedí). 2–4 z 18. Zisk slova spadne na 0,000–0,012 a pevnost pozic vyjde 0,78–0,83, ale slovník se rozpadne: entropie slov 11,4–13,4 (Voynich 8,9), jednorázových slov 0,87–0,95.

**Soubory:** `scripts/j_cipher.py`, FAKTA L

### Šifry na dvou slotech slova (zkratka „začátek + třída konce“)
Jádro a koncovka z malých tabulek; pět druhů jednotek; nad souvislým textem a nad seznamem bez vět.

**Výsledek:** **otevřené.** Nad souvislým textem 8–13 z 21. Nejlepší: „první dvě písmena + poslední“ s volnou koncovkou nad italským seznamem 16 z 21. Tabulky jsou vzaté z Voynichu, takže tvar slov sedí zadarmo.

**Soubory:** `scripts/head_ciphers.py`, FAKTA L

### Hrubá síla přes 912 mechanismů
Jazyk × jednotka × počet zápisů × volba × výplň, hodnoceno [sítem](#sito-faktu).

**Výsledek:** **platí.** „Písmeno na slovo + 4 zápisy podle hranice + 50 % nul“ prošlo 18 z 19 na starém sítu; jazyk nerozhoduje. Na dvou novějších faktech (shluky, počasí koncovek) padá.

**Soubory:** `scripts/bruteforce.py`, `data/bruteforce.tsv`, `data/bruteforce2.tsv`, FAKTA L

### Text z čísel psaných římskými číslicemi
Čemu odpovídají vlastnosti textu: zápis čísel ze slotů.

**Výsledek:** **platí.** 5–7 z 18, ale trefí to, co žádný jazyk: 1,8–2,0 bitu na znak, 8–10 konců na 90 % slov, zisk slova 0,000. Netrefí pevnost pozic (0,52–0,61) ani [šev](PROPERTIES.md#seam-between-words) (0,00).

**Soubory:** `scripts/numerals.py`, FAKTA L

### Dobové texty z „neznámých slov“
Liber Iuratus, Trithemiova Steganographia, Deeův Loagaeth; prvních 2 000 slov.

**Výsledek:** **platí** (nepodobají se). 3,1–3,3 bitu na znak, slova se skoro neopakují (různých 80–96 %), šev 0,04–0,07.

**Soubory:** `scripts/small_texts.py`, `data/controls/magic/MANIFEST_magic.md`, FAKTA L

### Sousední slova jako počítaná řada čísel
Slova lišící se v jedné části: mění se jedním směrem? Kontrola: římské číslice počítající nahoru (0,97).

**Výsledek:** **platí** (nepočítají). Směr změny koncovky 0,64–0,67 proti náhodnému 0,58–0,61.

**Soubory:** `scripts/increments.py`, FAKTA F19

### Klíč, který se posouvá s každým slovem
Shoda jednotek vzdálených o násobek periody. Kontrola: texty pod tabulkou s klíčem délky 7 (medián 1,70).

**Výsledek:** **platí** (není) pro krátké periody 2–10 (1,00). Dlouhé periody mají málo dat.

**Soubory:** `scripts/period_key.py`, FAKTA F20

### Běžící klíč z textu známého zpaměti
Návrh [agenta-historika](docs/archiv/hypotezy_agenti/historik.md#4-a-running-key-from-a-prayer): klíč začíná znovu na odstavci nebo stránce. Kontrola: latina pod klíčem délky 60 (501,7 mbit).

**Výsledek:** **platí** (není). Místo od začátku odstavce říká o slově 0,01–0,06 bitu, což je sazba řádků.

**Soubory:** `scripts/running_key.py`

### Klíč po řádcích zapsaný prvním znakem řádku
Kotouč s nastavením po řádcích. Kontrola: latina se šesti klíči po řádcích (2 584 proti 1 330).

**Výsledek:** **platí** (není). První znak řádku o slovech uvnitř řádku neříká nic (A 1 102,8 proti 1 098,4 po zamíchání).

**Soubory:** `scripts/line_key.py`

### Písmeno jako délka běhu ve volném tvaru
Kolik slov s jedním tvarem stojí před slovem s druhým. Kontrola: latinská písmena jako délky běhů (0,434).

**Výsledek:** **platí** (není). Všech 18 kanálů −0,040 až 0,027.

**Soubory:** `scripts/agent_tests.py`

### Bit na slovo ve volných variantách
Zpráva kódovaná pevným počtem voleb na písmeno (`k/t`, `ch/sh`, `ain/aiin`…).

**Výsledek:** **slabé.** Nenalezena, ale test má sílu jen při bezchybném zápisu: s jedním vypadlým bitem na sto kontrola klesne do rozsahu Voynichu.

**Soubory:** `scripts/bit_channel.py`, FAKTA B8

### Je ve volných tvarech zpráva, když se čte bez zarovnání?
Volné tvary jsou jediné místo, kde volbu písaře nepředpoví nic (B2), a přesně tak vypadá i skrytý kanál. Starý test hledal kód pevné délky přes zarovnání skupin a jediný vypadlý bit na sto ho oslepil (B8). Kód písmen v bitech, ať má jakoukoli délku, ale dělá další bit předvídatelným z bitů před ním bez ohledu na zarovnání, a vypadlý nebo zdvojený bit pokazí jen několik dalších míst. Míra: proud jedné volby po slovech, která ji mají, v pořadí čtení uvnitř stránky; zisk(k) = H(bit | jeden před) − H(bit | k před) pro k do 9. Dvě nuly: řetězy prvního řádu s přechody stránky (setrvačnost ruky, B3) a bity každého řádku v náhodném pořadí (co dá to, že řádek má svůj podíl `t` nebo `aiin`, bez pořadí). Kontrola: latinský text v bitech zapsaný do týchž míst, pět bitů na písmeno a úsporný kód (častá písmena krátce), s 0, 2 a 5 % vypadlých nebo zdvojených bitů, měřený proti oběma nulám. Čtyři volby (`k`/`t`, `ch`/`sh`, `ain`/`aiin`, `e`/`ee`), ruce 1, 2 a 3, syrový přepis. Předpověď před měřením: kód dá při šesti až devíti předchozích bitech několik setin až desetinu bitu; text bez kódu jen tolik co řádky s přeházenými bity.

**Výsledek:** **padlo spolehlivě pro kód písmen v bitech v osmi dlouhých proudech, i se skluzy; ve čtyřech kratších jen slabě; nahrazuje slabý výsledek B8.** Rozhoduje srovnání s řádky, jejichž bity jsou v náhodném pořadí. Nad řetězy prvního řádu má totiž rukopis zisk místy sám (`k`/`t` při šesti předchozích bitech +0,029 / +0,012 / +0,008 u rukou 1 / 2 / 3, tedy 9,0 / 4,9 / 3,6 odchylky; `ain`/`aiin` u ruky 2 +0,059, 6,6 odchylky; `ch`/`sh` nejvýš +0,009; `e`/`ee` nejvýš +0,008), jenže tentýž zisk dají i řádky s přeházenými bity: ve 48 srovnáních se od nich rukopis liší o −2,4 až +1,8 odchylky. Zisk tedy dělá složení řádku (řádek a stránka mají svůj podíl `t` a `aiin`; známé z B3 a P29), ne pořadí bitů.

- **Osm dlouhých proudů** (`k`/`t` a `ch`/`sh` u všech tří rukou, `e`/`ee` u rukou 2 a 3; 3 896 až 5 633 bitů, 3,0 až 4,8 bitu na řádek): rukopis má proti řádkům s přeházenými bity −0,006 až +0,006 bitu (−2,4 až +1,4 odchylky). Zasazený kód po pěti bitech tam má při šesti předchozích bitech +0,073 až +0,085 (27 až 46 odchylek), s 5 % skluzů +0,037 až +0,046 (13 až 30); úsporný kód při devíti předchozích +0,103 až +0,122 (14 až 23), s 5 % skluzů +0,037 až +0,065 (6,9 až 10,6).
- **Čtyři kratší proudy** (`ain`/`aiin` u všech rukou, `e`/`ee` u ruky 1; 1 532 až 2 394 bitů, 1,6 až 2,5 bitu na řádek, takže přeházení uvnitř řádku mění málo): rukopis −1,5 až +1,8 odchylky. Kód po pěti bitech bez skluzů je vidět (5,1 až 19,8 odchylky), s 5 % skluzů jen ve dvou proudech ze čtyř (11,6 a 7,6; u `ain`/`aiin` rukou 1 a 2 jen 1,8 a 2,1), úsporný kód slabě (1,7 až 6,8, se skluzy 2,3 až 4,3). Tady je výsledek slabý, a patří sem i jediné místo, kde má rukopis nad řetězy výrazný zisk (`ain`/`aiin` u ruky 2).

Předpověď vyšla v podobě „bez kódu“. Meze: test nevidí kód, který by sám vypadal jako hod mincí (text předem zhuštěný nebo zašifrovaný), zprávu v malé části míst, ani kód čtený přes víc voleb téhož slova najednou. První běh neměřil zasazený kód proti nule řádků, na které závěr stojí; čísla jsou z druhého běhu, kde je to doplněné.

**Soubory:** `scripts/variant_code.py`, `data/variant_code_run.txt`, FAKTA B9

### Náhodné střídání dvou až čtyř zápisů každého písmene
Kontrola k testu opakovaných řad.

**Výsledek:** **otevřené.** Rovnoměrné střídání by smazalo opakování, která B má. Mírnější verze (dva zápisy jen u samohlásek 80:20) dává opakování jako Voynich, takže vyloučená není.

**Soubory:** `scripts/repeats.py`, FAKTA L

### Skutečné texty přepsané písmem s více tvary na písmeno
Otevřená větev po noci 2. 10. Text 68 jazykových skupin přepsán deseti písmy (volné tvary, koncové a poziční tvary, slévání).

**Výsledek:** **slabé.** Nejvýš 10 z 18 (Voynich 18) a nulová návaznost s Voynichovým slovníkem zároveň nevyšla v žádném z 18 písem. Recenze ukázala, že u volných tvarů návaznost nezmizí, jen ji míra při 23 000 slovech přestane vidět; a že z 18 faktů jich pro přepsaný text platí 17 a pevnost pozic vychází z konstrukce.

**Soubory:** `scripts/variant_script_sieve.py`, `data/variant_script_sieve.tsv`, FAKTA L

### Hesla bez pořadí řeči v písmu se švem
Spojení dvou otevřených možností: podklad jsou hesla bez pořadí (slova zamíchaná po 300) a písmo volí tvar prvního znaku slova podle konce slova před ním. 68 jazykových skupin přes síto faktů.

**Výsledek:** **otevřené.** S mými parametry nejvýš 11 z 18. Recenze ukázala, že strop dělaly parametry: se štíhlejším švem (dva tvary jen u nejčastějších začátků, bloky po 100) je medián 10–11 a nejvýš 14, slovník i šev vyjdou zároveň. Nevycházejí bity na znak, rozptyl délky slova, Zipfův poměr a ABA. Sedm splněných faktů je dáno konstrukcí.

**Soubory:** `scripts/seam_script_sieve.py`, `data/seam_script_sieve.tsv`, FAKTA L

### Zkratka nad hesly: jde opravit tam, kde padá?
Dosud nejlepší šifra (první dvě písmena → jádro, poslední písmeno → třída koncovky) padala na pěti faktech. Zkoušeny tři úpravy, které napovídá rukopis: koncovka nehledí přes konec řádku, dvě slova občas bez mezery, hesla bez funkčních slov. 13 textů z různých jazykových skupin.

**Výsledek:** **platí.** Pomůže jen konec řádku (medián 16, nejvýš 17 z 21). Slepence rozbijí úzký rozptyl délky slov, hesla bez funkčních slov shluky častých slov nevyrobí. Strop zkratky nad hesly je 16–17 z 21.

**Soubory:** `scripts/keyword_cipher.py`, `scripts/head_ciphers.py`, FAKTA L

### Zkratka nad podkladem, který má oblibu po arších sám
[Zkratce nad hesly](#zkratka-nad-hesly-shluky-a-pokryti-castymi-slovy) chyběly shluky častých slov. Vzato 16 textů, kde se častá slova shlukují už v originále (rejstříky, encyklopedie, astrologické a lékařské spisy), a puštěna přes ně táž zkratka nad seznamem. Zkoušena i „smíšená“ zkratka: vzácná slova podkladu (jména) psaná úplněji.

**Výsledek:** **otevřené.** Nejvýš 19 z 21 (německá pozemková kniha, kastilská encyklopedie, kastilský astrologický spis), medián 14,5–16. Shluky zkratku přežijí jen u čtvrtiny až poloviny textů. Je to stejně vysoko jako generátor bez obsahu, ale tři nejlepší texty jsou vybrané z dvaceti, tabulky jsou z Voynichu a nulovou návaznost dělá umělé zamíchání slov; skutečné rejstříky pořadí mají. Neprošlo recenzí.

**Soubory:** `scripts/keyword_cipher.py`, `data/burst_scan.tsv`, FAKTA L

### Hesla ve zkratce bez míchání: stačí vynechávat běžná slova?
Slabina hypotézy hesel byla, že nulovou návaznost slov vyrábělo umělé zamíchání. Tady se nemíchá nic: z podkladu vypadne 200 nebo 500 nejčastějších slov a zbytek se v původním pořadí zapíše zkratkou. První text každé jazykové skupiny.

**Výsledek:** **otevřené**, pro hesla příznivé. Návaznost slov spadne do Voynichova rozsahu u 44 ze 62 textů (bez 200 slov) a u 42 ze 47 (bez 500); se všemi slovy jen u 5 ze 63. Faktů splní medián 15, nejvýš 19. Pořadí ale prosakuje do opakovaných dvojic slov, kterých Voynich má málo.

**Soubory:** `scripts/keyword_cipher.py`, FAKTA L

### Zachová zkratka nad hesly opakované řady slov?
Pevný zápis v pořadí řeči opakované řady slov zachová a Voynich je skoro nemá. Počítáno, kolik pozic leží v řadě dvou až pěti slov, která se v prvních 10 000 slovech vrátí.

**Výsledek:** **platí** (nezachová). Čtveřice: prosté texty 106 pozic z tisíce, zkratka nad hesly 0,8, Voynich 0,5–4,8. Volná koncovka opakované řady maže, takže hesla na tomhle nepadají. Zkratka má naopak míň opakovaných dvojic než Voynich (102 proti 357–493): její slovník je plošší.

**Soubory:** `scripts/keyword_cipher.py`, FAKTA L, F18

### Slova jako indexy do stromového slovníku
Hypotéza od kralyka: slovo je cesta předpona → jádro → koncovka do slovníku, strom je redundantní a na řádku se už použitá cesta nesmí opakovat. Čtyři předpovědi změřené u [tří písařů](SCRIBES.md), s kontrolou, kde jsou cesty v textu rukopisu rozdané podle toho pravidla.

**Výsledek:** **platí** (pravidlo neplatí). Stejné tvary se na řádku opakují víc než náhodou, ne míň; totéž heslo dvakrát na řádku má stejnou předponu stejně často jako jinde; předponu řídí poslední znak předchozího slova, ne historie řádku; hesla na sebe nenavazují. Stavba slova jako cesty přes přihrádky sedí, jen předpona není patro slovníku.

**Soubory:** `scripts/tree_index.py`, `docs/pozorovani/strom_slovnik.md`, FAKTA L

### Hesla ve zkratce, běžná slova psaná značkami
Vynechání běžných slov usekávalo ta velmi častá slova, která Voynich má. Tady se nevynechává nic: 200 nejčastějších slov podkladu se píše jednou ze čtyř až šestnácti krátkých značek, ostatní slova zkratkou, v původním pořadí. První text každé jazykové skupiny (63 textů).

**Výsledek:** **otevřené**, dosud nejlepší zápis obsahu. S osmi značkami medián 17 z 21 faktů přes všechny jazyky (bez vybírání textů), nejvýš 20; návaznost slov zůstává u nuly u 46–52 textů z 63. Pokrytí deseti nejčastějšími slovy se spraví. Dál padá podíl jednorázových slov a shluky častých slov. Tabulky jsou z Voynichu a pokus neprošel recenzí.

**Soubory:** `scripts/keyword_cipher.py`, FAKTA L

### Návrhy tří nezávislých agentů: historik, typolog, kodér
Zadání: mechanismy „normální jazyk → tento text“ proveditelné z hlavy, s rozhodujícím testem.

**Výsledek:** **platí** jako rozbor. Všichni tři: pevný zápis držící pořadí řeči návaznost zachová. Zbývají čtyři cesty (zdroj bez pořadí, řídká zpráva, pořadí rozbité na dálku, mezera neodděluje jednotky); většina byla pak otestována.

**Soubory:** `docs/archiv/hypotezy_agenti/historik.md`, `docs/archiv/hypotezy_agenti/typolog.md`, `docs/archiv/hypotezy_agenti/koder.md`

### Síť nebo čtverec, který se otáčí podle koncovek
Nápad RemoteFox: písmeno je místo v síti (kruh dá jádro, směr dá koncovku z věnce) a věnec se po každém slově pootočí podle koncovky. Sítí zapsáno 635 srovnávacích textů; měřeno, kolik koncovka říká o koncovce a jádru dalšího slova.

**Výsledek:** **nerozhodnuto touhle mírou, padá jinde.** Rukopis má 0,03–0,05 bitu, síť s rovnoměrně rozdanými písmeny stejně. Síť ale umí jen pár desítek různých slov a rukopis jich má tisíce; na sousední slovo navíc reaguje začátek slova, ne koncovka.

**Soubory:** `scripts/rotating_web.py`, `scripts/mechanism_figures.py`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M5)

### Může rukopis vyrobit úsporná šifra na třech částech slova?
Otázka RemoteFox. Devět šifer, které ze vstupu píšou slova ze začátku, jádra a koncovky a nejsou delší než asi dvojnásobek vstupu: dvojice písmen (kotouč M1), slabiky, trojice písmen, souhlásky po dvojicích; a pět se stavem, který se mění po každém slově (oba kruhy otáčené napsaným slovem nad dvojicemi i nad slabikami, krok po řádku, běžící klíč z jiného textu, klíč z předchozí slabiky vstupu). K tomu kontrola: tatáž písmena zamíchaná. Každou šifrou zapsán jeden text z každé jazykové skupiny (50 až 63 textů, 20 000 slov). Měřeno: fakta ze síta, návaznost slov a jader, kolik koncovka říká o jádru dalšího slova, podíl čtyř nejčastějších jader, délka zápisu.

**Výsledek:** **padá, v rozsahu vyzkoušených devíti šifer.** Šifry v pořadí řeči nechají návaznost slov 0,07 až 0,64 bitu (rukopis 0,005). Šifry se stavem po slově pořadí schovají ve třech případech z pěti, ale buď je stav vidět (předchozí koncovka prozradí další jádro: 0,2 bitu proti 0,03 až 0,08 v rukopisu), nebo se četnosti jader srovnají naplocho (čtyři nejčastější jádra 9 až 34 % slov proti 45 až 53 %). Nerovné četnosti a nulové pořadí zároveň nedala žádná. Kontrola se zamíchanými písmeny splní 14 faktů z 21, víc než kterákoli šifra nad skutečným textem (7 až 13). Druhá a třetí dávka jsou v dalších záznamech.

**Soubory:** `scripts/cipher_family.py`, `data/cipher_family_run1.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (g), „Rodina úsporných šifer“, M6), FAKTA oddíl L

### Nechá kotouč po dvojicích písmen stopu v jádrech?
Kotouč M1: slovo jsou dvě písmena, první dá jádro z pevného kruhu, druhé koncovku z kotouče pootočeného po 300 slovech. Zapsáno jím všech 574 dost dlouhých textů z `data/period` (18 nejčastějších písmen každého textu) a změřeno, kolik jádro slova říká o jádru dalšího slova. Totéž pro písmena zamíchaná před zápisem a pro rukopis.

**Výsledek:** **padá.** Medián 0,088 bitu, nejméně 0,008, u 5 % textů do 0,027, nejvýš 0,574; do 0,005 se nedostal žádný text. Rukopis má 0,000 (A) a 0,003 (B). Zamíchaná písmena dají medián 0,000. Pořadí písmen řeči tedy v jádrech zůstává.

**Soubory:** `scripts/disc_cipher.py`, `data/disc_cipher_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M1), FAKTA oddíl L

### Jde zachovat nerovné četnosti jader a přitom schovat pořadí řeči? (druhá dávka úsporných šifer)
Sedm šifer postavených přímo na rozporu z první dávky: indikátor (slovo je jedno písmeno, jádro si písař volí sám z pár oblíbených a říká jím, ve které abecedě je koncovka), slabiky s běžícím klíčem u čtvrtiny, poloviny a tří čtvrtin slov, slabiky s výplní po každé druhé slabice, řádek na přeskáčku, jen první slabika každého slova. 50 až 63 textů, stejné míry jako v první dávce.

**Výsledek:** **padá.** Čím větší díl slov klíč zakryje, tím míň je vidět pořadí a tím plošší jsou jádra: čtvrtina 0,198 bitu a 21 %, polovina 0,032 a 17 %, tři čtvrtiny 0,000 a 9 %; rukopis má 0,005 a 45 až 53 %. Výplň četnosti spraví (45 %), pořadí neschová (0,082). Nejblíž je indikátor (14 faktů z 21, návaznost 0,042, nejníž 0,028, čtyři jádra 76 %), ale zápis je 3,3krát delší než vstup. Přeházení řádku a první slabiky pořadí neschovají (0,164 a 0,279).

**Soubory:** `scripts/cipher_family.py`, `data/cipher_family_run2.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (g), „Rodina úsporných šifer“), FAKTA oddíl L

### Vyrobí rukopis dva kotouče po sedmnácti a počítadlo e? (M7, třetí dávka)
Šifra postavená na změřeném tvaru slova: slabika na slovo, začátek slabiky volí jeden ze 17 předních kusů, zbytek slabiky počet `e` a jeden ze 17 zadních kusů. Dvě podoby: zadní kotouč otočený [jednou za arch](#je-jednotkou-arch-pergamenu) (A), nebo oba kotouče pootočené po každém slově podle právě napsaného slova (B). 50 textů v latince po 20 000 slovech.

**Výsledek:** **sedí ve čtyřech mírách, padá na slovníku.** Podoba B: návaznost slov 0,003 (rukopis 0,005), návaznost jader 0,002 (0,000 až 0,003), koncovka → další jádro 0,072 (0,030 až 0,082), čtyři nejčastější jádra 51 % slov (45 až 53 %), 1,39 znaku na písmeno vstupu. Je to první zkoušená šifra s nerovnými jádry a bez pořadí zároveň; nerovnost je ale v seznamu kusů, ne v textu. Umí nejvýš 867 různých slov: na 20 000 slovech jich napíše 855 a jen 2 % z nich stojí jednou; [rukopis B](MANUSCRIPT.md#two-forms-of-the-text-a-and-b) má 3 290 a 65 %. Podoba A navíc píše v pořadí řeči (návaznost 0,277). Splní 10 a 9 faktů z 21.

**Soubory:** `scripts/cipher_family.py`, `data/cipher_family_run3.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M7), `docs/pozorovani/krouzky.md`, `images/mechanismus/m7_dva_kotouce.svg`, FAKTA oddíl L

### Jak by dva malé kotouče daly slovník rukopisu?
Otázka RemoteFox. Dva kotouče po 17 a počítadlo se třemi polohami píšou nejvýš 867 slov. Na slabikách 50 textů v latince spočítáno, kolik různých psaných slov vyjde na prvních 20 000 slovech a kolik z nich stojí jednou, čtyřmi způsoby: jedno nastavení na slabiku; vzácné slabiky hláskované dvěma nastaveními v jednom slově; totéž s volnými tvary písaře; jedno psané slovo za každé slovo textu (nastavení jeho slabik psaná dohromady), bez volných tvarů a s nimi.

**Výsledek:** **slovník rukopisu odpovídá slovu za slovo textu, ne slabice.** Rukopis B: 3 290 různých slov, 65 % jednou. Jedno nastavení na slabiku 794 a 13 %; vzácné slabiky dvěma nastaveními 1 114 a 32 %; s volnými tvary 2 392 a 41 %; psané slovo za slovo textu 3 425 a 57 %, s volnými tvary 5 396 a 65 %. Slova srovnávacích textů sama mají 3 442 a 57 %. Počítá se jen velikost a tvar slovníku, slova sama se nestaví.

**Soubory:** `scripts/vocabulary_of_discs.py`, `data/vocabulary_of_discs_run.txt`, FAKTA oddíl L

### Vyřeší malý slovník kotoučů delší kotouče nebo víc nastavení v jednom slově?
Otázka RemoteFox. Dva kotouče po sedmnácti a počítadlo `e` (M7) umí nejvýš 867 slov; sedmnáctka je ale počet kusů nad 1 % slov, ne počet kusů, které jsou. Na prvních 20 000 slovech podoby B, jak jsou v přepisu (bez slučování volných tvarů, proto 4 261 různých slov a ne 3 290): (1) přední a zadní kusy slov, která padnou do vzorce přední kus + počet `e` + zadní kus, s jejich četnostmi jako dva nezávisle točené kotouče o 17, 30, 60 a všech kusech; (2) slova mimo vzorec; (3) jedno nastavení na slovo losované ze slov rukopisu ve vzorci, a u podílu slov, který rukopis má mimo vzorec, druhé nastavení v témž slově, libovolné nebo krátké (do dvou znaků).

**Výsledek:** **platí jako počet, ne jako stroj.** Do vzorce padne 72 % slov a je to jen třetina slovníku: 1 397 různých slov, 47 % jednou. Zbylých 28 % slov nese dvě třetiny slovníku (2 864 různých, 78 % jednou), jsou o znak a půl delší (5,48 proti 4,09) a 81 % z nich jde rozříznout na dvě slova ve vzorci; nejčastější jsou `l` nebo `ol` před běžným slovem (`lchedy`, `olkeedy`, `lkaiin`). Delší kotouče počet spraví: kusů je 124 předních a 81 zadních a nezávislé kotouče ze všech dají 2 307 různých slov a 49 % jednou (po sedmnácti 859 a 16 %). Píšou ale slova, která rukopis nemá: z různých napsaných slov jich rukopis má 35 %, protože kotouče točené zvlášť neznají zavřené kombinace. Jedno nastavení a u 28 % slov krátké druhé dá 3 905 různých slov, 58 % jednou a délku 4,58 ± 1,65; rukopis má 4 261, 68 % a 4,48 ± 1,56. Libovolné druhé nastavení přestřelí (5 883, 78 %, rozptyl 2,45). Slovník rukopisu tedy vyjde ze slov o jednom nastavení a krátkého přívěsku u čtvrtiny slov; první nastavení je tu losované z rukopisu samého, takže o pořadí ani o obsahu to neříká nic. Pro stroj S1 z toho plyne, co zkusit: list s tolika políčky, kolik je slov ve vzorci (kolem 1 400 místo 514), a předpona u čtvrtiny slov.

**Soubory:** `scripts/long_discs.py`, `data/long_discs_run.txt`, FAKTA A16

### Je šev klíč? (T3)
Mechanismus M4: poslední znak předchozího slova je klíč a druh začátku slova nese číslici. Pro každý klíč hledáno na lichých stránkách přeznačení začátků na číslice s největší návazností číslic, měřeno na sudých. Proti řetězu švu, slovům zamíchaným v řádku, `gen_e` a zasazenému klíči (latina a italština přes čtverec 5 × 5, čistě a s pětinou slov špatně).

**Výsledek:** **neplatí.** Seřazené podíly začátků se po různých koncích liší desetkrát víc, než dá výběr (531 až 821 proti nejvýš 66). Zasazený klíč má uvnitř dvojice 0,18 až 0,50 bitu a přes dvojice 0,01 až 0,03; rukopis 0,037 proti 0,054 (ruka 2) a 0,032 proti 0,024 (ruka 3). Přeznačení zisk u zasazeného klíče zvedá třikrát až šestkrát, v rukopisu ho snižuje. Ruka 1 nemá nic (+0,002). Test klíč najde a přečte z 81 až 94 % i s pětinou špatných slov. Vedlejší nález: u rukou 2 a 3 říká druh začátku o druhu začátku dalšího slova o 0,03 až 0,04 bitu víc, než vysvětlí šev.

**Soubory:** `scripts/todo_mechanism.py t3`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T3), FAKTA oddíl L

### Společné kreslicí díly pro obrázky strojů
Aby obrázky navržených strojů vypadaly jako věc do ruky a všechny stejně, jsou kreslicí díly na jednom místě: kolo ze soustředných prstenců s pevným ukazatelem, tyčka s navlečenými hranatými kroužky, pevný pásek s posuvným páskem a tabulka s vyznačeným řádkem, sloupcem a políčkem. Každý díl vrací dolní okraj toho, co nakreslil, takže se dají skládat pod sebe.

**Výsledek:** hotovo, ukázka všech dílů na jednom obrázku. Díly používá i nákres f57v s přepisem.

**Soubory:** `scripts/figure_parts.py`, `images/stroje/dily_ukazka.svg`, `scripts/f57v_drawing.py`

### Dlužné testy z textu
Sedm testů, které v projektu zůstaly jen jako návrh: chová se okraj f49v a písmeno navíc na začátku řádku jako konec předchozího slova; je šev přes konec řádku přerušený; má střídání prvního znaku řádku směr a cyklus; jsou samotné znaky mezi slovy šev napsaný zvlášť; a kontroly u T2 a T4. Každý se zasazeným signálem.

![f49v: sloupec značek na okraji stránky](images/znacky/f49v_okraj_kontrast_0.jpg)

**Výsledek:** **platí** jako soubor záporných odpovědí. Okraj f49v se jako „předchozí slovo“ nechová (p 0,80 až 0,91; zasazený signál test pozná v 59 až 93 % běhů). Písmeno navíc se tak chová jen u `s` a `o`, ne u `y` a `d`. Šev přes konec řádku je přerušený úplně (0 ± 0,01 bitu proti 0,09 až 0,26 uvnitř řádku). Směr střídání prvního znaku je skutečný (131 proti 74 ± 10), cyklus to není. Samotné znaky mezi slovy jsou většinou odtržený první znak dalšího slova. Kontroly u T2 a T4 neprošly kvůli šifře, ne kvůli testu; T4 vylučuje jen podobu M2, kde jádro je celé heslo.

**Soubory:** `scripts/owed_tests.py`, `data/owed_tests_run.txt`, `docs/pozorovani/dluzne_testy.md`

### Hranol s navlečenými kroužky (M7b)
Deset kroužků o 2 až 6 stranách podle deseti míst slova, ve dvou podobách: slabika jako číslo na kroužcích, nebo každý kroužek nese svůj kus slabiky. 50 textů.

**Výsledek:** **padá.** Pořadí řeči je vidět (návaznost slov 0,86 až 0,94 bitu), místa slova vycházejí skoro nezávislá (nejsilnější vazba 0,04 až 0,14 bitu, rukopis 0,59 až 0,66) a točí se jiné kroužky než v rukopisu. Zadní místa slova se v rukopisu chovají jako jeden kus.

**Soubory:** `scripts/machine_prism.py`, `data/machine_prism_run.txt`, `data/machine_prism/`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M7b)

### Stroje z okrajů řádku a řetězu slov (O1 až O10)
Nejdřív změřeno, co se v rukopisu jak často mění (arch, odstavec, řádek, slovo), pak deset strojů, které berou stav ze značky řádku, z prvního slova odstavce, z počítadla řádků nebo z právě napsaného slova. 9 textů, O10 později na 17.

**Výsledek:** **padá na slovníku; kostra řetězu sedí.** Nastavuje se jednou za arch, přední i zadní kus; řádek ani odstavec nic nenastavují; mezi slovy vede řetěz o jednom článku, který se na konci řádku přetrhne. Okraje řádku vycházejí jako zvyk písaře, ne klíč. Řetěz s dorazem (O2, O10) dá návaznost slov 0,007 a 0,010 a čtyři jádra 45 a 46 %, ale jen 987 a 1 359 různých slov (rukopis 3 290).

**Soubory:** `scripts/machines_edges.py`, `data/machines_edges_run.txt`, `data/machines_edges/`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (c))

### Nesou řádky se stejným prvním písmenem jiná slova?
Slova řádku podle jeho prvního znaku, proti přerozdělení řádků a proti kontrole s klíčem řádku.

**Výsledek:** **platí** (nenesou). Liší se jen řádky začínající vysokým znakem (první řádky odstavců). Řádky na `y`, `d`, `s`, `o` se mezi sebou neliší (stejně velký rozdíl dá náhoda v 25 až 70 % přerozdělení), kontrola s klíčem rozdíl ukáže pokaždé.

**Soubory:** `scripts/line_groups.py`, `data/line_groups_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (c), „Řádky podle prvního písmene“)

### Nastavuje písmeno na začátku řádku první slovo?
Slovo pod písmenem navíc proti slovům uvnitř řádku, při stejném písmenu a stejném začátku: koncovka, počet `e`, délka; a čím se písmeno řídí.

**Výsledek:** **platí** (nenastavuje). Slovo pod písmenem je obyčejné slovo z vnitřku řádku; jen ruka 3 má malý posun koncovek. Písmeno se volí podle prvních jednoho dvou znaků slova a týž základ dostane jiné písmeno ve 40 až 60 % řádků; řádek nad, konec řádku nad ani stránka to neřídí. Rozdíly z prostého srovnání vyrobí kritérium „písmeno + základ“ samo.

**Soubory:** `scripts/line_letter.py`, `data/line_letter_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (c), „Nastavuje písmeno první slovo?“)

### Stroje z popisků, archu a gramatiky slova (P1 až P10)
Změřeno: nastavuje první písmeno popisku něco, kterému místu textu se popisek podobá, co se mění po arších, co smí ve slově stát vedle čeho. Z toho deset strojů (popisek nastavuje kotouč, klidová poloha, vyměněný a pootočený kotouč, zarážky, seznam archu, dvě sady kotoučů).

**Výsledek:** **padá jako šifra; dva obstojí jako popis.** První písmeno popisku o druhu věci neříká nic (+0,005 bitu); popisek je slovo bez sousedů. Arch nic neotáčí ani nevyměňuje: pořadí oblíbenosti koncovek mezi archy drží (pořadová korelace 0,68 až 0,75; pootočený kotouč dá 0,07). Polovina očekávaných kombinací částí slova chybí a tři zarážky jich vysvětlí 78 %. Žádný z deseti strojů nedá nulovou návaznost slov (0,113 až 0,820). Jako popis sedí klidová poloha pro popisek (P2) a zarážky (P6).

**Soubory:** `scripts/machines_labels.py`, `data/machines_labels_run.txt`, `data/machines_labels_rows.jsonl`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (d))

### Stroje, kde psané slovo je celé slovo textu (W1 až W8)
Slovník rukopisu odpovídá slovům, ne slabikám. Osm strojů, které píšou slovo textu jedním psaným slovem (slabiky za sebou, zkratka, seznam s hláskováním, nomenklátor, mřížka slov, šev při opisu); k tomu délka slova, slepence a křivka četností. 4 texty, W8 později na 17.

**Výsledek:** **padá na délce slova.** Slovník je blíž slovům jazyka než slabikám ve 49 textech z 50, ale slovo složené z nastavení slabik má rozptyl délky 3,7 a rukopis 1,6; slovo rukopisu má 57 % jeden kus, 27 % dva a druhý kus je přívěsek o jednom znaku. Žádný stroj nesplní délku, slovník a nulovou návaznost zároveň. Nejblíž W8 (návaznost 0,001, čtyři jádra 42 %, 4 705 různých slov, rozptyl délky 2,68). Přeházení celých slov mřížkou je jediné, co srazí návaznost bez stopy stavu.

**Soubory:** `scripts/machines_words.py`, `data/machines_words_run.txt`, `data/machines_words/`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (e))

### Otočná mřížka a test periody (G1 až G4)
Mřížka nad celými slovy přehází pořadí a četnosti nechá. Test periody: co padne na stejné místo čtverce, se sčítá; při správné velikosti čtverce některá místa svítí. Síla testu na textech velikosti jedné ruky, pak rukopis se čtverci od stránky, odstavce a řádku.

**Výsledek:** **mřížka pevné velikosti v rukopisu není.** Mřížka srazí návaznost slov z 0,60 na 0,016. Test najde mřížku 3 × 3 až 6 × 6 v 95 až 100 % případů a v zamíchaném textu nikdy; v rukopisu nic, u žádné ruky. Oslepne, když se velikost mění po arších nebo se při opisu ztrácejí slova. Šev ani značky na krajích řádku mřížka nevyrobí.

**Soubory:** `scripts/machines_grille.py`, `scripts/grille_test.py`, `scripts/grille_figures.py`, `data/machines_grille_run.txt`, `data/grille_test_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (f))

### Je v textu vidět kolo s periodou?
Otázka RemoteFox. Kolo krokované po slově, po řádku nebo po archu nechá periodu. Skládání přes periodu, spektrum a kruh, pro přední kus, počet `e` a zadní kus; slova, první slova řádků, řádky se stejným písmenem, archy; ruce 1 až 3. Zasazené kolo o 4, 6, 12 a 17 polohách na všech, polovině, čtvrtině a desetině slov, i dvě kola naráz.

**Výsledek:** **platí** (není) pro kolo po slově a po řádku, **slabé** pro arch. Žádná perioda 2 až 40 nepřešla práh (nejvýš 4,1 při prahu 5; kontroly bez kola až 4,5). Kolo po slově, které řídí aspoň polovinu slov, test najde vždy, dvě kola naráz taky; u čtvrtiny slov napůl nebo vůbec. Kolo po řádku, které řídí první slovo každého řádku, by test v rukách našel. Kolo po archu (28, 11 a 8 archů) a kolo jen na řádcích s jedním písmenem test nevidí. Kruh posouvaný podle obsahu se nepotvrdil: stejný krok dají obliby dvojic bez kruhu.

**Soubory:** `scripts/wheel_periods.py`, `data/wheel_periods_run.txt`, `docs/pozorovani/periody_kol.md`

### Je v rukopisu mřížka, jejíž velikost se mění po arších? (test periody skládaný od začátku archu)
Jediná vlastnost rukopisu, kterou nemá žádný jazyk, je chybějící návaznost slov, a jediný známý způsob, jak ji ve skutečném textu schovat, je přeskládání slov mřížkou měněnou po arších (stroj S1). Třetí recenze ukázala, že starý test periody ji vidět nemohl, protože skládal přes celý text jednou velikostí. Tady se skládá od začátku každého archu (a taky stránky, strany archu, odstavce, bloku od začátku a od konce řádku), všechny velikosti 4 až 40, v pěti podobách textu a jedné nové („jen jisté mezery“). Nula drží každé slovo na jeho místě v řádku. Nejdřív síla: mřížka 9 / 16 / 25 / 36 měněná po arších zasazená do textu rozloženého přesně jako rukopis každé ruky.

**Výsledek:** **nerozhodnuto, a tímhle testem rozhodnout nejde. Na rukopisu nic není, ale test v podmínkách rukopisu nevidí ani mřížku, kterou tam sama zasadím.**

| zasazená mřížka po arších, nalezena v kolika textech ze 6 | ruka 1 (27 archů) | ruka 2 (11) | ruka 3 (8) |
|---|---|---|---|
| nad textem slovo za slovo, počet slov přesný | 1 | 4 | 6 |
| totéž, jedno až tři slova na arch ztracená nebo přidaná | 1 až 2 | 2 až 3 | 3 až 6 |
| tentýž text bez mřížky | 1 | 2 | 3 |
| nad listem se seznamem slov (S1), přesně | 2 | 2 | 3 |
| S1 bez mřížky | 2 | 4 | 3 |
| zamíchaná slova (nesmí nic) | 0 ze 4 | 0 ze 4 | 0 ze 4 |

- **Test po arších reaguje na jakékoli pořadí slov, ne na mřížku.** U listu se seznamem vyjde text s mřížkou kladně stejně často jako tentýž text bez ní. Mřížku od pořadí odliší až to, že arch ukáže svou velikost, a to se u S1 stane ve 4 až 8 % (náhoda 2,7 %).
- **Rukopis:** 36 hlavních testů (tři ruce, šest podob, dva pohledy), mediány +0,1 / +0,5 / 0,0 odchylky; pod pěti procenty 2, 3 a 1 (náhoda 1,2). Žádná velikost nevyniká. Nejvyšší hodnoty po přísnější nule nedrží nad 4.
- **Úzká výjimka, slabá:** u ruky 3 je mřížka po arších nad textem slovo za slovo s přesným počtem slov slabě vyloučena: zasazená dá 4,4 až 21,0 odchylky u všech šesti textů, rukopis nejvýš 2,0. Jedno ztracené slovo na arch už dá překryv.
- **Slitá slova test zabíjejí:** při slévání jako v rukopisu je počítání slov mimo na 41 místech z 300, po opatrném řezu na 9,5.
- **Co vypadalo jako signál:** od začátku odstavce 9,0 odchylky u ruky 3. Byl to první řádek odstavce (`p`/`f`); po opravě nuly 2,3 a 0,7. Bloky od konce řádku vycházejí proti volnější nule často (17 z 36); je to místo v řádku.
- **Zbytek, který vysvětlený není:** testy po arších jsou proti nule držící místo kladné asi dvakrát častěji než náhoda (34 ze 432), bez oblíbené velikosti.

Meze: šest textů a 20 zamíchání u síly, 30 u rukopisu; řez na zasazeném textu je napodobený změřenou chybovostí; číslo třetí recenze se nepodařilo přesně zopakovat (2,1 až 17,0 místo 10,5 až 33, příčina nedohledána); mřížku položenou přes několik řádků ve dvou rozměrech test nehledá. Co by rozhodlo: vědět odjinud, které archy mají stejnou velikost; několik tisíc slov na velikost; počet slov s chybou nejvýš jedno na tři sta.

**Soubory:** `scripts/sheet_period.py`, `data/sheet_period_power_run.txt`, `data/sheet_period_run.txt`, `data/sheet_period_look_run.txt`, [dokument](docs/pozorovani/perioda_po_arsich.md), FAKTA E24, E25


### Syntéza strojů (S1 až S3)
Z toho, co v jednotlivých strojích fungovalo: list s tabulkou přední kus × (počet `e`, zadní kus) s proškrtnutými políčky, častá slova na políčkách, ostatní zkratkou jedním políčkem, a pravidla opisu (šev, předpona řádku, `p`/`t` odstavce, zlom za slovem bez `e`, `-m`). Tři způsoby, jak schovat pořadí: mřížka měněná po arších (S1), dvojníky častých slov (S2), řetěz s dorazem (S3). 50 textů; předpovědi zapsané před měřením. K tomu devět dotestovaných dluhů a nová míra vazby předního a zadního kusu.

**Výsledek:** **S1 nejbližší celek, nerozhodnuto; S2 a S3 padají.** S1: návaznost slov 0,000, čtyři jádra 41 %, 2 108 různých slov, 0,89 znaku na písmeno, rozptyl délky 1,43, šev 0,105, test periody nic nenajde. Padá na slovech stojících jednou (34 % proti 65 %) a na oblibě archu (0,042 proti 0,11 až 0,15). S2 pořadí neschová (0,177), S3 nechá stopu (koncovka → jádro 0,366) a srovná jádra (18 %). M7 B ničí vazbu kusů (0,026 proti 0,32 až 0,35). Výhrady: tabulka, lísteček švu a pravidla zlomu jsou odečtené z rukopisu, takže délka slova, šev, okraje a popisky jsou do stroje vložené, ne vysvětlené; nulová návaznost S1 plyne z přeházení slov samého; dávka neprošla nezávislou recenzí.

**Soubory:** `scripts/machines_synthesis.py`, `scripts/synthesis_figures.py`, `data/machines_synthesis/`, `docs/archiv/hypotezy_agenti/mechanismus.md` (skupina (h), souhrnná tabulka)

### Schová stroj, který přehází slova, i to, o čem text je? (lokalita slov)
Návaznost slov je u přeházeného textu nulová z konstrukce, takže S1 od textu bez obsahu neodliší. Dvě míry, které se na pořadí slov uvnitř dokumentu nedívají: vlastní slova (tvar jen v jednom dokumentu a aspoň dvakrát; jako P39) a vázaná slova (slovo na dvou a více řádcích odstavce a v žádném sousedním; jako P14), obojí proti slovům rozdaným znovu uvnitř bloků deseti dokumentů. Holý text, týž text zapsaný S1, a rukopis stejnou trubkou (dokumenty po 90 slovech, slova bez začátku). Dva herbáře po heslech a jeden text z každé jazykové skupiny (50 textů). K tomu text bez obsahu: [návod pro písaře](#navod-pro-pisare-z-vyslovnych-pravidel) (`gen_e`, tři semínka) vedle podoby B ze stejné šablony. Předpověď před měřením: S1 nad herbářem si vlastní slova hesel nechá.

**Výsledek:** **slabé; předpověď u vlastních slov nevyšla.** Vlastní slova S1 smaže: Egerton 0,60 na heslo → 0,00, protože zkratka slévá vzácná slova na společná políčka; odchylka od rozdání u S1 medián 3,6, rukopis +3,0 / +2,3 / −1,8 (ruce 1 / 2 / 3), tedy nerozliší. Vázaná slova přežijí zhruba z poloviny: poměr k rozdání u holého textu medián 1,5 (nejméně 1,11), po S1 medián 1,3 (nejméně 1,05, 5 % 1,1), rukopis 1,13 / 1,15 / 1,08 při chybě asi 0,05. Rukopis leží pod 43 z 50 textů zapsaných S1, ale ne mimo ně. **Návod pro písaře na téhle míře padá:** má 0,31 až 0,37 vlastního slova na dokument a poměr vázaných slov 1,49 až 1,54, podoba B ze stejné šablony 0,02 a 1,11. Návod nově vyrobená slova v okolí znovu používá, rukopis ne: vzácné slovo se v rukopisu napíše a nevrátí. Podle téhle míry se návod neladil. Jako kontrola „kolik lokality dá móda archu bez obsahu“ proto návod neposloužil a ta otázka zůstává.

**Soubory:** `scripts/topic_locality.py`, `data/topic_locality_run.txt`, FAKTA P43

### Je za slovy skrytý proud symbolů, když se odečte šev?
Hledání tříd z 30. 9. (`class_search.py`) nerozlišilo podobu B od simulované šifry „písmeno na slovo“ (0,046 proti 0,045), ale nemělo odečtený šev. Tady totéž hledání 20 tříd proti nule, která šev drží přesně: slova se na stránce prohazují jen mezi místy se stejným prvním a posledním znakem. Kontrola: do takto zamíchané ruky zapsaný latinský text po písmenu na slovo (typy slov rozdané písmenům náhodně, okraje slova i stránka zachované) na všech, polovině a čtvrtině míst. Dva běhy: třídy mezi všemi slovy a jen mezi slovy psanými aspoň dvanáctkrát.

**Výsledek:** **slabé: kontrola neprošla, o šifře „písmeno na slovo“ test nic neříká.** Zasazená písmena vyšla v obou bězích pod nulou (ruka 2: 0,054 až 0,075 proti 0,080 ± 0,010); při deseti tisících slovech na ruku se náhodné rozdání dvou tisíc typů písmenům slepým hledáním tříd naučit nedá. Platí vedlejší výsledek: rukopis leží nad nulou se zachovaným švem ve všech třech rukách (0,011 / 0,123 / 0,082 proti 0,002 / 0,080 / 0,061, tedy +4,0 / +4,2 / +5,0 odchylky). Pořadí nad šev „poslední znak → první znak“ existuje.

**Soubory:** `scripts/class_seam.py`, `data/class_seam_run.txt`, `data/class_seam_run_all_types.txt`

### Jak hluboko do dalšího slova šev sahá?
Z čeho je pořadí nad šev: dvojice sousedních slov, které stojí u sebe nejvíc nad a pod nulou se zachovaným švem, a podíl dalších slov s vysokým znakem podle posledního znaku slova před nimi, i zvlášť pro další slova se stejným prvním znakem (tam má nula stejné začátky po stejných koncích z konstrukce). Ruce 1, 2, 3; 60 zamíchání.

**Výsledek:** **platí: konec slova řídí i to, jestli další slovo dostane vysoký znak.** Po slově na `-y` a `-n` má další slovo vysoký znak častěji, po `-l`, `-r`, `-s` méně často, než dá šev a stránka, u všech tří rukou. Mezi dalšími slovy na `ch`: po `-l` 18 / 14 / 16 % proti 22 / 25 / 27 % (−3,6 / −8,6 / −6,5 odchylky), po `-n` 33 / 39 / 37 % proti 29 / 30 / 31 % (+2,9 / +6,6 / +4,3). U dalších slov na `q` nic (vysoký znak mají skoro vždy). Má to i ruka 1, která šev prvního znaku skoro nemá. Dvojice: `ol chedy` 100krát proti 73, `qokain chckhy` 23 proti 9 (ruka 3: 14 proti 6), `dain chedy` 19 proti 28, `chey chedy` 2 proti 11. Co z toho je slovo psané s mezerou (`ol chedy` jako `olchedy`, `or ain` 56 proti 30), změřeno není, a kontrola na srovnávacích textech taky ne.

**Soubory:** `scripts/seam_depth.py`, `data/seam_depth_run.txt`, FAKTA D18

### Špatná dobová šifra: nuly poznatelné od oka a symbol z části slova
Úvaha RemoteFox: kolem roku 1400 měla šifra homofony, nuly a kódová slova; čtenář musel platné slovo od vaty poznat od oka. Čtení je výběr (která slova platí: všechna, slova s jednou hodnotou jednoho rysu, bez ní, nebo dvě takové podmínky na dvou rysech; rysy začátek, vysoký znak, koncovka, první a poslední znak, počet `e`, první znak jádra) a symbol (jádro, koncovka, nebo políčko jádro × koncovka, kde se písmeno na úhlopříčce neukáže v žádné části zvlášť). U každého z 1 256 čtení proud symbolů vybraných slov po stránkách: kolik symbol říká o dalším, jen přes dvojice různých symbolů, proti nule, která drží první znak, poslední znak i vysoký znak. Kontrola: latinský text zasazený jedním takovým čtením (platí slova s vysokým znakem, písmeno je úhlopříčka políčka).

**Výsledek:** **platí (žádné čtení nevyčnívá), v rozsahu zkoušených čtení.** Zasazené čtení a jeho obměny obsadí celou špičku žebříčku (+1,9 / +8,5 / +4,7 u rukou 1 / 2 / 3; ruka 1 dostala své písmeno jen na 38 % míst) a zbytek zasazeného textu leží u nuly (medián +0,3). V rukopisu nejlepší čtení (`začátek ≠ o`, políčko) má nejmenší skóre +5,0, ale „všechna slova“ mají +3,8 / +4,4 / +6,9 a medián přes všechna čtení je +1,4 až +1,9: žádný výběr signál nesoustředí. Pořadí nad nulou je rozlité a malé (políčko 0,024 / 0,028 / 0,040 bitu) a dělá ho barva místa: sousedé mají častěji stejnou koncovku (`-edy` po `-edy` 376krát proti 309) a vyhýbají se sesterské (`-eey` → `-eedy` 19 proti 33, `-ey` → `-edy` 82 proti 104). Nezkoušené: výběr podle slova před, symbol ze tří rysů, kódová slova.

**Soubory:** `scripts/null_readings.py`, `data/null_readings_run.txt`

### Je poslední znak slova klíč, kterým se čte další slovo?
Poslední znak slova řídí začátek dalšího slova a jeho vysoký znak. Je to ozdoba souseda, nebo indikátor, kterým se další slovo čte? Tři pohledy, každý proti nule, která drží, co už víme (první znak a vysoký znak dalšího slova jdou za koncem slova před ním), a každý i na zasazeném klíči. (1) Zostření: index koincidence jádra, koncovky a políčka jádro × koncovka uvnitř skupin podle posledního znaku slova před. (2) Přejmenování: slova po jednom konci proti slovům po ostatních, koncovky párované podle profilu přes jádra a naopak. (3) Tři slova do hloubky: co říká konec prvního slova o třetím, když je u prostředního pevný první znak, vysoký znak a koncovka; vedle toho totéž pro slovo ještě o jedno dřív, které nese stejnou barvu místa, ale klíčem být nemůže. Zasazený klíč: text ze slov ruky, kde písmeno slova je (pořadí jádra + pořadí koncovky + posun podle posledního znaku slova před) mod 20 a slova hláskují latinský text; šev je zachovaný.

**Výsledek:** **platí (klíč, který přepíná abecedy, to není).** Zasazený klíč najdou všechny tři pohledy: políčko je uvnitř skupin ostřejší o 24 až 34 % (+40 až +60 odchylek), přejmenování vychází +6 až +258 a třetí slovo ví o konci prvního (+11 až +14), o slovu ještě dřív ne. Rukopis: zostření políčka +1,5 / +3,1 / +4,2 % (+4,1 / +5,1 / +8,7 odchylky), tedy desetina až pětina toho, co dá klíč; přejmenuje se nejvýš pár koncovek s rozdílem v setinách (po `-n` u rukou 2 a 3 +2,7 a +3,0; zasazený klíč +6 až +258). Tři slova do hloubky: konec prvního slova o políčku třetího +1,7 / +2,1 / +1,7 odchylky (0,012 až 0,013 bitu; zasazený klíč 0,083), slovo o jedno dřív +0,6 / −1,4 / −0,6. To malé kladné číslo může být průsak přes jádro prostředního slova, které test pevné nedrží (konec slova o jádru dalšího něco ví a jádro se u sousedů vrací). První verze testu (stejná stránka a stejné prostřední slovo, klíč zasazený jen na 38 až 46 % slov) neměla sílu; výpis `data/seam_key_run_first.txt`.

**Soubory:** `scripts/seam_key.py`, `data/seam_key_run.txt`

### Mění první znak řádku vztahy uvnitř řádku, když četnosti nechá?
Námitka RemoteFox: dosavadní testy prvního znaku řádku měří jen četnosti a přejmenování; klíč, který míchá něco jiného, jimi projde. Pro třináct vztahů (začátek → jádro, jádro → koncovka, začátek → koncovka; šev, koncovka → další začátek, jádro, koncovka, jádro → další jádro, vysoký znak → další vysoký znak; místo v řádku → začátek, koncovka, jádro, vysoký znak) se měří, o kolik se vztah liší mezi řádky podle jejich prvního znaku, s odečteným holým vlivem řádku na četnost. První řádky odstavců (začínají vysokým znakem) jsou vynechané. Nula: první znaky rozdané znovu mezi řádky stránky. Kontrola: v každém řádku se začátky slov posunou po řádku o 0, 1 nebo 2 místa podle prvního znaku; četnosti v řádku se nezmění.

**Výsledek:** **platí (nemění).** Všech 39 políček (13 vztahů, 3 ruce) leží mezi −1,5 a +2,8 odchylky; zasazený posun začátků test najde s +5 až +37 u všech vztahů, kterých se týká. První běh bez odečtení a s prvními řádky odstavců dal +5 až +16; dělala to četnost `p`/`f` v prvním řádku odstavce a míra, která změnu četnosti počítala jako změnu vztahu (výpis `data/line_key_relations_run_first.txt`). Kontrolu nemají vztahy, kterých se posun začátků netýká.

**Soubory:** `scripts/line_key_relations.py`, `data/line_key_relations_run.txt`

### Řídká šifra s pevným odstupem: stojí za platným slovem vždy stejně daleko další platné?
Návrh kralyka (`docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md`): platné slovo je slovo zprávy, za ním 5 až 10 slov vaty a jejich počet určuje to slovo; čte se po odstavcích. Pak další platné slovo stojí za slovem A vždy na jednom odstupu a dvojice slov zprávy, které se vracejí, se ukážou jako dvojice (A, B) právě tam. Pro každé slovo psané aspoň třicetkrát a každý odstup 1 až 25 uvnitř odstavce se slova nalezená na tom odstupu srovnají se slovy na kontrolních odstupech 12 až 25; skóre hrotu je největší odchylka na odstupech 5 až 11. Druhá míra jde po jednotlivých dvojicích: počet dvojice na jednom odstupu proti jejímu průměru na kontrolních, průměr dvaceti nejvyšších. Obojí i s vynecháním následníků podobných slovu A. Nuly: slova zamíchaná uvnitř řádku a uvnitř odstavce. Kontrola: latinský herbář zapsaný přesně podle hypotézy do odstavců a řádků ruky, vata losovaná z četností ruky, 0, 5 a 10 % špatně odpočítaných skoků. Ruce 1, 2, 3 a všechny dohromady.

**Výsledek:** **slabé: kontrola neprošla ani jednou mírou, o hypotéze test nic neříká.** Zasazenou šifru bez jediné chyby v odpočtu součet skóre nenajde (všechny ruce dohromady −1,5 odchylky; po rukách a při všech podílech chyb −2,5 až +3,5 bez řádu) a míra na dvojice taky ne (−1,3; po rukách −1,9 až +3,0); z dvaceti nejvyšších dvojic jich na pravém odstupu stojí 5, po rukách 1 až 6. Důvod je v počtech: nejčastější platné slovo stojí několikrát častěji jako vata, a ty výskyty žádný odstup nemají. Rukopis: součet skóre +0,9 / +2,9 / +0,1 u rukou 1 / 2 / 3 a +2,9 dohromady, dvojice +1,4 / +0,1 / −1,8 a +0,5 dohromady; při kontrole bez síly to nejde číst. Odchylky od návrhu: jeden přepis, nejisté mezery jen jako mezery, 120 a 300 zamíchání místo tisíce, vata jen losovaná (ne opisem), bez rozdělení podle délky řádku. První běh bez míry na dvojice je v `data/fixed_offset_run_first.txt`.

**Soubory:** `scripts/fixed_offset.py`, `data/fixed_offset_run.txt`, `docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Obstojí šifra Naibbe v mírách projektu a pomůže jí opisování tabulek od sousedů?
Návrh kralyka (`docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md`): text je šifra Naibbe (Greshko 2025), kde písař tabulku pro písmeno nevolí kartou, ale opisuje od sousedních slov. Šifra z autorových tabulek (vlastní implementace, při stejném semínku slovo od slova shodná s autorovým `naibbe.py`) zapsala 50 textů psaných latinkou, z každého 20 000 slov, řádky po 10 a archy po 300 slovech; k tomu autorův hotový šifrový text Plinia. Měřeno jako stroje: síto, návaznost slov a jader, koncovka → další jádro, čtyři jádra, slovník, šev, vazba předního a zadního kusu, a čtyři míry podobnosti sousedů proti zamíchání v blocích po 30 řádcích. Slova sloučena jako rukopis v `lines.voynich_paragraphs`. Pravidlo S1 z kralykova návrhu: s pravděpodobností p (0,5 a 0,9) se tabulka opíše od náhodného souseda ve stejné roli (tři slova před a slovo nad se dvěma sousedy). Předpověď před měřením: návaznost slov pod 0,025, šev do 0,03, vazba kusů pod 0,1, návaznost jader nad 0,005, 12 až 15 faktů; opis šev nevyrobí a podobnost sousedů přežene.

**Výsledek:** **základní Naibbe padá na švu a slovníku, ne na pořadí; opis šev nevyrobí (platí pro pravidlo S1; S2 a S3 neměřeno).** Medián 50 textů proti rukopisu B: fakta 12 z 21 (9 až 13); návaznost slov 0,006 proti 0,005; návaznost jader 0,000 proti 0,003; koncovka → další jádro 0,029 proti 0,082; čtyři jádra 47 % proti 54 %; různých slov na 20 000 3 203 proti 3 290, z nich psaných jednou 41 % proti 65 %; slov doložených v B 72 %; šev 0,005 proti 0,245; vazba předního a zadního kusu 0,373 proti 0,325; zápis 3,02 glyfu na písmeno vstupu. Autorův text Plinia vychází stejně (12 faktů, šev 0,003, psaných jednou 41 %). Více než polovina textů padá na podílu slov psaných jednou, třech faktech o švu, `ok` po `-n`, opakování ob slovo, shlucích častých slov a počasí koncovek. Opis: šev 0,005 (p = 0,5) a 0,007 (p = 0,9), psaných jednou 41 %; stejný přední kus vedle sebe 0,95 → 1,07 → 1,22 (rukopis B 1,06), nad sebou 1,00 → 1,12 → 1,28 (1,19), stejné jádro do tří slov 0,96 → 1,03 → 1,14 (1,17); při p = 0,9 návaznost slov 0,045 a fakt padá u 48 textů z 50. Z předpovědi nevyšla vazba kusů (čekáno pod 0,1), návaznost jader (čekáno nad 0,005) a to, že opis podobnost sousedů přežene (při p = 0,5 je jako v rukopisu). Meze: tabulky jsou laděné na slova podoby B, takže shoda v četnostech není nezávislý doklad; míry sousedů u rukopisu obsahují barvu řádku a místo v řádku; zápis je třikrát delší než vstup.

**Soubory:** `scripts/naibbe_tests.py`, `data/naibbe_tests_run.txt`, `data/naibbe/ZDROJ.md`, `docs/archiv/hypotezy_agenti/kralyk.md` (oddíl „Co se spočítalo“)

### Nese rukopis rozložený tabulkami Naibbe sled písmen a opisuje se v něm tabulka?
Slova rukopisu (odstavcový text rukou 2 a 3 v podobě B, 21 714 slov; ruka 1, 10 481 slov; nesloučený přepis) přečtena Greshkovými tabulkami tak, jak čte čtenář šifry: celé slovo z tabulek je jedno písmeno, jinak každý řez na přední a zadní kus. Mezi sousedy na řádku změřeno, kolik poslední písmeno slova říká o prvním písmenu dalšího, kolik tabulka slova říká o tabulce dalšího a kolik o ní říká poslední znak předchozího slova. Dvě nuly po 24 zamícháních: slova zamíchaná uvnitř stránky, a nula, která drží první znak, poslední znak a vysoký znak. Kontrola: tentýž rozklad a tytéž míry na 150 šifrových textech (Naibbe s kartami a s opisem p = 0,5 a 0,9), kde je písmeno a tabulka každého slova známá, a totéž po nahrazení poloviny slov náhodnými slovy z B. Předpověď: kontrola dá přes 0,1 bitu, rukopis pod 0,03; tabulka jde za posledním znakem.

**Výsledek:** **s Greshkovými tabulkami sled písmen v rukopisu není a tabulka se v síle p ≥ 0,5 neopisuje (platí; kontrola prošla).** Jedno čtení má 80,1 % slov B a 71,3 % slov ruky 1, víc čtení 2,4 % a 4,1 %, žádné 17,4 % a 24,6 %; celé slovo z tabulek je 48,2 % a 32,1 % slov; z různých slov nejde přečíst 54,2 % a 55,0 %. Sled písmen nad nulou se švem: B +0,012 bitu (4,9 odchylky), ruka 1 +0,002 (0,6); šifra +0,588 (0,369 až 0,900), autorův text Plinia +0,452, šifra s polovinou slov nahrazenou +0,065 (nejméně +0,035). Kontrola vrací písmena i tabulky bez chyby. V B jde tabulka za posledním znakem předchozího slova: poslední znak při známé tabulce +0,016 bitu (13,5 odchylky), tabulka při známém posledním znaku +0,001 (1,3). Tabulka → tabulka ve stejné roli: B +0,006 (6,3 odchylky), ruka 1 +0,012 (4,3); šifra s opisem p = 0,5 +0,175 a s polovinou slov nahrazenou +0,024, bez opisu +0,001. Meze: platí jen pro Greshkovy tabulky a jeho řez slova, šifru téhož typu s jinými tabulkami test nevidí; slabší opis (p = 0,25) měřen nebyl a zbytek +0,006 v B ho nevylučuje; zbytek 0,012 bitu ve sledu písmen v B není vysvětlený (nejspíš známá stopa koncovka → další jádro, neověřeno).

**Soubory:** `scripts/naibbe_tests.py`, `data/naibbe_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md` (oddíl „Co se spočítalo“)

### Opisuje se část slova od slova na řádku výš? (K3)
Kralykův první návrh (Naibbe, kde volbu písař opisuje od sousedů) bere polovinu okolí z řádku výš. Devět dvojic částí slova (začátek, jádro, koncovka), které F17 měří vodorovně, změřeno svisle: slovo proti slovu přímo nad ním, vlevo nad a vpravo nad, a „nad“ dvojím způsobem (stejné pořadí od levého kraje, stejná poměrná poloha v řádku; souřadnice ze skenu nejsou). Řádky se párují uvnitř odstavce, první řádky odstavců jsou vynechané. Nuly: horní řádky rozdané znovu mezi dvojice téže stránky (drží polohu v řádku a stránku) a slova horního řádku zamíchaná; buňka se počítá, když je nad 3 odchylky proti oběma. Kontrola: zasazený opis, kde se každá část slova s pravděpodobností 0,10 nebo 0,30 vezme od jednoho ze tří slov nad ním. Předpověď: rukopis žádnou buňku, kontrola tři opsané buňky v obou silách.

**Výsledek:** **platí pro opis v síle 0,30 a víc, slabé pro slabší.** Rukopis: 0 z 54 buněk nad 3 odchylky u všech tří rukou; stejná část přímo nad má u začátku +0,1 / +0,4 / +0,4, u jádra +1,8 / −0,2 / −0,3 a u koncovky +0,5 / +2,1 / −0,8 odchylky (ruce 1 / 2 / 3). Zasazený opis v síle 0,30: 15 / 16 / 15 buněk, stejná část přímo nad +6,3 až +11,0. V síle 0,10: 4 / 0 / 3 buňky a −0,6 až +3,2, tedy test ho nevidí spolehlivě; ta část předpovědi nevyšla. Text s rozdanými řádky: 0 z 54. První běh měl v hlavní nule chybu (řádek mohl dostat nad sebe sám sebe) a rukopis v něm vyšel −3 až −5; opraveno. Jedna buňka je nevysvětlená: ruka 3, začátek proti začátku slova vpravo nad, −5,2. Meze: jeden přepis, poloha podle pořadí slov a ne podle skenu, bez prvních řádků odstavců.

**Soubory:** `scripts/kralyk_tests.py k3`, `data/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Podobá se pět slov za prvním slovem odstavce tomu slovu? (K4)
V řídké šifře s odstupem 5 až 10 je první slovo odstavce platné a pět slov za ním je vata u každého odstavce, bez znalosti přeskoku; kralyk čeká, že vata vzniká opisem a obměnou slov poblíž včetně platného. První slovo bez ozdobného `p`/`k` a bez začátku srovnáno s každým z pěti slov za ním: stejné jádro, editační vzdálenost nejvýš 1, průměrná vzdálenost. Nula: totéž první slovo proti slovům na stejných místech jiných odstavců téže stránky (tisíc rozdání). Ozvěnu jádra hlídá stejné měření od 7. a 13. slova odstavce. Kontrola: zasazená řídká šifra s vatou losovanou z četností a s vatou psanou opisem s pravděpodobností 0,25 a 0,75. Předpověď: rukopis po prvním slově nic nad to, co po 7. a 13.; opsaná vata mnoho odchylek.

**Výsledek:** **platí (vata opisující platné slovo za prvním slovem odstavce není).** Rukopis po prvním slově: stejné jádro −0,3 / +1,4 / +0,3 odchylky (podíl 0,048 / 0,060 / 0,033 proti 0,049 / 0,047 / 0,032 jinde na stránce), vzdálenost nejvýš 1 +1,8 / +1,2 / +0,8; po 7. a 13. slově nejvýš +3,6. Zasazená vata opisem 0,25: +5,4 / +7,2 / +10,3; opisem 0,75: +10,1 / +12,5 / +25,7; losovaná vata −0,6 / +0,0 / −0,4. Předpověď vyšla. Meze: neříká nic o vatě, která platné slovo neopisuje, ani o případu, kdy první slovo odstavce platné není; jestli se liší slovník druhého až šestého místa od dalších míst, měřeno není.

**Soubory:** `scripts/kralyk_tests.py k4`, `data/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Vede od začátku odstavce řetěz, kde přeskok určuje rys slova? (K5)
Rozšíření kralykova návrhu: přeskok si písař těžko pamatuje ke každému slovu, spíš ho pozná od oka. Sedm rysů (délka v glyfech, první glyf, poslední glyf, koncovka, začátek, počet `e`, vysoký znak), každý s nejvýš šesti třídami. Na sudých odstavcích se projdou všechna přiřazení třída → přeskok 5 až 10 (až 46 656) a vezme se to, jehož řetěz od prvního slova odstavce má nejvíc opakovaných sousedních dvojic nad řetězy stejné délky s náhodnými skoky. Na lichých odstavcích se řetěz toho přiřazení změří proti 200 řetězům s týmiž skoky v náhodném pořadí: opakované dvojice a bity, které slovo řetězu říká o dalším. Kontrola: zasazená řídká šifra, kde přeskok určuje právě ten rys, s 0 a 5 % špatně odpočítaných skoků. Ruce 1, 2, 3 a všechny dohromady. Předpověď: kontrola se najde, rukopis žádný rys nad 3 odchylky.

**Výsledek:** **platí (řetěz s přeskokem podle jednoho z těchto rysů v rukopisu není).** Zasazený řetěz: u všech rukou dohromady se přiřazení vrátilo celé ve 14 případech ze 14 (opakované dvojice +9,9 až +22,1 odchylky); po rukách bez chyb v 18 z 19 (+7,9 až +25,0), s 5 % chyb v 17 z 20. Rukopis: opakované dvojice −1,3 až +1,6 po rukách a −1,1 až +1,9 dohromady, bity −1,6 až +1,7; žádný rys v žádné ruce. Na rozdíl od testu pevného odstupu má tenhle sílu, protože sčítá přes celý řetěz. Meze: nevidí stálý přeskok stejný pro všechna slova, přeskok podle celého slova, kombinaci rysů, víc než šest tříd, řetěz, který nezačíná prvním slovem odstavce, a přeskoky mimo 5 až 10. První běh hledal jiným skórem a zasazený řetěz neviděl (`data/kralyk_tests/k5_first.txt`).

**Soubory:** `scripts/kralyk_tests.py k5`, `data/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Které hotové míry by řídkou šifru poznaly? (K6)
Zasazená řídká šifra (přeskok podle slova) puštěná mírami, které projekt má, vedle rukopisu. Dvě podoby vaty: losovaná z četností ruky a psaná opisem (s pravděpodobností 0,75 slovo napsané od posledního platného, čtvrtina doslova, jinak s jednou částí vyměněnou). Pět textů od každé podoby a ruky. Předpověď: u losované vaty odliší jen šev, u opsané navíc slovo ob jedno a vlastní opakovaná slova.

**Výsledek:** **platí jako rozbor síly: řetěz sám naše míry nevidí, vatu psanou opisem vidí skoro všechny.** Součet zisku ze slov o 6 až 11 míst zpět: rukopis 0,009 / 0,020 / 0,007, losovaná vata 0,018 / 0,019 / 0,014; stejně neodliší návaznost slov a jader, slova vázaná na odstavec ani čtyři nejčastější jádra. Losovanou vatu odliší šev (0,140 / 0,259 / 0,240 proti 0,00) a jeho dosah na vysoký znak, to je ale vlastnost generátoru vaty; rozdíl v podílu slov psaných jednou dělá losování s vracením. Vata opisem: návaznost jader 0,177 / 0,136 / 0,195 proti 0,000 / 0,001 / 0,001, vlastní opakované slovo na 90 slov 2,19 / 1,77 / 2,03 proti 0,052 / 0,050 / 0,038, slovo ob jedno 10,3 / 7,4 / 12,9 proti 1,8 / 2,5 / 2,4. Nuly ve vzdálenosti, návaznosti a lokalitě tedy o řídké šifře s vatou bez opisu neříkají nic; rozhodují K4 a K5. Meze: jedna síla opisu; index koincidence po arších a paralelní místa puštěné nebyly.

**Soubory:** `scripts/kralyk_tests.py k6`, `data/kralyk_tests_run.txt`, `docs/archiv/hypotezy_agenti/kralyk.md`

### Jsou slitá slova chyba písaře, nebo způsob psaní mezer?
Otázka RemoteFox. Čtvrtina slov nepadne do vzorce tří částí a většina z nich jde rozříznout na dvě slova, která do něj padnou (A16). Chyba by lepila cokoli k čemukoli; zvyk by lepil určité kusy. Na odstavcovém textu rukou 2 a 3, s oběma druhy mezer přepisu zvlášť (jistá a nejistá): u krátkých kusů před slovem ve vzorci, jak často je kus psaný dohromady se slovem a jak často zvlášť; délka kratšího z obou kusů u rozříznutelných slov; jak často jsou slitá dvě běžná slova o třech a více znacích; a slovník prvních 20 000 slov, jak je psaný a se slitými slovy rozříznutými zpět.

**Výsledek:** **není to nahodilá chyba, je to zvyk v psaní mezer u krátkých kusů; a dělá polovinu „slov psaných jednou“.** Jak často se kus píše dohromady s dalším slovem, záleží na tom, který kus to je: `l` 90 %, `r` 78 %, `ol` 71 %, `al` 54 %, `or` 35 %, `ar` 31 %. Kde stojí zvlášť, je mezera v přepisu nejistá ve 36 až 62 % případů (v celém textu 8 %), tedy i přepisovatelé váhali. U rozříznutelných slov má kratší kus jeden znak ve 26 %, dva ve 47 %, tři ve 23 % a čtyři a víc ve 4 %. Dvě běžná plná slova jsou slitá v 7,9 % případů (389 proti 4 525 s mezerou); to je míra, která na přehlédnutou mezeru vypadá. Slovník: jak je psáno 4 397 různých slov a 69 % jednou; po rozříznutí 2 069 a 57 %; bez 588 slov (2,9 %), která do vzorce nepadnou a rozříznout nejdou, 1 626 a 46 %. Stroje, které píšou jedno nastavení na slovo (S1 2 108 a 34 %, S5a 3 064 a 42 %), se tedy mají měřit proti 46 až 57 %, ne proti 65 až 68 %. Meze: rozříznutí bere každý řez, který dá dvě slova ve vzorci, takže může říznout i slovo, které je jedno; počítáno bez slučování volných tvarů, proto jiná čísla než A16 (jiné čtení značek přepisu).

**Soubory:** `scripts/glued_words.py`, `data/glued_words_run.txt`, FAKTA A17

### Zavře velký list, přívěsek nebo delší kotouč díry stroje S1?
Otázka RemoteFox, navazuje na dvě vrstvy slovníku (A16). Šest strojů postavených nad S1: S4 (list s 1 016 políčky místo 514), S5a (S4 a přívěsek z rukopisu u slov mimo seznam, nese třídu posledního písmene), S5b (S4 a přívěsek jako volná vata podle módy archu), S6 (dva dlouhé kotouče se zarážkami a řetězem, bez seznamu), S7 (tytéž kotouče bez řetězu, přívěsek, mřížka) a S8 (list jako úplný glosář všech slov, přívěsek je číslo dávky). Všechny míry S1 až S3 a k nim lokalita slov (P43), podíl slov mimo vzorec, obliba archu na prvním znaku a čitelnost zpět; 50 textů po 20 000 slovech, mediány, rukopis týmiž funkcemi. Kontrola na kruh: tentýž stroj nad zamíchanými slovy vstupu. Předpovědi v docstringu skriptu před měřením.

**Výsledek:** **díru nezavře žádný (slabé pro oblibu archu z volby písaře, zkoušena jedna síla).** Velikost listu přidá málo: S4 2 790 různých slov a 38 % jednou (S1 2 108 a 34 %, rukopis 3 290 po sloučení, 4 261 jak je v přepisu, 65 až 68 %). Přívěsek nesoucí konec slova je nejlepší zlepšení: S5a 3 064 slov, 42 % jednou, rozptyl délky 1,60 (1,56), mimo vzorec 22 % (27,5 %), vstup jednoznačně u 81 % slov. Slova jednou spraví jen úplný glosář (S8: 4 750 slov, 64 %), a ten padá na lokalitě: vlastní opakované slovo 0,28 na dokument (rukopis 0,01 až 0,07), poměr vázaných slov 1,38 (1,08 až 1,15). Volná vata (S5b) dá 4 550 slov a 50 % jednou stejně nad textem jako nad zamíchaným vstupem a obliba archu z ní nevznikne (0,007 bitu, rukopis 0,076 až 0,100). Dlouhé kotouče s řetězem (S6) mají návaznost 0,330 (0,267 i nad zamíchaným vstupem), stopu 0,652, 2 096 slov a zpět jdou přečíst 2 % slov; bez řetězu (S7) 1 988 slov a vazbu kusů 0,77. Obliba archu je u všech strojů celá ze vstupu (nad zamíchaným vstupem 0,000) a zůstává na 0,047 až 0,056 proti 0,11 až 0,15. Předpovědi vyšly u S4, S5a a S8; u S5b nevyšla móda, u S6 návaznost (čekáno 0,03) a slovník, u S7 vazba kusů. Meze: políčka, přívěsky, šev a pravidla řádku jsou odečtené z rukopisu, takže tvar slova, šev, okraje a podíl mimo vzorec nejsou zkouška; kontrola se zamíchaným vstupem slovník od textu neoddělí (četnosti slov zůstávají); móda písaře zkoušena v jediné síle; velký list má 1 016 políček, ne 1 400, protože začátek slova dodává opis; dávka neprošla nezávislou recenzí.

**Soubory:** `scripts/machines_appended.py`, `data/machines_appended/summary_run.txt`, `data/machines_appended/tables_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (stroje S4 až S8)

### Jak rozdělit slitá slova zpět a kolik jich je? (odlitý korpus)
Otázka RemoteFox. Slitá slova jsou zvyk v psaní mezer (A17) a všechny stroje se měřily proti slité podobě. Funkce, která slitá slova rozdělí, ve dvou podobách, a korpus uložený tak, aby ho ostatní skripty četly stejnou cestou jako rukopis (`data/unglued/careful.txt`, `loose.txt`, `rest.txt` ve formátu přepisu; řeže se syrová EVA, volné tvary slučují čtecí funkce jako vždy: `t→k`, `f→p`, `cth→ckh`, `cfh→cph`, `sh→ch`, `ii→i`). **Opatrná podoba:** slovo mimo vzorec přední kus + počet `e` + zadní kus se rozřízne, když kratší část je kus a delší část stojí v přepisu aspoň dvakrát sama. Kus je slovo, které stojí samo aspoň v 0,1 % slov (39krát z 38 718) a které se s tímtéž sousedem píše i zvlášť aspoň v 5 % míst, kde se s ním potkává (zvlášť vpředu a zvlášť jako přívěsek vzadu). Druhá podmínka přibyla po prvním pohledu na data, před měřením vlastností: samotná první řezala `chek+y`, `chd+ar`, `qo+daiin`, `o+daiin`, které rukopis zvlášť píše v 0 až 2 % míst. **Volná podoba:** pravidlo z `glued_words.py` (každý řez na dvě slova ve vzorci). Kontrola na textu, kde hranice známe: (1) rukopis rukou 2 a 3 jen ze slov ve vzorci, krátké kusy slité se sousedem s podíly rukopisu; (2) opatrný korpus slitý znovu (pro opatrnou podobu je to kruh, ukazuje ale, co vedle řeže volná); (3) text bez slití. Funkce se kusy učí z textu, který dostane. Předpovědi v docstringu.

**Výsledek:** **platí pro opatrnou podobu s chybou kolem desetiny hranic; volná řeže vedle.** Opatrná rozřízne 17,9 % slov (ruce 1 / 2 / 3: 13,0 / 17,8 / 21,1 %), volná 24,0 % (18,5 / 22,5 / 27,4 %). Kusů prošlo 102 ze 158: vpředu `l` (zvlášť v 10 % míst), `ol` (25 %), `r` (22 %), `al` (27 %), `or` (52 %), `ar` (51 %), `sho`, `s`, `y`, `qol`, `chol`, `dal`; vzadu `aiin` (18 %), `ar`, `al`, `dy`, `or`, `ol`, `am`. Neprošly `o` (2 % při 1 313 slitých místech), koncové `y` (1 %, 721), `cho` (4 %, 657), `d` (1 %, 331) a `qo` (2 %, 301). Dvojice, kterou řez vyrobí, stojí v rukopisu i zvlášť u 51 % slov rozříznutých opatrně a u 5 % slov, která řeže jen volná podoba (`che+ky`, `o+daiin`, `ch+oky`). Kontrola 1 (1 169 slitých slov, 6 % z nich padne do vzorce a nejdou vidět žádným pravidlem): opatrná vrátí 85,2 % viditelných hranic správně, 1,8 % jinde a 13,0 % mine; volná 95,2 % a 4,8 % jinde. Že v téhle kontrole žádná podoba neřízne celé slovo, plyne z konstrukce (celá slova jsou ve vzorci a ta se neřežou), o řezání vedle tedy mluví jen kontrola 2. Slití samo zvedne slovník toho textu z 1 504 různých slov a 47 % jednou na 2 296 a 61 %; opatrná ho vrátí na 1 609 a 52 %. Kontrola 2: opatrná 90,2 % správně, 2,4 % jinde, vedle řízne 1,8 % celých slov; volná 81,7 %, 11,4 % jinde a vedle 8,9 % celých slov. Po opatrném řezu zůstává mimo vzorec 10,0 % slov (2 684 různých, 87 % jednou): 64 % jsou dvě slova vzorce, kde žádná část není kus (`odaiin` 66, `choky` 40, `choty` 39), 14 % vzácný znak nebo rozbitá ligatura (`g`, `x`, `ckhh`), 11 % `e` mezi lavicí a vysokým znakem (`cheky` 66, `checkhy` 48), 10 % tři slova vzorce. Po volném zůstává 3,9 % (1 324 různých, 93 % jednou): 58 % jsou tři slova vzorce za sebou (`lodaiin`, `raraiin`, `lcheckhy`), 39 % vzácné znaky a šum přepisu, 3 % ostatní; nic dalšího soustavného. Předpovědi: podíl řezu u opatrné vyšel výš (čekáno 16 %), kusů třikrát víc než čekaných 30, neviditelných slití 6 % místo pětiny; přesnost kontroly vyšla. Meze (zčásti z nezávislé recenze): obě kontroly slévají podle modelu „kus + soused“, takže neříkají, jestli jsou `odaiin` nebo `choky` jedno slovo; text kontroly 1 je lehčí než rukopis (po slití má mimo vzorec 7 % slov, rukopis 25 až 31 %); opatrná podoba zbytek po řezu dál neřeže, i když sám do vzorce nepadne, takže řezů je asi o dvacetinu míň, než by pravidlo dalo opakovaně; prahy 0,1 % a 5 % jsou volba (při 0,05 až 0,2 % a 2,5 až 10 % řeže 16,3 až 19,7 % slov); řez „slovo + přívěsek“ (`ched+ar`, `qoked+aiin`) stojí na tom, že `ched` a `qoked` jsou doložená slova, a je nejistější než řez předního kusu.

**Soubory:** `scripts/unglued.py`, `data/unglued/corpus_run.txt`, `data/unglued/check_run.txt`, `data/unglued/careful.txt`, `docs/pozorovani/odlity_korpus.md`, FAKTA A18

### Které vlastnosti textu byly věc slitých slov?
Otázka RemoteFox. Všech 21 faktů síta a řádky tabulky „co text od pomůcky vyžaduje“ (`docs/archiv/hypotezy_agenti/mechanismus.md`) na rukopisu jak je psán, odlitém opatrně a odlitém volně, týmiž funkcemi, kterými ta čísla vznikla, po rukách 1 / 2 / 3 nebo A / B. Návaznost slov navíc s vynecháním odříznutých kusů (text jen z „plných“ slov) a s vynecháním všech slov, která jsou typem kusu. Nula každé míry je ta, kterou má její funkce (zamíchání uvnitř stránky, bloku 300 slov nebo řádku). Předpovědi v docstringu.

**Výsledek:** **platí: slití dělalo velikost slovníku, délku slova, čtyři jádra, vazbu kusů a nulovou návaznost slov v B; slova psaná jednou, arch, okraje řádku a lokalita drží.** Opatrný řez, B: různých slov na 20 000 z 3 290 na 1 894 (volný 1 462), slova psaná jednou 65 → 63 % (volný 55 %), entropie slova 8,6 a 9,1 → 7,5 a 7,8 bitu, deset nejčastějších slov 20 až 23 → 30 až 32 % textu, délka slova rukou 2 a 3 z 4,36 a 4,60 na 3,69 a 3,78 znaku (rozptyl 1,53 a 1,60 → 1,58 a 1,68), slova ve vzorci 75 a 69 → 92 a 90 %. Čtyři nejčastější jádra 53 → 69 % (A 45 → 55 %), vazba předního a zadního kusu 0,325 → 0,701 bitu (odříznutý kus má prázdný přední kus). **Návaznost slov v B 0,005 → 0,033 (volný 0,045), v A 0,003 → 0,007;** po rukách 0,002 / 0,003 / 0,002 → 0,006 / 0,021 / 0,022. Celý vzrůst dělají odříznuté kusy: bez nich 0,006 (B) a 0,004 (A), bez všech slov typu kusu 0,000 až 0,001. Návaznost jader 0,003 → 0,011, koncovka → další jádro 0,082 → 0,111 (A 0,030 → 0,060), šev 0,138 / 0,257 / 0,238 → 0,194 / 0,345 / 0,351, opakované trojice slov 4,6 → 2,9násobek zamíchaného. Dosah švu na vysoký znak (D18) drží a je ostřejší: další slovo na `ch` má po `-l` vysoký znak v 9 % a 8 % (ruce 2 a 3) proti 20 a 18 % z nuly, jak je psáno 16 % proti 26 %. Nemění se: obliba archu (arch → zadní kus 0,115 / 0,147 / 0,145 → 0,121 / 0,146 / 0,157), okraje řádku (první slovo bez začátku 21 %, poslední na `m` 18 %, bez `e` 76 → 79 %), slovo ob jedno, shluky častých slov, bity na znak (1,89 a 1,96 → 1,84 a 1,89), pevnost pozic, zarážky (1,9 až 3,9 → 1,9 až 3,1 % slov v zavřených políčkách; volný řez 7 až 10 %, tedy vyrábí slova, která vzorec zavírá), vlastní opakovaná slova (0,07 / 0,05 / 0,01 → 0,04 / 0,02 / 0,02) a poměr slov vázaných na odstavec (1,13 / 1,15 / 1,08 → 1,05 / 1,10 / 1,09). Půlky odlitého B splní se starými rozsahy 18 a 19 faktů z 21 (padá díl deseti slov, poměr různých slov a entropie slova), volně odlité 16 a 16. Předpovědi: nevyšla slova jednou (čekáno 55 %, je 63 %), slovník (čekáno 2 300), čtyři jádra (čekáno 55 %); návaznost vyšla směrem, ne velikostí (čekáno 0,05); bez kusů vyšla. Meze: čísla platí pro tenhle řez; kde se opatrný a volný liší (slova jednou 63 a 55 %, zavřená políčka), leží pravda mezi nimi nebo u opatrného; „návaznost bez kusů“ měří text s dírami, ne jiný rukopis.

**Soubory:** `scripts/unglued.py`, `data/unglued/properties_run.txt`, `docs/pozorovani/odlity_korpus.md`, FAKTA A19

### Sedí některý stroj nebo šifra na rukopis s rozdělenými slitými slovy?
Otázka RemoteFox. 66 strojů a šifer ze souhrnné tabulky (bez P4, které je M7 A, a sedmi, které se na tyhle míry neměřily), Naibbe z autorových tabulek a s opisem a návod pro písaře (`gen_e`). Starý skript stroje běží beze změny a text se mu odebere v místě, kde staví síto; pak se rozřízne stejnou funkcí jako rukopis (kusy rukopisu, slova stroje jako zbytky) a měří proti opatrně odlitému rukopisu: 21 faktů s rozsahy posunutými podle půlek odlitého B a čtyři míry souhrnné tabulky s pásmy z odlitého rukopisu (návaznost slov −0,013 až 0,053, čtyři jádra 50 až 74 %, aspoň 1 151 různých slov, délka do 2,0). S1, S4, S5a, S8, M7 B a kontroly na 25 textech, ostatní na 4 až 13; prvních sedmnáct i proti volné podobě. Kontroly: zamíchaná písmena z rodiny šifer; S1, S5a a S8 nad zamíchanými slovy vstupu; opakování staré míry na týchž textech (S1 13 faktů, 0,000, 2 093 slov proti 2 108 na padesáti textech; O10 a O2 přesně). Předpovědi v docstringu.

**Výsledek:** **nesedí nic; pořadí se přeskládalo (slabé: pásma jsou hrubá a o pořadí rozhodují čtyři jádra).** List se seznamem slov vypadl z pásma čtyř jader: S1 48 %, S4 46 %, S5a 45 %, S8 48 % proti 55 % (A) a 69 % (B); z prvních čtyř míst jde na 5., 6., 16. a 7. Slovník mu sedí líp než dřív (S1 1 565, S4 2 238 proti 1 894), slova psaná jednou ne (33 až 42 % proti 63 %; S8 50 %). Ve všech čtyřech pásmech jsou nově mřížky nad slabikami G1 a G4 (řez jim rozdělí 29 až 30 % slov, čtyři jádra 56 a 57 %), ale mají 31 a 32 % slov jednou, vlastní opakované slovo 0,16 na dokument a šev 0,06 proti 0,35. Naibbe: všechna čtyři pásma (návaznost 0,051, čtyři jádra 61 %, 2 007 slov), šev 0,121 místo 0,005, ale slov jednou 43 %, obliba archu 0,000 a 12 faktů; s opisem návaznost 0,093. Návod pro písaře: 20 faktů a čtyři pásma, ale vlastní opakované slovo 0,18 (rukopis 0,01) a poměr vázaných slov 1,46 (1,05). Řetězy O10, O2 a M7 B se neřežou; O10 má slovník nově v pásmu (1 313), čtyři jádra 45 % ne. Zamíchaná písmena splní 16 faktů, víc než každý stroj nad textem kromě indikátoru (16). S1, S5a a S8 nad zamíchanými slovy vstupu dají totéž co nad textem kromě lokality (poměr 1,0) a obliby archu (0,00). Předpovědi: vyšly S1, S8, „žádný list ve čtyřech pásmech“ a „nic nesedí na všechno“; nevyšlo, kolik se řeže u S5a (5 % místo 20 %), u Naibbe a mřížek (pětina až třetina místo skoro nic) a u zamíchaných písmen. Meze: pásmo návaznosti nevyřadí žádný stroj, který měl dřív nulu; S1 je pod pásmem čtyř jader o dva body; výběr každého druhého textu má čtyři jádra o dva až tři body výš než všech padesát; tabulky strojů jsou odečtené ze slitého rukopisu, takže tvar slova, šev a podíl mimo vzorec nejsou zkouška; volná podoba jen u sedmnácti strojů; souhrn strojů neprošel nezávislou recenzí (skripty ano).

**Soubory:** `scripts/unglued_machines.py`, `data/unglued/machines_summary_run.txt`, `data/unglued/machines_table_run.txt`, `data/unglued/machines_runs.jsonl`, `docs/pozorovani/odlity_korpus.md`, `docs/archiv/hypotezy_agenti/mechanismus.md` (souhrnná tabulka proti odlitému rukopisu)

### Jsou slova psaná jednou překlepy, slitá slova, nebo výjimky?
Žádný stroj nepíše tolik slov jednou jako rukopis. Zkoušelo se, co ta slova jsou: třída podle vzorce slova, vzdálenost od běžného slova (psaného pětkrát a víc), místo na řádku a stránce, shluky a sousedé. Vzdálenost a shluky se měřily i na rukopisu se slovy vzorce znovu složenými z nezávislých kusů, na rukopisu bez slov psaných jednou se zasazenými překlepy (jeden znak změněný, vynechaný nebo přidaný, stejně často jako slova jednou) a na 30 textech v jazycích. Celý rukopis, opatrně odlitá podoba: 46 235 slov, 5 464 různých, 3 765 jednou.

**Výsledek:** **překlepy to nejsou. Z větší části jsou to dál slitá slova a šum přepisu, a hromadí se na okrajích řádku.**

- **Třídy:** 45 % jde rozdělit na dvě slova vzorce, 10 % na tři, 16 % má vzácný nebo nečitelný znak, 22 % je slovo vzorce s neobvyklým kusem a 6 % slovo vzorce z obvyklých kusů. U slov psaných pětkrát a víc je to 12 / 0 / 1 / 30 / 57 %.
- **Blízkost běžnému slovu:** jeden znak od běžného slova leží 51 % (texty 5 až 34 %, medián 25 %). Rukopis z nezávislých kusů dá 53 %, zasazené překlepy 92 %. Slova psaná dvakrát až čtyřikrát: 91 %. Slovník je tak hustý, že blízkost překlep od vzácného nastavení neodliší.
- **Druh rozdílu:** skoro vždy znak navíc (`+e`, `+ch`, `+y`, `+o`, `+d`, `+sh`), ne záměna podobných znaků. Deset nejčastějších druhů dělá 36 % (texty 35 %, překlepy 41 %).
- **Místo v textu odstavců:** první slovo řádku 14,8 %, poslední 12,3 %, uvnitř řádku 5,7 %; první slovo odstavce 35,5 %; první řádek odstavce 13,1 %, ostatní řádky 5,8 %. Ruka 1 / 2 / 3: 9,5 / 4,9 / 7,3 %. Popisky 18,1 %. U nejisté mezery míň (5,5 %), u přerušení kresbou v psané podobě víc (16,6 % proti 13,1 %).
- **Shluky:** rozptyl po stránkách je 4,6krát nad náhodou (texty medián 3,5; překlepy 0,9). Slovo psané jednou stojí po slově psaném jednou 1,40krát častěji než na zamíchané stránce (texty 1,15; překlepy 0,88).
- **Sousedé:** slovo o jeden znak jiné ve stejném nebo sousedním řádku má 9 % z nich, na zamíchané stránce taky 9 %. Opis sousedního slova s chybou to není.

Kontrola se zasazenými překlepy je hrubá: stejná míra všude, žádný model ruky. Písaře, který chybuje jen někde, nevylučuje. „Jde rozdělit na dvě slova vzorce“ platí i pro 12 % běžných slov, takže ne všech 55 % jsou slití.

**Soubory:** `scripts/rare_words.py`, `data/rare_words_run.txt`, FAKTA A20

### Co jsou slova psaná jednou? (čtyři výklady proti sobě)
Otázka RemoteFox: kolik slov psaných jednou tam opravdu je a nejsou slitá nebo překlepy? Na podílu slov psaných jednou stojí hlavní důvod, proč projekt vyřazuje stroje s konečnou zásobou slov (kotouče, seznamy). Zkoušely se proti sobě čtyři výklady, každý s kontrolou nebo zasazeným textem: chybí mezera; jméno, které písař nechtěl rozdělit (RemoteFox: mezery jsou dělení textu na zhruba stejně dlouhé kusy); písařská chyba; výtvor okraje psaní. K tomu prohlídka 30 dlouhých slov psaných jednou a 30 dvojic běžných sousedů na skenech, naslepo.

> !! **Oprava po recenzi z 6. 10.** ([recenze](docs/pozorovani/recenze_2026-10-06_b.md)). Hlavní závěr níž je silnější než čísla. Řez „do konce“ dá 41 až 42 % i z textu se zamíchanými znaky (38 až 45 %) a obdobný řez srazí podíl i v textech jazyků; shoda čtyř korpusů je z konstrukce. Platí užší věta: 83 % slov psaných jednou nesedí do vzorce jednoho slova, a konečná sada **dílů** slov se slepováním dá v psaném textu tolik slov jednou co rukopis (70 až 80 % proti 66 %), takže podíl nevylučuje stroj, který psaná slova skládá z dílů. Seznam celých psaných slov dá 0 %; proti strojům s celými slovy na políčkách důvod platí dál. Kolik z podílu dělá psaní mezer, není rozhodnuté (41 až 63 % podle řezu).

**Výsledek (původní znění, viz opravu výš):** **podíl slov psaných jednou dělá hlavně psaní mezer, ne slovník.**

| jazyk B, prvních 20 000 slov, slova mimo vzorec rozdělená na slova vzorce až do konce | různých | jednou | z různých | ze všech slov |
|---|---|---|---|---|
| jak je psán | 1 038 | 424 | 40,8 % | 2,12 % |
| očištěný | 989 | 409 | 41,4 % | 2,04 % |
| opatrný řez | 970 | 400 | 41,2 % | 2,00 % |
| volný řez | 1 021 | 427 | 41,8 % | 2,14 % |

Bez dělení do konce je to 53 až 65 % a podoby se liší; po něm splynou. V celém textu odstavců zbude 619 až 628 slov psaných jednou místo 1 215 až 3 590.

- **Konečná zásoba to umí.** 574 kusů (po řezu psaných aspoň pětkrát), v pořadí rukopisu a slepených podle podílů rukopisu: 70 % slov jednou v očištěném korpusu (rukopis 66 %), 56 % ve volném (53 %), 12 % po řezu do konce. Táž zásoba losovaná 22 až 23 %; přední díl × zadní díl losované nezávisle 36 až 37 % (rukopis po řezu do konce 38 %). Zásoba obsahuje i díly slov (`l`, `che`, `o`); je to seznam plus pravidlo mezer.
- **Chybí mezera: napůl.** Pro: 80 % řetízků je jen z kusů psaných aspoň desetkrát, sousední kusy stojí i s mezerou stejně často jako obyčejní sousedé (57,8 proti 58,6 %), dlouhých slitých slov není nadbytek (662 ze tří kusů, nezávislé vynechání mezery by dalo 1 103). Proti: kusy uvnitř slitého slova na sebe navazují jinak než slova přes mezeru (po `l` uvnitř `k` 22 %, přes mezeru 9 %; vzdálenost rozložení 0,29 až 0,57, kontrola 0,08 až 0,16) a slévají se nejkratší kusy.
- **Jméno, které písař nedělil: tři předpovědi ze čtyř ne.** Délka slov je užší než u jazyků (rozptyl ku délce 0,36 proti 0,52), ale dvakrát širší než dělení po 4,7 znaku (0,17). Slova kolem dlouhého slova jednou nejsou kratší (4,63 proti 4,50 znaku; zasazené vyrovnání by dalo 4,05). Řetízek se na stránce nevrací častěji než obyčejná trojice slov (1,31 proti 1,38). **Vyšlo místo:** řetízek psaný jednou je 10,0 % prvních slov odstavce a 9,3 % popisků, uvnitř kusu psaní 1,1 %, a délkou slova to není.
- **Chyby: nestačí.** Věrohodné záměny tvarů dají nejvýš 325 slov jednou z 619, i když je chybných 40 % slov. Podíl chyb 2 až 5 % přidá 65 až 200 slov a vyloučit nejde.
- **Okraje psaní: málo slov.** Znak navíc vysvětlí asi 30 slov ze 618; za kresbou je přebytek stejný jako na začátku řádku (sedí s A35). `m` na konci: záměnu nic nepodporuje.
- **Nové:** slitá slova ze tří a víc kusů o nejvýš dvou znacích (`araral`, `lolor`, `daldalol`; 133 slov) stojí ve 39,8 % poslední v řádku; stejně dlouhá slova v 11,0 %.
- **Skeny, naslepo:** slova psaná jednou 23 bez mezery, 6 úzká mezera, 1 zřetelná; dvojice sousedů 1 bez mezery, 4 úzká, 24 zřetelná, 1 neurčeno. Přepis čte stránku věrně.
- **Rychlý počet z hlavní relace nic nerozlišuje.** Že 1 110 z 1 215 slov jde složit z běžných slov, platí i pro 94 % běžných slov samých; je to vlastnost stavebnice, ne důkaz slití.

Meze: všechno „do konce“ stojí na jednom vzorci slova, který bere slova na `l-` a tvary jako `cheky` za slitá; je to horní mez toho, co slévání vysvětlí. Opatrnější dělení (jen slova složená celá z kusů psaných samostatně aspoň desetkrát) nechá 45 až 58 %. Stroje projektu touhle cestou neprošly. Zasazené texty mají po jednom až dvou bězích. Nezávislá recenze neproběhla.

**Soubory:** `scripts/words_once.py`, `data/words_once_run.txt`, výpis všech 1 215 slov `data/words_once.tsv`, [dokument s výřezy](docs/pozorovani/slova_jednou.md), FAKTA A36 až A44


### Normalizovaný korpus: co udělají vrstvy se slovníkem?
Všechna slova rukopisu se uložila do jedné tabulky s polohou a s vrstvami úprav: šum přepisu, znak navíc před prvním slovem řádku a odstavce, opatrný a volný řez slitých slov, sloučení volných variant. Znak se sejme, když začíná první slovo řádku (odstavce) aspoň 1,5krát častěji než slovo uvnitř a zbytek slova stojí uvnitř řádků aspoň pětkrát a desetkrát častěji než celé slovo. Kontrola: totéž pravidlo na druhém slově řádku. Slovník se měřil po každé vrstvě.

**Výsledek:** **znak navíc je skutečný; slovník spadne na polovinu až třetinu, podíl slov psaných jednou drží.**

- **Řádek:** znak sejmut u 801 z 3 319 prvních slov (24,1 %), u druhého slova řádku u 2,1 %. `y` 237, `d` 214, `t` 157, `s` 156, `p` 37.
- **Odstavec:** u 324 ze 712 prvních slov (45,5 %). `p` 182, `t` 94, `k` 34, `f` 14.
- **Slovník, prvních 20 000 slov B, varianty sloučené:** 3 342 různých slov a 65 % jednou; bez šumu 3 176 a 64 %; bez znaků navíc 3 058 a 65 %; s opatrným řezem 1 708 a 63 %; s volným 1 317 a 53 %.
- **Jednou ze všech slov textu:** 10,9 % → 5,4 % (opatrný) → 3,5 % (volný).
- **Odhad z A20 nevyšel:** čekalo se 38 až 40 % slov psaných jednou. Řez rozpustí i slova psaná víckrát a kusy po něm dají nová slova psaná jednou.

Pravidlo sejme jen znak před běžným slovem. Řez používá kusy naučené na textu se znaky navíc.

**Soubory:** `scripts/corpus.py`, `data/corpus/tokens.tsv`, `data/corpus/build_run.txt`, `data/corpus/table_run.txt`, `docs/pozorovani/normalizovany_korpus.md`, FAKTA A21, A22

### Bucket korpus: kolik z úbytku jádra po řezu dělá řez?
Návrh RemoteFox (6. 10.): podoba textu, kde je každá jednotka právě jeden bucket začátek, jádro, koncovka, a jen hutný text. Hypotéza teorie kola říká, že pomůcka vydá jeden bucket na jednotku vstupu, a žádná z pěti podob takovou jednotku nemá: psaný text má slitá slova o dvou bucketech, řezy vyrábějí kusy bez jádra. Vrstva `bucket`: převzatý řez na samostatná slova, a kus (slovo bez jádra, které rukopis píše s dalším slovem dohromady ve víc než 50 % z aspoň dvaceti rozpoznatelných míst) se přilepí k další jednotce téhož kusu psaní, na konci řádku a před kresbou dozadu. Hutný text je výběr řádků odstavců bez kresby, ne vrstva. Kontroly: text se známými hranicemi (slova vzorce slitá s podíly rukopisu), plané zásahy (píše rukopis slepenou dvojici někde jako jedno slovo?) a zkouška podoby proti čtyřem textům beze slov. Míra: entropie jednotky a její řetězový rozklad (začátek; jádro při známém začátku; koncovka při známém začátku a jádru), šest podob, B a ruce, prvních 20 000 jednotek. Předpověď před měřením: jádro 4,2 až 4,4 bitu, jednotek bez jádra 17 až 19 %.

**Výsledek:** **šest desetin. Jádro má po řezu na samostatná slova 13 stejně častých voleb místo 25; v bucket korpusu 19. Podoba prošla kontrolami i zkouškou a podobá se psanému textu, ne řezům.**

| podoba, B | jednotka | začátek | jádro | koncovka | bez jádra |
|---|---|---|---|---|---|
| jak je psán | 8,91 | 2,05 | 4,64 (25 voleb) | 2,22 | 16,3 % |
| na samostatná slova | 7,94 | 1,97 | 3,68 (13) | 2,29 | 23,0 % |
| bucket korpus | 8,57 | 2,06 | 4,26 (19) | 2,25 | 14,8 % |

- **Kusů je dvanáct:** `d`, `o`, `l`, `qo`, `r`, `s`, `ol`, `sol`, `sal`, `al`, `y`, `sor`. Text odstavců má 34 730 jednotek (psaný 34 390, po řezu 38 717).
- **Po rukou** zmizí z poklesu jádra 37 % (ruka 1), 59 % (ruka 2), 55 % (ruka 3); jádro bucket korpusu má 22 / 14 / 25 voleb. Hutný text dává totéž (B 27 / 13 / 20).
- **Známé hranice:** 96,8 % pravých jednotek vrácených celých, slité hranice nalezeny ze 78,1 %, zvlášť psané kusy přilepeny v 77,7 %, řez uvnitř slova 0,33 %.
- **Plané zásahy:** z 1 794 slepení přes mezeru je 652 na dvojicích, které rukopis jako jedno slovo nepíše nikdy; dvojici s kusem píše jinde dohromady v 64 %, s kontrolním slovem ve 23 %. `al`, `sal`, `sol`, `sor` se chovají jako slova (17 až 40 %).
- **Zkouška podoby:** 12 měr z 36 pozná rukopis od všech čtyř textů beze slov (očištěný 11, opatrný řez 14), z jedenácti měr očištěného textu drží 9. Podíl slov psaných jednou rukopis od slov losovaných podle dvou znaků neodliší (62,7 proti 64,9 %).

Meze. Práh 50 % (při 60 % má jádro 17 voleb), podmínka „kus nemá jádro“ (bez ní 63 kusů a slepené řádky zvlášť psaných slov) a směr lepení jsou volba. Řez je převzatý i s chybami (`keodaiin` → `keo` + `daiin`). Kus lepený dozadu pravidlo nevidí. Stavbu slova na téhle podobě testovat nejde, protože na ní podoba stojí; testovat jde to, co je mezi buckety. Předpověď jádra vyšla, předpověď jednotek bez jádra ne (14,8 %). Stroje proti podobě: návod pro písaře 29 měr z 36, listy se seznamem slov 16 až 20 (S8 nad zamíchanými slovy vstupu 20, S1 nad zamíchanými 19, S1 18, S5a 16), Naibbe 14, kotouče M7 A 9, kontrola se zamíchanými písmeny 11; medián všech 73 řádků 10, nejméně 3. Reference: vzorek téhož textu 33 až 36, jiná část rukopisu 25, jazyk A 22, ruka 1 20. Bez recenze.

**Soubory:** `scripts/corpus.py` (vrstva `bucket`), `scripts/word_bits.py`, `data/corpus/build_run.txt`, `data/word_bits_run.txt`, `data/extreme/earn_run.txt`, `data/metrics/tables/bucket.tsv`, `docs/pozorovani/bucket_korpus.md`, FAKTA A49

### Sedí některý stroj na některou ze čtyř podob rukopisu? (systém měření)
Všech 68 strojů a šifer (66 strojů a dvě podoby šifry Naibbe), návod pro písaře a čtyři kontroly prošly [jednou cestou měření](docs/distributed/system.md): stroj napíše text (4 až 25 textů na stroj, celkem 822 běhů), text projde stejnými vrstvami jako korpus (znak navíc, řez slitých slov, sloučení variant), změří se 36 měr a porovná s rozsahem jazyka B v tabulce toho korpusu. Rozsahy jsou z půlek rukopisu. Bere se medián stroje přes jeho texty.

Tohle je druhý běh, z 5. 10. První běh ze 4. 10. měl chybu (text stroje se na rozdíl od rukopisu neslučoval ve volných variantách znaků) a jeho výsledek se četl proti stropu 36, který škála nemá; obojí našla nezávislá [recenze](docs/pozorovani/recenze_2026-10-05_b.md). Starý běh je odložený v `data/metrics/machines_unmerged*`.

**Výsledek:** **stejnorodý vzorek rukopisu má 36 měr z 36, jiná část rukopisu 21 až 28, jazyk A 17 až 24. Návod pro písaře (25 až 30) je tak blízko jako jiná část rukopisu, nejlepší šifry (16 až 20) jako jazyk A, typický stroj (10) daleko.**

| kdo | jak je psán | očištěný | opatrně rozdělený | volně rozdělený |
|---|---|---|---|---|
| liché stránky B proti rozsahu B z tabulky (stejnorodý vzorek) | 36 | 36 | 36 | 36 |
| liché stránky B proti rozsahu ze sudých a naopak (mimo vzorek) | 35 / 35 | 34 / 32 | 34 / 33 | 30 / 34 |
| druhá půlka B proti rozsahu z první (jiná část: jiná ruka a oddíl) | 23 | 25 | 26 | 25 |
| první půlka B proti rozsahu z druhé | 26 | 28 | 21 | 21 |
| jazyk A proti rozsahu B | 24 | 23 | 18 | 17 |
| návod pro písaře (3 běhy) | 25 | 25 | 29 | 30 |
| Naibbe s opisem | 20 | 18 | 17 | 16 |
| Naibbe | 19 | 18 | 16 | 17 |
| velký list s přívěskem S5a | 17 | 19 | 14 | 15 |
| list se seznamem slov S1 | 15 | 15 | 15 | 14 |
| kotouče a mřížka S7 | 16 | 15 | 12 | 13 |
| šifry v pořadí řeči M6 A / B / C | 12 / 15 / 14 | 10 / 16 / 15 | 10 / 9 / 11 | 15 / 12 / 13 |
| kotouče po sedmnácti M7 A / B | 10 / 10 | 9 / 10 | 8 / 8 | 6 / 8 |
| řetěz s dorazem O2 / O10 | 10 / 10 | 11 / 10 | 7 / 8 | 9 / 11 |
| mřížka nad slabikami G1 | 9 | 8 | 12 | 11 |
| kontrola: zamíchaná písmena | 9 | 11 | 16 | 17 |
| všech 68 strojů: nejméně / medián / nejvíc | 3 / 10 / 20 | 3 / 10 / 19 | 3 / 10 / 17 | 3 / 11 / 17 |

- **Jak tu škálu číst:** stejnorodý vzorek téhož textu (každá druhá stránka B) má proti rozsahům z tabulky 36 z 36, a mimo vzorek, proti rozsahu jen z ostatních stránek, 30 až 35. Jiná část rukopisu má 21 až 28: půlky B jdou za sebou, první je hlavně ruka 2 a druhá ruka 3, takže to nejsou dva vzorky téhož. Jazyk A proti rozsahu B má 17 až 24. Recenze, která upozornila na strop „kolem 26“, měřila tu druhou věc.
- **Typický stroj:** medián 10 až 11 měr, míň než polovina toho, co má jiná část rukopisu.
- **Nejlepší šifry nad skutečným textem** (Naibbe, S5a): 16 až 20. To je na úrovni jazyka A proti B a o 16 až 20 měr pod vzorkem téhož textu.
- **Návod pro písaře:** 25 až 30, tedy tolik co jiná část rukopisu, a o 6 až 11 měr pod vzorkem téhož textu. Je to model naučený na rukopisu a běžel třikrát.
- **Na čem padají skoro všechny stroje** (z 68, jak je psán): slova psaná jednou 67, `qok` po `-y` 67, `ok` po `-n` 67, `ch` s předponou 67, vzácná slova na začátku řádku 67, koncovka → další jádro 65, vazba přes mezeru 63. Tedy šev ve všech podobách a slova psaná jednou.
- **Návod pro písaře má mimo rozsah** (opatrně rozdělený text): obě míry slov psaných jednou, délku častých slov, návaznost jader, vzácná slova na začátku řádku a obě míry tématu.
- **Zamíchaná písmena** mají proti rozdělenému textu 16 až 17, stejně jako nejlepší šifry.
- **Kotouče po sedmnácti a šifry v pořadí řeči** zůstávají daleko (6 až 10 a 9 až 16).

Počet měr je hrubé číslo: míry nejsou nezávislé (šev se měří čtyřmi způsoby), rozsahy stojí na jediném rozdílu dvou půlek a rozptyl mezi texty jednoho stroje bývá větší než rozdíly mezi stroji. Víc než počet říká seznam měr, které padají. Stroj se řeže kusy naučenými na rukopisu.

**Soubory:** `scripts/metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/machines_*.tsv`, `data/metrics/summary_run.txt`, `docs/system/vysledky_stroju.md`; první běh `data/metrics/machines_unmerged*`

### Krajní podoby textu, souvislý text a jazyky stejnou cestou měření
Námět RemoteFox po zjištění, že mezery jsou nejméně spolehlivá věc v přepisu: přidat krajní podoby textu (rozdělený co nejvíc; mezery vyhozené a nalezené znovu), měřit souvislý text zvlášť, pustit jazyky stejnou cestou jako rukopis (i slepené podle jeho zvyku a zase rozdělené) a udělat srovnání jako funkci dvou zdrojů textu. Podmínka ze čtvrté recenze: podoba textu se do měření dostane, jen když v ní rukopis vyjde jinak než text beze slov (znaky zamíchané uvnitř slov, znaky rozdané přes text, řetěz znaků řádu 1 a 2).

> !! **Po páté recenzi** ([recenze](docs/pozorovani/recenze_2026-10-05_e.md)). Hlavní odpověď stojí a je pevnější: slévání nedělá z jazyka rukopis ani tehdy, když se vždy slijí právě pomocná slova (návaznost zůstane 15 až 50krát nad rukopisem) nebo přímo dvojice s největší návazností (2,5krát nad ním). Slabší, než tu stojí: čísla „klesne na 71 %“ a „řez vrátí 94 %“ dělá hlavně losování při slévání; šest jazyků se švem ho nemá téhož druhu jako rukopis (u čtyř ho nese celé předchozí slovo, ne jeho poslední znak, u dvou slabičné písmo); pásma pravítka pro A a B se překrývají; řetěz znaků řádu 2 není „text beze slov“ (84 % jeho slov jsou skutečná slova B); rozdíl A a B při stejném rozvržení drží pro šev a délku slova, pro další dvě míry ne.

**Výsledek:** **rozdělení „do konce“ ani nalezené mezery korpusem nejsou; slepení nedělá z jazyka rukopis; kotouče a seznamy blíž nejsou; jazyky A a B jsou si tak blízko jako dvě díla v téže řeči.**

- **Rozdělení do konce neprošlo.** Po něm má rukopis 44,8 % různých slov psaných jednou a čtyři texty beze slov 42,5 až 45,5 %; v rozsahu rukopisu jim leží všechny míry slovníku. Zůstává jako vrstva a studie, stroje se proti němu neměřily.
- **Nová podoba „na samostatná slova“ prošla:** dělí jen slovo, které je celé řetízkem slov psaných samostatně aspoň desetkrát (408 takových slov). Slitou dvojici vrátí správně v 74 %.
- **Nalezené mezery neprošly.** Model na 76 jazycích vrátí 83 % hranic, ale jen 48 % nalezených je správně. Jako studie: písařovy mezery nejsou sekání na stejné kusy (rukopis 68 a 85 %, sekaný jazyk 30 a 55 %), ale mezery ve slovech losovaných znak po znaku se najdou stejně dobře (64 a 98 %). Ukazuje to tuhý tvar slova, ne slova jazyka.
- **Které míry kde něco znamenají:** rukopis od všech čtyř textů beze slov odliší 11 / 11 / 14 / 16 / 14 měr z 36 (psaný / očištěný / opatrný / volný / na samostatná slova). Všude: šev uvnitř řádku, `qok` po `-y`, `ok` po `-n`, obliba koncovek, arch → zadní kus. Slova losovaná z řetězu znaků řádu 2 mají v rozsahu rukopisu 19 až 23 měr z 36, tedy tolik co jiná část rukopisu.
- **Souvislý a přerušený text:** při stejné délce se řádky A s kresbou a bez ní liší v 5 mírách z 38; rozdíly A proti B zůstávají i na souvislém textu (šev 0,149 proti 0,246, délka slova 3,76 proti 4,42).
- **Stroje:** všech 822 běhů proti nové podobě (staré podoby se nepočítaly znovu; první text každého ze 73 strojů vyšel přesně jako uložený). Podíl slov psaných jednou v rozsahu rukopisu: 1 / 2 / 1 / 0 / 4 stroje ze 73. Kotouče M7 mají 11 %, list S1 27 až 39 %, rukopis 54 až 66 %. Když se text stroje slepí zvykem rukopisu, překročí podíl rukopisu všech 73 strojů včetně kontroly se zamíchanými písmeny (3 % → 77 %): se slepováním ta míra nerozliší nic.
- **Jazyky** (83 textů, jeden na skupinu): v rozsahu rukopisu 7 měr z 36 jak jsou psané, 4 slepené, 2 slepené a zase rozdělené. Návaznost slov 0,302 → 0,206 → 0,288 bitu; rukopis 0,005 a po opatrném řezu 0,031. Žádný z 83 slepených textů se nedostal do rozsahu rukopisu. Řez jazyku návaznost vrátí (94 %), i když vrátí jen 58 % mezer.
- **Co o jazycích neplatí, jak jsme psaly:** šev v rozsahu rukopisu má 6 textů z 83 (amharština, ge'ez, maltština, sardština, tagalog, velština); úzké rozpětí délky slov 6 z 83; nejnižší návaznost slov má sanskrtský verš, 0,012, ne 0,020.
- **Srovnání dvou zdrojů oběma směry:** A proti B 24 a 25 měr z 36. Pravítko ze šesti dvojic: dvě latinská díla 25 a 23, dvě italská 18 a 20, příbuzné jazyky 13 až 21, nepříbuzné 8 až 12. Nejbližší soused jazyka B mimo rukopis je návod pro písaře (26 a 20); žádný jazyk není blíž než 13.
- **Vyloučení** (pořadí, výplň, klíče) na nové podobě drží; hesla se nepřepočítala.

Meze: jazyky po jednom textu na skupinu (asi 590 textů neměřeno, běh jde obnovit); kontrola podob má dvě semínka; jeden model hledání mezer v jednom nastavení; pravítko má šest dvojic a část měr je vázaná na znaky rukopisu; slepování jazyka podle délky slova je náhražka za zvyk rukopisu; 8 z 822 uložených běhů vyjde novou funkcí jinak a příčina není dohledaná. Recenze neproběhla.

**Soubory:** `scripts/corpus.py` (sloupce pro kusy psaní, vrstvy `pieces` a `standing`), `scripts/metrics.py` (podoby, vzorky, `similar`, režimy `verify`, `languages`, `compare`), `scripts/extreme_corpora.py`, `scripts/found_spaces.py`, `scripts/recheck_exclusions.py`; výstupy `data/extreme/`, `data/found_spaces/`, `data/metrics/`; [dokument](docs/pozorovani/krajni_korpusy.md); [Jak měříme](docs/distributed/system.md); FAKTA A45 až A48, C12 až C15


### Které stroje jsou rukopisu blízko, když se počítají jen míry, které ho odliší od nesmyslu?
Přepočet z 5. 10. ukázal, že slova losovaná znak po znaku z řetězu znaků rukopisu mají v rozsahu jazyka B 19 až 23 měr z 36 (A46): většina měr měří tvar slova, ne text. Stroje se proto seřadily znovu jen podle měr, u kterých do rozsahu B nespadne žádný ze čtyř textů beze slov (znaky zamíchané uvnitř slov, znaky rozdané přes text, řetěz znaků řádu 1 a 2; po dvou semínkách). Takových měr je 9 / 10 / 12 / 14 / 12 podle podoby textu. Míry se vybíraly na rukopisu a na kontrolách; na strojích se nevybíralo nic.

**Výsledek:** **žádný stroj kromě návodu pro písaře nesplní víc než třetinu rozlišujících měr. Dosavadní pořadí strojů bylo z větší části pořadí v napodobení tvaru slova.**

| stroj | podíl rozlišujících měr v rozsahu | psaný | očištěný | opatrný | volný | samostatná slova |
|---|---|---|---|---|---|---|
| rukopis vedený cestou stroje | | 9 z 9 | 10 z 10 | 12 z 12 | 14 z 14 | 9 z 12 |
| návod pro písaře | 69 % | 4 z 9 | 6 z 10 | 11 z 12 | 13 z 14 | 7 z 12 |
| M6 C (slabiky, běžící klíč) | 29 % | 3 | 3,5 | 3 | 4 | 3 |
| kontrola: zamíchaná písmena | 28 % | 1 | 2 | 6 | 6 | 2 |
| M1 (kotouč se třemi kruhy) | 26 % | 1 | 1 | 6 | 5,5 | 2,5 |
| Naibbe opsaná / Naibbe | 19 % / 12 % | 0,5 / 1 | 2 / 0 | 2 / 1 | 3 / 3 | 4 / 2 |
| S5a (list s velkým seznamem) | 14 % | 0 | 2 | 2 | 2 | 2 |
| M7 A (dva kotouče po sedmnácti) | 11 % | 1 | 1 | 1,5 | 1 | 2 |
| S1 (list a mřížka po arších) | 8 % | 0 | 1 | 2 | 1 | 1 |
| řetězy O2, O10 | 4 % | 1 | 0 | 1 | 0 | 0 |
| čtyři texty beze slov | 0 % | 0 | 0 | 0 | 0 | 0 |

- **Šifry nad skutečným textem, které vedly (Naibbe, S5a, S1), jsou teď pod kontrolou se zamíchanými písmeny.** V počtu všech měr měly 14 až 20 z 36; z rozlišujících splní nula až čtyři.
- **Jazyky** (83 textů, jak jsou psané): z devíti rozlišujících měr nula, nejvýš tři.
- **Co stroje nesplní skoro nikdy:** `qok` po `-y`, `ok` po `-n`, koncovka → další jádro, slova psaná jednou na začátku řádku proti vnitřku, obliba koncovek. Návod pro písaře v psaném textu padá na švu a vazbě přes hranici slova, po řezu je splní.
- **Proč vede návod:** je to model naučený na rukopisu, takže jemné vztahy mezi znaky má opsané. Rozlišující míry jsou z velké části právě takové vztahy vázané na znaky rukopisu; stroj, který je nemá v tabulkách, je splnit nemůže. Výsledek tedy neříká „návod je správně“, říká „žádný mechanismus zatím ty vztahy nevyrobil sám“.

Meze: dvě semínka na kontrolu, míra na hraně může přeskočit; šifra se samosrovnáním v téhle tabulce není (měřila se zvlášť); rozlišující míry nejsou nezávislé (tři z nich měří šev).

**Soubory:** `scripts/machines_rerank.py`, `data/machines_rerank_run.txt` (všech 73 strojů)


### Šest jazyků se švem jako rukopis: je to týž jev?
Námět RemoteFox. V jednotném měření má šev v rozsahu jazyka B šest textů z 83: amharština, ge'ez, maltština, sardština, tagalog, velština (C14). Rozbor zblízka: čím u nich šev vzniká a jestli má stejný tvar jako v rukopisu. Rukopis i jazyky stejnými funkcemi; kontroly: zamíchaná slova (šev nejvýš 0,006), druhá díla téhož jazyka, a u slabičného písma přepis do hlásek a obrácený pokus.

**Výsledek:** **číslo je stejné, věc ne. Žádný ze šesti se s rukopisem neshodne ve všech čtyřech vlastnostech švu, v hloubce žádný.**

| | co šev dělá | druhý znak proti prvnímu | bez 50 nejčastějších slov zbude | poslední znak proti celému slovu |
|---|---|---|---|---|
| rukopis B | rozprostřený přes slovník | 11 % | 69 % | 1,38 |
| velština | pár krátkých slůvek (členy, spojky, slova měnící první hlásku): 87 % švu | 102–144 % | 33–45 % | 0,43 |
| maltština | člen se spojovníkem: 60 % švu; z větší části dílo toho, jak čteme slova | 52–71 % | 101 % | 0,61 |
| sardština | ustálené obraty a tvary podle začátku dalšího slova | 78 % | 41 % | 0,59 |
| tagalog | `ng mga`, `ang mga` a zkrácené tvary; spojka `na` ho nedělá | 69 % | 49 % | 0,53 |
| amharština, ge'ez | slabičné písmo: po přepisu do hlásek 0,255 → 0,022 až 0,054 | 57–92 % | 65–96 % | 1,27 a 1,50 |

- **Hloubka je nejostřejší rozdíl.** V jazycích jde za předchozím slovem celé další slovo; druhý znak říká skoro tolik co první. V rukopisu nese šev první znak a druhý jen 11 % (0,027 bitu proti 0,11 až 0,32). Šev rukopisu je mělký: jeden znak z každé strany.
- **V rukopisu je šev rozprostřený,** v jazycích ho nese pár slov. Bez padesáti nejčastějších slov zbude v rukopisu 69 %, ve velštině, sardštině a tagalogu třetina až polovina.
- **Slabičné písmo:** šev i úzké rozpětí délky slov amharštiny a ge'ezu po přepisu do hlásek zmizí (rozpětí 1,51 → 2,52 až 3,03). Obráceně: 70 textů latinkou přepsaných tak, že slabika je jeden znak, dostane šev 0,567 (medián; z 0,074), tedy nad rozsah rukopisu u 66 ze 70, a rozpětí délky pod něj u 65. Obojí v rozsahu zároveň nemá žádný. Rukopis s 25 znaky a 1,89 bitu na znak slabičnému písmu neodpovídá (to má stovky znaků a 3,7 až 3,9 bitu).
- **„V rozsahu rukopisu“ je vratké:** druhá díla týchž jazyků vyjdou mimo na obě strany (0,192 až 0,332).
- **Šestice není rukopisu blíž než jazyky bez švu:** 5 až 12 měr z 36, nejbližší text bez švu má 13.
- **Návaznost slov** mají všech šest 19 až 61krát nad horní mezí rukopisu a žádný ji slepením neztrácí snáz než ostatní jazyky.
- **Směr:** obecný test, který jde použít i na jazyky, rukopis nerozhodne (začátek dalšího slova +6,3 %, konec předchozího +2,8 %; se znakem navíc obráceně). Dřívější „mění se začátek“ stojí na dělení slova, které na jazyky použít nejde.

Meze: jeden text na jazyk (plus pět druhých děl); tři ze šesti jsou bible; výběr velšských a maltských slov je ze znalosti jazyka, sardské a tagalské sady až po pohledu na dvojice; úvaha, že v rukopisu nese šev vícznakový kus na kraji slova, není změřená. Recenze neproběhla.

**Soubory:** `scripts/seam_languages.py`, `data/seam_languages_run.txt`, [dokument](docs/pozorovani/sev_v_jazycich.md), FAKTA C16 až C18


### Drží čtyři vyloučení šifer i po rozdělení slitých slov?
Čtyři třídy z tabulky ve [Vlastnostech šifry](SIFRA_2026-10-13.md#co-je-jako-sifra-vyloucene) (přeskládání slov a sloupců, výplň, hesla ve zkratce, klíč po stránkách nebo arších) byly vyloučené na textu, jak je psán. Staré skripty se beze změny pustily na opatrně a volně rozděleném textu a pro srovnání na psaném. Že opravdu četly rozdělený text, je vidět na počtech slov (podoba B 27 786 a 28 975 místo 23 188).

**Výsledek:** **přeskládání a výplň drží; hesla drží slabě a jen mezi plnými slovy; klíč po arších drží s výhradou.**

| třída | jak je psán | opatrně | volně | kontrola |
|---|---|---|---|---|
| přeskládání: vazba vedle sebe / pod sebou (tisíciny bitu) | 178 / 20 | 372 / 40 | 435 / 39 | latina po sloupcích 8 / 166 |
| přeskládání: slovo nad → slovo pod (bity) | do 0,003 | do 0,008 | do 0,006 | texty po sloupcích nejméně 0,068 |
| výplň: skoro jisté znaky | 9,6 % | 9,6 % | 9,6 % | jazyky 0 až 3 % |
| hesla: návaznost jader, rukopis B | 0,003 | 0,011 | 0,012 | šifra rozříznutá stejně nejméně 0,084 a 0,106 |
| hesla: totéž bez odříznutých kusů | | 0,003 | | šifra medián 0,040, nejméně 0,005 |
| klíč: přesunuto koncovek, ruce 1 / 2 / 3 | 0 / 0 / 0 | 2 / 5 / 2 | 2 / 5 / 3 | zamíchané sady přesunou 1 až 3 |
| klíč: zisk párování | 0 | do 0,041 | do 0,104 | zasazené pootočení 3,4 až 5,2 |

- **Hesla:** na celém rozděleném textu test nemá sílu. I šifra, jejíž slova se před zápisem zamíchala, dá po řezu návaznost jader 0,065 (opatrně) a 0,138 (volně), protože řez dělá z jednoho slova dvojici sousedních jader. Mezi plnými slovy vychází totéž co před řezem.
- **Klíč po arších:** vyměňují se `al`, `am`, `ar`, `ol`, `or`, `aiin`, tedy koncovky s téměř stejným profilem, které řez zároveň odřezává jako samostatná slova. U volného řezu je to u rukou 2 a 3 nad zamíchanými sadami (+4,7 a +7,9 odchylky), zisk je ale nejvýš třicetina toho, co dá zasazený klíč. [Recenze](docs/pozorovani/recenze_2026-10-05_a.md): ta nula míchá řádky, kdežto strany obliby jsou celé stránky. Proti náhodným půlkám z celých stránek drží jen ruka 2; u ruky 3 vyjde stejně vysoko 2 % půlek (asi +3,4 místo +7,9) a u stránek bez kreseb 1 % (asi +3,8 místo +10,7). Nejspíš jde o oblibu kusů; kontrola, která by prohodila jen dvě podobné koncovky, chybí.
- **Stránky bez kreseb, ruka 3:** po řezu +10,7 a +8,5 odchylky, přesouvá se `al` ↔ `am`.
- **Přeskládání:** polovinu nárůstu vazby u sousedů dělá řez sám; bez odříznutých kusů je křivka stejná jako na psaném textu. Svislá vazba vzrostla z 20 na 40 tisícin bitu; nula tam nedrží místo slova v řádku a zvlášť se to nerozebíralo.

Původní měření E7 a podíl skoro jistých znaků neměly skript a změřily se znovu; stará čísla E7 se přesně nezopakovala (138 / 23 / 10 místo 146 / 45 / 33). Kontroly na latině a srovnávacích textech jsou převzaté. Žádný ze starých skriptů neukládá mezipaměť a žádný sledovaný soubor se nezměnil. Nezávislou recenzí neprošlo.

**Soubory:** `scripts/recheck_exclusions.py`, `data/recheck/`, `docs/pozorovani/vylouceni_po_rezu.md`, FAKTA E7, E8, E15, A10, H17

### Koncovky, které si po řezu mění strany obliby: obliba, nebo malý klíč?
Dotažení jediné nové věci z přeměřených vyloučení. Po rozdělení slitých slov si mezi dvěma stranami obliby archu vymění místa dvě až pět podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`). Klíč předpovídá, že přejmenovaná koncovka převezme společnost té druhé; obliba, že si každá drží svou a mění se jen počty. Měří se, jak dobře koncovka sedí do společnosti své a cizí (místo v řádku, poslední znak slova před ní, první znak slova za ní). Dvě kontroly: text se zasazenou oblibou bez přejmenování a text se zasazeným klíčem na 5 až 100 % stránek jedné strany.

**Výsledek:** **obliba slov, ne malý klíč; a ne vedlejší účinek délky řádku.**

- **Proč se výměna objeví až po řezu:** řez udělá z koncovek celá slova (u ruky 3 stojí `al` samo v 17 % případů před řezem a ve 39 % po něm) a profily koncovek přes jádra splynou (shoda `al` s `am` 0,962 → 0,993). Staré párování pak rozhoduje na třetím desetinném místě.
- **Starý zisk párování** (ruka 3, stránky bez kreseb, opatrný řez): rukopis 0,062; zasazená obliba kusů bez přejmenování 0,055 ± 0,018; zasazený klíč `al` ↔ `am` bez obliby 0,005 ± 0,008. Stará míra tedy reaguje na oblibu a malý klíč nevidí.
- **Společnost, `al`/`am` u ruky 3:** rukopis −1,99 bitu na slovo, zasazená obliba −2,00 ± 0,06 (+0,2 odchylky); zasazený klíč na celé straně +72 odchylek. **Oprava po recenzi:** „vidět je od jedné stránky z dvanácti“ neplatí. Síla byla měřená proti nule bez klíče; když se zasazený text měří stejně jako rukopis, je klíč vidět až od třetiny stránek jedné strany (1 z 12 +0,3 odchylky, 4 z 12 +6,2, celá strana +31,8) a u ruky 2 od poloviny. Stejně `ar`/`am`, `al`/`ar`, `ol`/`or`. Platí v psaném textu i po obou řezech.
- **Ruka 2:** výměna je jen mezi lázněmi a herbářem; uvnitř oddílu zmizí. **Ruka 1:** nad náhodou nic, test má malou sílu.
- **Nerozhodnuto:** `aiin`/`ain` (skoro stejná společnost, test nemá sílu) a arch H2 ruky 3 (34 slov).
- **Délka řádku to nedělá** (podezření z hlavní relace, vyvráceno): strany se délkou řádku neliší (12,54 proti 12,44 slova), podíl `am` po arších nejde za podílem posledních slov (+0,39 / −0,31 / −0,53) a u ruky 3 výměna zůstane i bez posledních slov řádku. U ruky 2 výměna koncovek na `a` bez posledních slov zmizí, ale rozdíl je v tom, čím řádek končí (na `am` končí 6,0 % řádků v lázních a 21,7 % jinde), ne kolik konců je.
- **Kolik textu by mohlo mít `al`/`am` prohozené, aniž to uvidíme:** nejvýš 6,2 % u ruky 3, 5,9 % u ruky 2, 16,6 % u ruky 1.

Nezávislá recenze téhle práce neproběhla.

**Soubory:** `scripts/ending_swap.py`, `data/ending_swap_run.txt`, [dokument](docs/pozorovani/koncovky_strany_obliby.md), FAKTA H17, A34


### Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku?
Otázka RemoteFox a požadavek z [Provedení](SIFRA_2026-10-13.md#provedeni): pravidla nikdo nehlídal, musí z postupu padat sama. Zkoušená šifra: řádek tabulky pro další slovo určuje poslední znak právě napsaného slova, který je vidět na stránce, a každý řádek písma začíná z klidové polohy. Jedenáct strojů nad deseti texty z různých jazyků, 20 000 slov, měřeno [jednou cestou měření](docs/distributed/system.md) (36 měr, čtyři korpusy). Stroje si z rukopisu berou zásobu tvarů podle četnosti, začátky možné před daným tělem slova a časté poslední znaky; žádnou tabulku „co po čem“. Kontroly: zásoba tvarů bez stavu, postup bez návratu do klidu, zamíchaný vstup.

**Výsledek:** **šev z postupu padá sám, pořadí řeči ne. Nesedí žádná varianta, nejlepší je nad dosavadními šiframi po řezu.**

| stroj | měr z 36 (psaný / očištěný / opatrně / volně) | šev (bity) | přes konec řádku (mbit) | různých slov | z nich jednou | návaznost slov |
|---|---|---|---|---|---|---|
| rukopis B | | 0,245 | 5 | 1 807 | 65 % | 0,005 |
| zásoba tvarů bez stavu | 12 / 14 / 14 / 16 | 0,021 | 19 | 923 | 35 % | 1,12 |
| kotouč celých slov podle posledního znaku | 16 / 16 / 16 / 16 | 0,012 | 9 | 854 | 24 % | 0,38 |
| začátek slova podle posledního znaku (P1) | 15 / 14 / 18 / 21 | 0,355 | 31 | 1 471 | 41 % | 1,19 |
| totéž bez návratu do klidu | 14 / 13 / 17 / 19 | 0,356 | 337 | 1 417 | 40 % | 1,25 |
| P1 a řádek psaný na přeskáčku a slévání krátkých slov (P4) | 19 / 16 / 21 / 23 | 0,336 | 5 | 1 934 | 52 % | 0,036 |
| řetěz s dorazem O2 (dřívější) | 10 / 10 / 9 / 10 | | | | | |
| list se seznamem slov S1 | 18 / 18 / 17 / 15 | | | | | |
| návod pro písaře | 25 / 25 / 29 / 30 | | | | | |

- **Co z postupu padá samo:** šev uvnitř řádku (0,02 → 0,35 bitu), nula přes konec řádku díky návratu do klidu (bez něj 337 milibitů), to, že poslední znak předpoví začátek dalšího slova líp než celé slovo, a růst slovníku.
- **Šev je věc začátku slova:** kotouč, který podle posledního znaku otáčí celá slova, šev nedá (0,012). Vznikne, jen když stav mění samotný začátek slova. Sedí to s D19.
- **Co nepadá:** pořadí řeči (návaznost slov 1,19 bitu; psaní řádku na přeskáčku ji stáhne na 0,036, pořád pětkrát nad rozsahem rukopisu), podíl slov psaných jednou (nejvýš 52 % proti 65 %), obliba koncovek po arších (36 milibitů proti 169), slovo ob jedno, a okraj řádku (první slovo má u stroje začátek méně často než vnitřek, v rukopisu častěji).
- **Proč dřív padaly O2 a O10:** kruhy po sedmnácti dají malý slovník a krátká slova, a řetěz, který otáčí oba kruhy o polohu napsaného slova, srovná četnosti naplocho (deset nejčastějších slov 5,7 % proti 23 %). Četnosti jader to nebyly.
- **Čtení zpět:** 100 % písmen vstupu (se sléváním 97 až 99 %); poškozený znak stojí 1,06 jednotky. Čtyři kroky na slovo se seznamem slabik a tabulkou 12 × 6.

Meze: velikost švu jde naladit a není to nález; počet měr dělá z velké části zásoba tvarů (bez postupu 12 až 16), postup přidává 2 až 7; psaní na přeskáčku se neměřilo proti testům přeskládání; deset textů, jedno semeno; návrh se vybíral na dvou textech podle švu a slovníku. Nezávislou recenzí neprošlo.

**Soubory:** `scripts/machines_selfsync.py`, `data/machines_selfsync_run.txt`, `docs/pozorovani/stroj_samosrovnani.md`

### Dá stroj se samosrovnáním začátek řádku, oblibu archu a slova psaná jednou jako vedlejší účinek? (druhé kolo)
Deset variant nejlepšího stroje prvního kola (P4), stejných deset textů, měřeno proti tabulkám z 5. 10. Začátek řádku: klidová poloha jako běžný řádek tabulky (P5), nebo řádek, který nabízí začátek každému tělu slova (P6). Arch a slova jednou: tři zápisy téže jednotky, mezi nimiž vybírá list seznamu na arch (P7, P12), oblíbený zápis, který se pomalu mění (P8), nebo občasný jiný zápis (P10, P13). Předpovědi zapsané před měřením; šest nevyšlo.

**Výsledek:** **obliba archu z postupu padá, ale nejde dohromady s četnostmi slov. Okraje řádku a slova psaná jednou nepadají.**

| stroj | měr z 36 (psaný / očištěný / opatrně / volně) | první slovo řádku se začátkem (uvnitř) | obliba koncovek (mbit) | z různých slov jednou | čtyři jádra | slova vázaná na úsek |
|---|---|---|---|---|---|---|
| rukopis B | kus mimo vzorek 21 až 28 | 88 % (59 %) | 169 | 65,8 % | 54 % | 1,10 |
| P4, základ | 19 / 16 / 21 / 23 | 54 % (63 %) | 36 | 52,5 % | 40 % | 1,25 |
| P5, klid jako běžný řádek tabulky | 19 / 15 / 21 / 23 | 70 % (62 %) | 36 | 52,1 % | 40 % | 1,25 |
| P6, klid nabízí začátek každému tělu | 19 / 15 / 21 / 23 | 100 % (62 %) | 35 | 52,7 % | 40 % | 1,24 |
| P7, tři zápisy, list na arch | 10 / 9 / 16 / 16 | 55 % (61 %) | 176 | 56,9 % | 25 % | 1,38 |
| P8, oblíbený zápis se pomalu mění | 13 / 12 / 17 / 15 | 56 % (61 %) | 78 | 50,3 % | 25 % | 1,20 |
| P10, občas jiný zápis | 12 / 10 / 18 / 17 | 54 % (61 %) | 30 | 54,5 % | 26 % | 1,25 |

- **Obliba archu:** list seznamu na arch ji dá přesně (176 milibitů proti 169, v rozsahu ve všech deseti textech a čtyřech korpusech) a s ní i to, že se slovo vrací ob jedno (2,53 proti 2,47), což v prvním kole neměla žádná varianta.
- **Cena:** každá varianta s víc zápisy ztratí časté tvary. Čtyři nejčastější jádra spadnou ze 40 na 25 až 30 % (rukopis 54 %), deset nejčastějších slov z 15 na 8 až 10 %, počet měr z 19 na 10 až 14. Platí to pro obě zkoušené stavby zápisů. Zásoba tvarů má jednu „hlavu“; kdo ji rozdá na tři, přijde o ni.
- **Slova psaná jednou:** víc zápisů podíl skoro nezvedne (nejvýš 56,9 % proti 65,8 %). Stejně často užívané zápisy vyrábějí nová běžná slova, ne vzácná. S listem na arch přitom vzroste téma (slova vázaná na úsek 1,25 → 1,38).
- **Začátek řádku:** klid jako běžný řádek tabulky dá směr, ne velikost (70 % proti 62 % uvnitř; rukopis 88 % proti 59 %). Sto procent dá jen řádek tabulky postavený právě tak, a to už není vedlejší účinek.
- **Co na okrajích řádku nepadá:** druhé slovo řádku má začátků stejně jako slovo uvnitř (rukopis míň), slovo psané jednou nestojí častěji na začátku řádku (poměr 0,8 až 1,2 proti 2,4) a na konci řádku stroj nedělá nic (`m` na konci posledního slova ve 2,5 % proti 18,6 % v rukopisu).
- **Pořadí řeči** se v tomhle kole neřešilo; zbývá 0,033 až 0,038 bitu proti 0,005.

Počet zápisů, délka archu a četnost změn jsou zvolené jednou; dva zápisy nebo list lišící se jen u části jednotek by stály míň a daly oblibu slabší, rovnováha se nehledala. Deset textů, jedno semeno. Nezávislou recenzí neprošlo.

**Soubory:** `scripts/machines_selfsync.py`, `data/machines_selfsync_run2.txt`, `docs/pozorovani/stroj_samosrovnani.md`

### Je třída slova krok na kole, jehož poloha na stránce není?
Námět RemoteFox (6. 10.): brát text jako šifru, která návaznost slov schovává z konstrukce; „písař si na začátku řádku vymyslí znak a od něj šifruje dál“. Nejjednodušší takový stroj je kolo otáčené od naposledy napsaného písmene k dalšímu: zapisuje se krok, polohu drží kolo a na stránce není. Kroky textu jsou po dvojicích skoro nezávislé, takže takovou šifru nevidí žádná dosavadní míra pořadí (dvojice na vzdálenost, třídy, útok se skrytými písmeny, klíče čtené z viditelného stavu); je to díra v úvaze kodéra, která počítala jen se stavem viditelným na stránce. Schovat nejde jedno: dva kroky za sebou řeknou o poloze víc než jeden, takže proud kroků má informaci druhého řádu, H(třída | jedna před) − H(třída | dvě před), větší než řetěz prvního řádu se stejnými dvojicemi. Měřeno na šesti proudech tříd slova uvnitř řádků bez prvního a posledního slova (koncovka, sloučené koncovky, jádro, začátek, poslední znak, první znak), v pěti podobách textu a u rukou 1, 2 a 3. Dvě nuly: řetězy prvního řádu s přechody a délkami řádků proudu samého (co ukáže odhad, když nic druhého řádu není) a tytéž řádky se slovy v náhodném pořadí (co dá složení řádku bez pořadí). Kontrola: latinský text na kole o tolika místech, kolik má proud tříd, kroky zapsané do řádků rukopisu, každý řádek z náhodného místa; 0, 30 a 60 % míst nahrazeno náhodnou třídou. Předpověď před měřením: kolo dá přebytek několika desetin bitu, text bez kola nulu.

**Výsledek:** **padlo spolehlivě pro kolo nad jedním rysem slova; kolo s víc než asi polovinou náhodných míst a kolo nad libovolnými třídami celých slov test nevidí.** Přebytek nad řetězy prvního řádu má rukopis v 90 měřeních (šest proudů, pět podob, tři ruce) +0,003 až +0,052 bitu, ale tytéž řádky se slovy v náhodném pořadí dají +0,003 až +0,040: v textu, jak je psán, se obojí liší nejvýš o 0,008 bitu, v očištěném nejvýš o 0,015 (koncovka u ruky 1: +0,052 proti +0,037), průměrem o 0,002. Přebytek tedy dělá složení řádku (barva řádku, ozvěna), ne pořadí. Zasazené kolo dá u čtyř proudů s 12 až 16 třídami +0,19 až +0,40 bitu nad řetězy (22 až 48 odchylek; koncovka +0,36 / +0,39 / +0,40 u rukou 1 / 2 / 3) a u dvou proudů se 7 a 9 třídami +0,03 až +0,09 (8 až 24). Když se jeho řádky přeházejí, zbude mu nejvýš +0,028: proti vlastním přeházeným řádkům má tedy +0,18 až +0,39 a +0,03 až +0,09, kdežto rukopis nejvýš +0,015. Se 30 % náhodných míst má kolo nad řetězy +0,02 až +0,07 (3,2 až 8,7 odchylky) u větších proudů a +0,007 až +0,020 (1,7 až 5,6) u menších, se 60 % nejvýš +0,035. Po řezu slitých slov má rukopis proti přeházeným řádkům průměrem o 0,008 (opatrný řez) a 0,010 bitu (volný) víc, nejvýš o 0,023; to dělá řez, po kterém stojí odříznutý kus před svým slovem. Předpověď vyšla v podobě „bez kola“. První běh (`data/hidden_wheel_run_first.txt`) měřil zasazené kolo jen proti řetězům, ne proti přeházeným řádkům, na kterých závěr stojí; čísla jsou z druhého běhu.

**Soubory:** `scripts/hidden_wheel.py`, `data/hidden_wheel_run.txt`, `data/hidden_wheel_run_first.txt`, FAKTA F22

### Mají časté tvary slov vlastní sousedy nad šev, a je to věc slova, nebo jeho tvaru?
Zadání RemoteFox (6. 10.): brát text jako šifru. V dekódovatelné šifře z tabulky (každý tvar slova je vždy totéž písmeno, nebo vždy nula) musí za častým tvarem, který stojí za písmeno, chodit slova těch písmen, která za tím písmenem chodí: jeho sousedé se liší od sousedů celého textu o to, co jedno písmeno říká o dalším, ať je tabulka jakákoli, a aby to bylo vidět, není potřeba nic luštit. Dosavadní míra návaznosti (zisk modelu na odloženém textu) z takové vazby vrací zlomek. Nová míra: pro 150 nejčastějších tvarů a slovo o 1, 2 a 3 místa dál v řádku G = 2 · Σ N · ln(N / E), kde E je průměr nuly; vazba je přebytek G nad nulou v tisícinách bitu na výskyt. Nula prohazuje slova jen mezi místy se stejným klíčem, uvnitř odstavce nebo stránky. Čtyři klíče: první a poslední znak (šev); první znak, koncovka a poslední znak; začátek, první znak jádra, koncovka a poslední znak; a k tomu počet `e`. Vazbu z libovolné tabulky tvar slova nezajímá, takže přežije každý klíč, dokud je co prohazovat; vazba z pravidla o tvarech sousedních slov zmizí, jakmile nula tvar drží. Kontrola: latinský text písmeno na slovo zapsaný tvary a četnostmi rukopisu (`scripts/table_cipher_bench.py`), bez nul a s polovinou nulových slov. Pět podob textu, ruce 1, 2, 3 a 2 s 3, podruhé jen mezi plnými slovy (bez slov o jednom a dvou znacích).

**Výsledek:** **slabé. Míra vazbu nad šev ukazuje ve všech podobách textu a u všech rukou, ale z velké části ji dělají slova z okrajů řádku; kolik z ní je pořadí, říká až [pokus s vnitřními slovy](#je-poradi-slov-v-radku-necim-vic-nez-svem). První verze zápisu tvrdila dvakrát víc, než čísla unesou.**

- **Kolik.** Časté tvary říkají o dalším slově nad šev 21 až 47 tisícin bitu na výskyt (3,5 až 18,7 odchylky ve dvaceti měřeních), mezi plnými slovy 13 až 28 (2,2 až 7,3). O dvě místa dál je to −4 až 26, o tři 1 až 15. Zasazená tabulka bez nul dá 84 (20,5 odchylky), s polovinou nul 20,5 (4,8).
- **Které dvojice** (ruce 2 a 3, jak je psán): `qokain chckhy` 36krát proti čekaným 18,3, `or ain` 64 proti 44,7 (obráceně 3), `ol cheey` 20 proti 9,0, `qokal chedy` 36 proti 24,2, `chedy qokeey` 34 proti 24,0, `dain chey` 27 proti 18,4, kdežto `dain chedy` 21 proti 31,9.
- **Co nula nedrží.** První a poslední slovo řádku mají vlastní druhy slov (znak navíc na začátku, `-am` na konci) a nula je rozhází po odstavci; dvojice s nimi pak vypadají jako vazba. Prozradil to vysoký znak (vazba se 178 odchylkami: první řádek odstavce plný `p`) a první běh vazby podle vzdálenosti, kde ruce 1 vazba se vzdáleností rostla (13 → 70 tisícin bitu). Mezi vnitřními slovy řádku, proti týmž řádkům přeházeným, zbývá u souseda u ruky 1 18,1 tisíciny bitu na pár (2,0 odchylky), u ruky 2 29,8 (3,1) a u ruky 3 7,6 (0,7). Je to past, kterou má projekt dávno zapsanou: nula musí držet, co už je známé.
- **Jemnější nuly neřeknou, jestli vazbu nese tvar, nebo slovo.** Pod nulou švu má rukopis (ruce 2 a 3, uvnitř stránky) 67,1 tisíciny bitu; když nula drží i koncovku 14,3; rám slova 6,8; a k tomu počet `e` 6,6. První verze zápisu z toho vyvodila, že vazbu ze tří čtvrtin až devíti desetin dělá tvar sousedních slov. Neplyne to. Tabulka slepá k tvaru se pod týmiž nulami zmenší taky: v šesti rozdáních bez nul ze 124 až 145 na 21 až 29, se čtvrtinou nul z 62 až 80 na 4 až 12, s polovinou z 26 až 45 na 1 až 7. Jemná nula prohazuje jen 11 % míst, takže vazbu „odebere“ čemukoli. Kolik zbude, kolísá: tabulkám bez nul 17 až 20 %, se čtvrtinou nul 6,5 až 17,5 %, s polovinou 3 až 21,5 %, rukopisu 9,8 %. Při takovém rozptylu z jednoho čísla rukopisu neplyne nic ani jedním směrem. Správná kontrola je v [dalším zápisu](#nese-vazbu-sousednich-slov-nektery-kus-slova).

Co z měření zůstává, je velikost. Pod nulou švu má rukopis polovinu toho, co tabulka bez nulových slov, a tolik co tabulka se čtvrtinou nul (62 až 80); tabulku s polovinou nul převyšuje (26 až 45). Pod jemnou nulou má čtvrtinu toho, co tabulka bez nul, a leží v rozsahu tabulek se čtvrtinou i s polovinou nul, jenže ta nula nerozliší nic. To srovnání navíc u rukopisu zahrnuje okraje řádku a u tabulky ne. Proti tabulce s nulami tedy nerozhoduje a proti tabulce bez nul platí až čísla z vnitřních slov. Meze: 150 tvarů pokrývá dvě třetiny slov; první verze jemných nul nedržela poslední znak u slov bez koncovky (opraveno, čísla jsou po opravě); jedno rozdání tabulky říká málo, proto je jich na konci výpisu patnáct; všechna rozdávají stejným postupem (nejčastější tvary dostane písmeno, kterému nejvíc chybí), rovnoměrnější rozdání zkoušené není, a podíl nulových slov může cíl přestřelit až o četnost jednoho tvaru (nejvýš 3,9 %). Po [šesté recenzi](docs/pozorovani/recenze_2026-10-06_c.md).

**Soubory:** `scripts/type_neighbours.py`, `scripts/table_cipher_bench.py`, `data/type_neighbours_run.txt`, FAKTA F23

### Nese vazbu sousedních slov některý kus slova?
Pracovní představa RemoteFox ([Hypotézy, Kdo to psal](HYPOTHESES_2026-10-29.md#considerations-outside-measurement)): hloupá rozvláčná šifra, kde zprávu nese malý kus slova a zbytek si písař volí. Dosavadní testy četly proud jedné části slova a hledaly v něm pořadí. Tady jiná cesta. Když kus slova nese písmeno, jsou slova se stejným kusem homofony, a když se sloučí, vazba na další slovo se nezmenší, ale zvětší, protože ji přestane ředit volba zbytku. Když kus nenese nic, sloučením se vazba jen ztrácí. Nula je pořád stejná (celá slova prohozená mezi místy se stejným prvním a posledním znakem uvnitř stránky), slovo se nahrazuje kusem až po ní. Měří se vazba 150 nejčastějších hodnot kusu na kus dalšího slova a její podíl na vazbě celých slov. Tři tvary (rám slova s počtem `e`, rám, koncovka s krajními znaky) a dvanáct kusů (začátek, jádro, koncovka, jejich dvojice, jádro bez `e`, počet `e`, vysoký znak, vysoký znak s počtem `e`, délka, druhý znak). Kontroly: tabulka slepá k tvaru (písmeno na slovo, tvary rozdané náhodně) a tabulka rozdaná přes ten kus (písmeno nese kus, celé slovo se losuje mezi slovy s tím kusem), bez nul, se čtvrtinou a s polovinou nulových slov. Předpověď před měřením: u nosiče podíl nad jedna, jinde pod jedna.

**Výsledek:** **slabé až po dopočtu, který si vyžádala recenze. U rukou 2 a 3 se žádný z dvanácti rozhodnutelných kusů a tvarů nechová jako nosič, který má nejvýš čtvrtinu nulových slov. S polovinou nul a v řádcích ruky 1 pokus nerozhodne; nejtěsnější je právě ten nosič, který dává největší smysl, slovo bez začátku.**

- **Tvary** (ruce 2 a 3, jak je psán): vazba celých slov 66,5 tisíciny bitu, po sloučení do rámu s počtem `e` 46,8, do rámu 44,5, do koncovky 33,9, tedy 0,70 / 0,67 / 0,51. Ruka 1: 32,5 → 27,4 / 21,6 / 14,3. Po opatrném řezu 71,6 → 59,4 / 54,9 / 47,1, v podobě na samostatná slova 70,2 → 62,5 / 56,8 / 45,5.
- **Kde tvar písmeno nese, vazba roste.** Tabulka přes rám: bez nul 123 až 124 → 200 až 204 na rámu, se čtvrtinou nul 63 až 91 → 95 až 133, s polovinou 27 až 53 → 55 až 69. Tabulka přes koncovku: 125 až 127 → 239 až 243, 76 → 130 až 154, 16 až 22 → 53 až 65. Podíl 1,3 až 3,4 ve všech dvanácti rozdáních.
- **Tabulka slepá k tvaru** ztrácí rychleji než rukopis: 0,66 až 0,80 / 0,44 až 0,59 / 0,23 až 0,33. Rukopis si na hrubých tvarech drží víc: polovina jeho vazby je už mezi koncovkami s krajními znaky.
- **Kusy, rukopis:** podíl vazby kusu na vazbě celých slov (ruce 2 a 3 / ruka 1 / opatrný řez): jádro 0,43 / 0,44 / 0,32; koncovka 0,23 / 0,16 / 0,21; začátek s jádrem 0,65 / 0,62 / 0,50; jádro s koncovkou 0,74 / 0,95 / 0,79; začátek s koncovkou 0,43 / 0,25 / 0,57; jádro bez `e` 0,43 / 0,72 / 0,35; vysoký znak s počtem `e` 0,33 / 0,28 / 0,23; délka 0,09 / 0,05 / 0,08; druhý znak 0,21 / 0,24 / 0,29. Čísla ruky 1 kolísají běh od běhu (jádro vyšlo jednou 0,55 a jednou 0,44). Mezi kusy se podíly srovnávat nedají: 150 nejčastějších hodnot pokryje u koncovky všechna slova, u jádra s koncovkou 77 % a u celých slov 66 %. Srovnává se rukopis s nosičem u téhož kusu.
- **Kusy, nosič v řádcích rukou 2 a 3 se čtvrtinou nul:** podíl nad jedna u všech devíti (jádro 3,33; koncovka 2,28; začátek s jádrem 1,63; jádro s koncovkou 1,46; začátek s koncovkou 2,28; jádro bez `e` 4,31; vysoký znak s počtem `e` 4,24; délka 1,15; druhý znak 1,49). Proti tomu rukopis 0,09 až 0,74.
- **S polovinou nul a v řádcích ruky 1 se podíl rozsype.** Vazba celých slov nosiče je tam sama u nuly, takže podíl vychází od 0,6 po desítky a někde záporně (jádro bez `e` v řádcích ruky 1 s polovinou nul 0,66; délka v řádcích rukou 2 a 3 s polovinou nul 0,63). V tisícinách bitu má rukopis na kusech zhruba tolik co nosič s polovinou nul: jádro 28,5 proti 32,9, začátek s jádrem 42,8 proti 42,0, jádro s koncovkou 48,7 proti 51,5 (ruce 2 a 3).
- **Nejtěsnější místo je jádro s koncovkou u ruky 1:** rukopis 0,95, nosič v jejích řádcích 1,07 se čtvrtinou a 1,21 s polovinou nul, každý z jediného rozdání. To nerozhoduje nic. A je to nosič, který dává největší smysl: slovo bez začátku nese obsah a začátek dělá šev nebo písař. Rozhodnout to má [lamač puštěný na slova bez začátku](#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo).
- **Tři kusy pokus nerozhodne.** Začátek slova je skoro celý dán prvním znakem, který nula drží (podíl 0,00; kontrola 0,84). Počet `e` (4 hodnoty) a vysoký znak (3 hodnoty) mají moc málo hodnot na to, aby se na ně dala rozdat abeceda, a kontrola nevyšla. Nosič každého kusu je z jediného rozdání tabulky; u tvarů je rozdání dvanáct.

Vedlejší nález: vysoký znak říká o vysokém znaku dalšího slova 11,4 tisíciny bitu se 178 odchylkami (ruka 1: 43 odchylek, opatrný řez 152). Pořadí to není: první řádek odstavce je plný `p` a nula ho rozhází po stránce. Tatáž slabina nuly (nedrží řádek ani místo v řádku) zvedá všechna čísla rukopisu v tomhle pokusu a kontrolám nepřidává nic; podíly rukopisu u tvarů jsou tedy spíš nadsazené. Předpověď vyšla v podobě „žádný nosič“ jen pro nosič s málo nulami u rukou 2 a 3. První verze zápisu psala „padlo pro dvanáct kusů“; [šestá recenze](docs/pozorovani/recenze_2026-10-06_c.md) si vyžádala nosiče spočítané v řádcích ruky 1 a s polovinou nul a ty závěr zúžily. Slovo bez začátku u ruky 1 potom rozhodl [lamač](#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo) puštěný přímo na ně: nic (F29). A při jakémkoli pořadí slov v řádku nenese písmeno koncovka, začátek ani druhý znak, u žádné ruky ([skladba řádku](#ma-radek-skladbu-jakou-by-nechal-text-prehazeny-uvnitr-radku), F28).

**Soubory:** `scripts/shape_or_word.py`, `data/shape_or_word_run.txt`, FAKTA F24

### Je pořadí slov v řádku něčím víc než švem?
Námět RemoteFox (6. 10.): střed kola na f57v vypadá jako návod k přeskládání, „banda postav, co na sebe ukazuje, a kolem nich řetězce: prohazuj řetězce“. Přeházení slov v řádku projekt odložil 30. 9. ([zápis](#prehazena-slova-uvnitr-radku), E7): soused má třikrát silnější vazbu než slovo o dvě dál, jako v jazycích, kdežto text s přeházenými řádky má křivku plochou. Vazbu sousedů ale v rukopisu dělá hlavně šev, a šev může vznikat až při psaní, po jakémkoli přeházení. Se švem odečteným je otázka otevřená: řádek, jehož slova někdo přeházel, si nechá to, z čeho je složený, ale pořadí v něm nenese nic; text v pořadí řeči má vazbu, která se vzdáleností padá; pevné prohazování (po dvou, po čtyřech, trasou přes mřížku) nechá vrchol na vzdálenosti, kam sousedy otevřeného textu odsune. Míra: vazba 150 nejčastějších tvarů na slovo o 1 až 6 míst dál v řádku, na jeden pár, nad nulou, která drží šev uvnitř odstavce. Berou se jen vnitřní slova řádku, první a poslední ne. Pořadí je to, oč je vazba ve skutečném pořadí větší než v týchž řádcích s vnitřními slovy přeházenými (deset přeházení; u řádků, na kterých závěr stojí, znovu s padesáti). Podruhé totéž nad nulou, která drží rám slova a počet `e`: co přidává slovo samo nad svůj tvar. Potřetí vazba podél celého odstavce do vzdálenosti 24, pro přeskládání, které řádek nectí. Kontroly: latinský a italský text slovo za slovo v řádcích rukopisu; zasazená tabulka (latina, písmeno na slovo) v pořadí s 0, 30, 50 a 70 % nulových slov, prohozená po dvou (2 1 4 3) a po čtyřech (3 4 1 2), vsazená zvlášť do řádků ruky 1 a ruky 3, a psaná trasou přes mřížku 4 × 17 a 17 × 4 (řada sedmnácti čtyřikrát). Pět podob textu, ruce 2 a 3 dohromady a ruka 1; v textu, jak je psán, i ruce 2 a 3 zvlášť.

**Výsledek:** **nad šev nese pořadí vnitřních slov řádku málo a u každé ruky něco jiného; pevné přeskládání do vzdálenosti 24 slov v textu není; volné přeházení slov v řádku vyloučit nejde a stará námitka proti němu (E7) neplatí.**

| text, vnitřní slova řádku | vazba na vzdálenost 1 / 2 / 3, tisíciny bitu na pár | totéž s řádky přeházenými | rozdíl v odchylkách |
|---|---|---|---|
| latina, slova | 37,9 / 14,0 / 6,1 | 3,3 / 3,1 / 1,4 | 10,9 / 3,4 / 1,0 |
| italština, slova | 80,3 / 18,2 / 8,3 | 2,8 / 5,8 / 1,5 | 31,4 / 2,7 / 2,8 |
| tabulka bez nul | 75,6 / 16,1 / −0,4 | −0,3 / −1,8 / −1,0 | 11,7 / 2,4 / 0,1 |
| tabulka, 30 % nul | 47,6 / 9,8 / 0,8 | 1,9 / 2,3 / 4,6 | 8,6 / 1,4 / −1,0 |
| tabulka, 50 % nul | 18,7 / −7,8 / −3,3 | 3,6 / 1,8 / 3,8 | 2,1 / −2,1 / −1,0 |
| tabulka, 70 % nul | 10,1 / 1,8 / −9,7 | −7,0 / −3,4 / −0,9 | 3,1 / 0,9 / −1,3 |
| tabulka bez nul, prohozená po dvou | 11,6 / 19,1 / 27,7 | 3,8 / 3,4 / 3,0 | 0,9 / 3,5 / 2,5 |
| tabulka bez nul, prohozená po čtyřech | 19,8 / 7,3 / −1,8 | 0,2 / −0,3 / 2,3 | 3,8 / 1,2 / −0,5 |
| **ruce 2 a 3, jak je psán** | 20,8 / 15,7 / 4,1 | 0,8 / 3,1 / 7,9 | 5,3 / 1,9 / −0,4 |
| **ruka 2** | 29,8 / 33,8 / 5,5 | 3,1 / 7,7 / 14,3 | 3,1 / 2,7 / −1,0 |
| **ruka 3** | 7,6 / 10,2 / 2,9 | 2,2 / 2,1 / 5,6 | 0,7 / 0,9 / −0,2 |
| tabulka v řádcích ruky 3, bez nul | 38,8 / 14,2 / 11,8 | 0,8 / −3,4 / 2,4 | 6,9 / 1,5 / 0,7 |
| tabulka v řádcích ruky 3, 30 % nul | 20,6 / −3,6 / 2,7 | −3,0 / −4,0 / 0,0 | 3,1 / 0,0 / 0,4 |
| tabulka v řádcích ruky 3, 50 % nul | 17,3 / −4,4 / 10,7 | 6,2 / 4,1 / 3,9 | 2,8 / −0,9 / 1,2 |
| **ruka 1** | 18,1 / 2,6 / −0,9 | 1,5 / 10,7 / 1,4 | 2,0 / −0,8 / −0,2 |
| tabulka v řádcích ruky 1, bez nul | 27,7 / 9,2 / −1,2 | 2,4 / 4,7 / 5,0 | 5,6 / 0,5 / −0,6 |
| tabulka v řádcích ruky 1, 30 % nul | 7,2 / 5,2 / −6,5 | 7,5 / 6,0 / 11,8 | −0,1 / −0,1 / −1,3 |

- **Ruka 3: pořadí je pod rozlišením testu** (7,6 tisíciny bitu, 0,7 odchylky; dál taky nic). Tabulku bez nul v jejích řádcích to vylučuje (38,8; 6,9 odchylky). Se 30 a 50 % nul dá tabulka 20,6 a 17,3 (kolem 3 odchylek), tam je rozdíl proti rukopisu slabý.
- **Ruka 2: stejně u souseda i o slovo dál** (29,8 a 33,8; 3,1 a 2,7 odchylky), na vzdálenost 3 nic. Jazyk ani tabulka takhle nevypadají, tam vazba o slovo dál spadne na třetinu až pětinu. Je to opakování typu `chedy qokain chedy` (F6), ne pořadí řeči.
- **Ruka 1: asi 20 tisícin bitu jen u souseda,** ve všech pěti podobách textu (18,1 až 23,4; 2,0 až 3,6 odchylky). Jsou to dvě třetiny až čtyři pětiny toho, co dá v jejích řádcích tabulka bez nul (27,7; 5,6 odchylky), a tabulku se 30 % nul tam test nevidí vůbec. O ruce 1 tahle míra nerozhodne.
- **Nad svůj tvar slovo pořadím nepřidává nic jistého:** ruce 2 a 3 4,8 tisíciny bitu (1,5 odchylky), ruka 1 5,9 (1,1); tabulka bez nul 17,3 (12,0), se 30 % nul 11,5 (4,7), s 50 % nul 7,2 (1,8). Po opatrném řezu mají ruce 2 a 3 7,7 (3,0): kus odříznutý před svým slovem.
- **Po řezu slitých slov pořadí u souseda přibude** (ruce 2 a 3: 32,2 po opatrném a 37,4 po volném řezu; 6,2 a 9,1 odchylky). Z části to dělá řez sám (C13).
- **Pevné přeskládání přes mřížku v proudu slov není.** Podél odstavce má rukopis na vzdálenostech 2 až 24 nejvýš 16,4 tisíciny bitu (šest textů). Tabulka psaná trasou 4 × 17 má vrchol 72,8 na vzdálenosti 4 (se 30 % nul 42,6), trasou 17 × 4 vrchol 45,8 na vzdálenosti 17 (24,2). Prohazování po dvou by bylo vidět o dvě a o tři slova dál (3,5 a 2,5 odchylky; se 30 % nul 3,6 a 3,7), po čtyřech slaběji u souseda (3,8); tady je síla malá.

**Dopočet s padesáti přeházeními** (poslední blok výpisu). Vyžádala ho [šestá recenze](docs/pozorovani/recenze_2026-10-06_c.md), protože odchylka z deseti přeházení je hrubý odhad. Řádky, na kterých závěr stojí, znovu:

| text, vnitřní slova řádku | vazba na vzdálenost 1 / 2 / 3, tisíciny bitu na pár | totéž s řádky přeházenými (průměr z padesáti) | rozdíl v odchylkách |
|---|---|---|---|
| **ruce 2 a 3, jak je psán** | 21,8 / 17,0 / 6,7 | 3,2 / 1,5 / 4,2 | 3,7 / 2,9 / 0,4 |
| **ruka 2** | 29,4 / 31,7 / 9,3 | 2,9 / 7,0 / 9,5 | 3,6 / 2,5 / 0,0 |
| **ruka 3** | 8,7 / 7,0 / −0,5 | 1,4 / 4,5 / 2,4 | 0,9 / 0,2 / −0,3 |
| tabulka v řádcích ruky 3, bez nul | 41,8 / 14,8 / 7,5 | 0,7 / 2,6 / 5,1 | 5,1 / 1,2 / 0,2 |
| tabulka v řádcích ruky 3, 30 % nul | 20,2 / 13,7 / 13,7 | 6,3 / 4,7 / 1,8 | 2,1 / 0,8 / 1,0 |
| **ruka 1** | 20,7 / 6,6 / 5,2 | 6,0 / 6,3 / 7,1 | 2,2 / 0,0 / −0,2 |
| tabulka v řádcích ruky 1, bez nul | 23,8 / 1,3 / −3,9 | −0,8 / 0,4 / 3,6 | 3,9 / 0,1 / −0,7 |

Žádný závěr se nezměnil. Ruka 3 zůstává pod rozlišením testu (0,9 odchylky) a tabulka bez nul je v jejích řádcích vidět (5,1). Tabulka se 30 % nul je tam ale sama na hraně (2,1), takže proti ní test u ruky 3 neříká nic. Ruka 2 má dál stejnou vazbu u souseda i o slovo dál (3,6 a 2,5 odchylky). Ruka 1 má 2,2 odchylky jen u souseda, tabulka bez nul v jejích řádcích 3,9. S horní tabulkou čísla nesedí na desetinu: nula švu se losuje, takže vazba téhož textu vyjde v každém běhu o jednu až čtyři tisíciny bitu jinak, a tabulky jsou nová rozdání.

Co z toho plyne. E7 („pořadí slov v řádku není přeházené“) stálo na vrcholu u sousedů, který dělá šev. Bez švu je u rukou 2 a 3 vazba o slovo dál skoro stejná jako u souseda (15,7 proti 20,8) a u ruky 3 se skutečné pořadí od přeházeného neliší. Volné přeházení slov v řádku tedy vyloučené není. Stejná čísla ale dá i postup, který slova řádku losuje bez paměti, a tenhle pokus mezi nimi nerozhodne. Šifra, která píše jednotku na slovo v pořadí řeči, by se u ruky 3 schovala už s třetinou nulových slov. Pro čtení středu kola jako návodu k přeskládání: prohazování po čtveřicích ani trasa přes 17 poloh a 4 čtvrtiny v proudu slov nejsou; zbývá přeházení uvnitř řádku bez pevného vzoru, nebo se vzorem, který se mění řádek od řádku. K tomu patří starší měření: místo v řádku o vnitřních slovech neříká skoro nic (6 až 23 tisícin bitu, A26), řádek tedy není seřazený podle žádného rysu slova.

První běh (`data/tie_by_distance_run_first.txt`) měřil všechna slova řádku jen proti nule: ruce 1 vazba se vzdáleností rostla (13 → 70 tisícin bitu), protože na velkou vzdálenost zbývají páry z prvního a posledního slova řádku, a ta mají vlastní druhy slov. Meze: deset přeházení dává jen hrubý odhad rozptylu (tabulka se 70 % nul vyšla 3,1 odchylky jen proto, že její přeházené řádky daly −7,0), proto dopočet s padesáti; ostatní řádky horní tabulky zůstaly u deseti; vzdálenosti 5 a 6 jsou nespolehlivé (málo párů, jen dlouhé řádky); síla po rukou je malá; přeházení řádku, které by řídil znak na jeho začátku, test nevidí. Prošlo [šestou recenzí](docs/pozorovani/recenze_2026-10-06_c.md).

**Soubory:** `scripts/tie_by_distance.py`, `data/tie_by_distance_run.txt`, `data/tie_by_distance_run_first.txt`, FAKTA F25, F26

### Má řádek skladbu, jakou by nechal text přeházený uvnitř řádku?
Námět RemoteFox (6. 10.): střed kola jako „prohazuj řetězce“. Po [měření pořadí](#je-poradi-slov-v-radku-necim-vic-nez-svem) zůstalo otevřené volné přeházení slov uvnitř řádku, a pořadí o něm z definice neřekne nic. Řádek si ale nechá, z čeho je složený, ať jeho slova stojí jakkoli. Jazyk tam nechává vyvážení: devět písmen za sebou drží samohlásky a souhlásky rovnoměrněji než devět písmen vylosovaných, `q` chodí s `u`, a počet některé směsi tříd na řádek proto kolísá míň než náhodou. Míra se na pořadí vůbec nedívá. Každému vnitřnímu slovu řádku dá třídu (slovo samo, nebo jeho kus: dvanáct kusů z pokusu [o nosiči](#nese-vazbu-sousednich-slov-nektery-kus-slova)), spočítá třídy po řádcích a vezme kovarianci počtů přes řádky nad kovariancí téhož textu se slovy prohozenými mezi vnitřními místy stránky, v měřítku průměrných počtů. Nejmenší vlastní číslo je nejvyváženější směs tříd, jaká v textu je (−1 by byla směs, jejíž počet na řádek se nemění). Největší je směs, která chodí pohromadě, tedy barva řádku. Odchylky jsou proti týmž číslům zamíchaných textů. Druhá nula prohazuje jen slova se stejným počtem znaků, protože řádek se píše do okraje a dlouhá slova nechají místo méně slovům. Kontroly: latinský text písmeno na slovo tabulkou přes tvary rukopisu (bez nul, s 25 a 50 % nul); tentýž text přečtený svým klíčem (třídy jsou písmena); tabulka přes kus slova; latina slovo za slovo; a **obarvená tabulka**, kde si písař mezi tvary téhož písmene vybírá ten, který má koncovku, jakou má na tom místě rukopis. Rukopis má barvu řádku (sousedé sdílejí koncovku), obyčejná zasazená tabulka ne, a barva položená přes písmena může jejich vyvážení rozmazat. Text, jak je psán, a vyčištěný; ruce 2 a 3 dohromady a každá zvlášť. Předpověď před měřením: v rukopisu nic. A úvaha, že tabulka přes stovky tvarů bude pod rozlišením míry.

**Výsledek:** **kus slova s málo třídami (koncovka, začátek, druhý znak) písmeno nenese při žádném pořadí slov v řádku, u žádné ruky (malé vyvážení druhého znaku u rukou 2 a 3 dělají známé řetězy slov). O tabulce přes celá slova míra nerozhodne: barva řádku její vyvážení rozmaže na úroveň, jakou má rukopis.**

Nejmenší vlastní číslo (odchylky od zamíchaného), nula prohazuje mezi vnitřními místy stránky. V každé buňce řádky rukou 2 a 3 / ruky 1 / ruky 2 / ruky 3.

| třídy | zasazená tabulka | rukopis, jak je psán |
|---|---|---|
| koncovka (14 až 16 tříd) | −0,688 (−34,9) / −0,616 (−22,4) / −0,670 (−22,3) / −0,691 (−27,5) | −0,172 (−2,0) / −0,168 (0,4) / −0,230 (−1,9) / −0,165 (1,1) |
| začátek (7) | −0,424 (−17,3) / −0,430 (−14,1) / −0,463 (−13,6) / −0,462 (−15,3) | −0,095 (−0,7) / −0,092 (0,7) / −0,146 (−1,5) / −0,074 (1,2) |
| druhý znak (14 až 20) | −0,686 (−38,6) / −0,612 (−23,1) / −0,694 (−27,4) / −0,685 (−22,3) | −0,199 (−4,6) / −0,200 (−1,1) / −0,265 (−3,7) / −0,195 (−0,8) |
| jádro (36 až 88) | −0,613 (−26,5) / −0,543 (−20,6) / −0,566 (−17,4) / −0,570 (−14,4) | −0,314 (−1,5) / −0,315 (−0,4) / −0,340 (−1,4) / −0,332 (0,6) |
| jádro s koncovkou (56 až 113) | −0,580 (−24,8) / −0,473 (−10,0) / −0,566 (−13,7) / −0,512 (−7,8) | −0,400 (−2,6) / −0,371 (−0,5) / −0,419 (−3,2) / −0,431 (−1,6) |
| celá slova (64 až 136) | −0,512 (−13,3) / −0,418 (−3,6) / −0,543 (−13,1) / −0,486 (−4,4) | −0,432 (−2,8) / −0,397 (0,0) / −0,462 (−3,0) / −0,475 (−2,6) |
| celá slova, obarvená tabulka | −0,459 (−3,7) / −0,418 (−3,3) / −0,505 (−1,4) / −0,479 (−1,2) | |

- **Kus s málo třídami.** Koncovek, začátků a druhých znaků je míň než písmen nebo zhruba tolik, takže tvar pro písmeno není z čeho vybírat a barva řádku vyvážení rozmazat nemůže. Nosič by nechal −0,42 až −0,69 (14 až 39 odchylek), rukopis má −0,07 až −0,27 (od −4,6 do +1,2). U koncovek je to naopak: největší vlastní číslo rukopisu je 0,38 až 0,57 (5 až 21 odchylek), řádky jsou koncovkami obarvené, ne vyvážené. Platí to i pro ruku 1, kde pokus o nosiči (F24) nerozhodl, a nezávisí to na pořadí slov v řádku.
- **Druhý znak u rukou 2 a 3** má −0,199 (4,6 odchylky), u ruky 2 −0,265 (3,7); pod nulou, která hlídá délku slov, 5,6 a 5,3 odchylky. Je to třetina toho, co by nechal nosič, ale nula to není. Směs je u ruky 2 `o` na druhém místě (slova na `qo-`) proti `e` a `ckh` (`chedy`, `chey`, `chckhy`) a ty dvě třídy chodí spolu: je to táž dvojice jako u celých slov níž, řetězy typu `chedy qokain chedy`, ne vyvážení písmen (rozebráno mimo skript).
- **Celá slova.** Obyčejná tabulka nechá u rukou 2 a 3 −0,512 (13,3 odchylky), i s polovinou nulových slov (−0,506; 13,1), protože nejčastější tvary nesou velký díl svého písmene. Rukopis má −0,432 (2,8). Obarvená tabulka ale dá −0,459 (3,7) a se čtvrtinou nul −0,456 (3,9), tedy tolik co rukopis. U ruky 1 a ruky 3 je slabá už obyčejná tabulka (3,6 a 4,4).
- **Nejvyváženější směs slov v rukopisu** je u rukou 2 a 3 `ain` a `qokain` proti `s` a `chckhy`; pod nulou, která hlídá délku, `qokain` proti `chckhy`, `chey`, `y`, `chedy` (−0,466; 6,0 odchylky). Jsou to dvě známé věci: slovo psané s mezerou (`s ain` vedle `sain`) a řetězy typu `chedy qokain chedy` (F6). Dvě třídy, které chodí spolu, dají vyváženou směs stejně jako dvě, které se střídají.
- **Délka slova je vyvážená** (−0,172; 5,3 odchylky u rukou 2 a 3): řádek se píše do okraje. Míra tedy vidí vyvážení, které v rukopisu opravdu je.
- **Jazyk psaný po slovech** nechá vyvážení taky (latina slovo za slovo −0,541; 18,3 odchylky).
- **Přečtená svým klíčem** dá zasazená tabulka −0,60 až −0,77 (21 až 42 odchylek). Vyvážení v ní je, jen přes obarvené tvary bez klíče není vidět.

Co z toho plyne. Čtení „písmeno nese kus slova a slova řádku jsou přeházená“ padá pro koncovku, začátek a druhý znak u všech rukou. Čtení „písmeno nese celé slovo podle tabulky a slova řádku jsou přeházená“ zůstává otevřené: tabulka, která by seděla na rukopis, musí barvu řádku dělat výběrem mezi tvary téhož písmene, a taková se téhle míře schová. Totéž platí pro kusy s mnoha třídami (jádro, jádro s koncovkou), kde je z čeho vybírat.

Meze. Kontroly kusů jsou bez nulových slov a každá kontrola je jedno rozdání. Obarvená kontrola kopíruje koncovku rukopisu místo od místa, tedy nejsilnější barvu, jakou jde udělat; slabší barva by rozmazala míň. Sto zamíchání. Podoby textu po řezu slitých slov se nepoužívají: kusy jednoho slova zůstávají v jednom řádku, což je vyvážení z konstrukce (ruce 2 a 3 po opatrném řezu −0,681; 27 odchylek, poslední řádek výpisu). Pokus s odstavcem jako jednotkou (libovolné pořadí slov uvnitř odstavce) neměl sílu ani u kontroly přečtené klíčem, protože odstavce se moc liší velikostí; není uložený. První běh neměl obarvenou kontrolu a obyčejnou tabulku četl jako sílu testu; teprve obarvená ukázala, že pro celá slova míra nerozhoduje. Nula, která drží koncovku každého místa (aby barva zůstala a zmizelo jen vyvážení písmen), obarvenou tabulku od rukopisu taky neodliší; zkoušeno mimo skript. Předpověď „v rukopisu nic“ vyšla. Úvaha, že tabulka přes stovky tvarů bude pod rozlišením, nevyšla: obyčejná je vidět na 13 odchylek, rozmaže ji až barva. Prošlo [sedmou recenzí](docs/pozorovani/recenze_2026-10-06_d.md): dva vážnější nálezy druhá čtenářka vyvrátila (obojí v zápisu stálo), dvě drobnosti opravené.

**Soubory:** `scripts/line_composition.py`, `data/line_composition_run.txt`, FAKTA F28

## 12. Lamače a přímé útoky

### Grafové párování jader se slovy jazyka
Kalibrace na vlastním generátoru se známou odpovědí.

**Výsledek:** **slabé.** Metoda nefunguje ani na kalibraci (0 z 50 správně).

**Soubory:** `scripts/core_matching.py`, FAKTA K

### Záměna znaků jader za souhlásky
Luštění jader po znacích. Kalibrace: záměna vrácena na 100 %.

**Výsledek:** **slabé.** Zamíchaný text se „čte“ stejně dobře (platných skeletů 68–84 % u skutečného i zamíchaného) a každý jazyk dá stejně věrohodné čtení.

**Soubory:** `scripts/core_cipher.py`, FAKTA K

### Přímý pokus o rozluštění podle severoitalské hypotézy
Slovo = jádro bez samohlásek + třída koncovky, proti slovníkům osmi jazyků.

**Výsledek:** **slabé.** Nasycení: skutečný text i zamíchaný se rozluští na „platná slova“ v 86–93 %.

**Soubory:** `scripts/word_solver.py`, `docs/log.md`, FAKTA K

### Útok na „písmeno na slovo“
Model, který zná přechody písmen jazyka a hádá, které slovo je které písmeno. Kalibrace: simulovaná šifra z italštiny (+0,28).

**Výsledek:** **slabé.** Voynich B nejvýš +0,07. Platí jen bez výplně: s 30–50 % prázdných slov je útok slepý, i ve verzi s nulovými stavy. „Silně oslabena“ staženo; šifru s pevným klíčem vyloučily až shluky častých slov.

**Soubory:** `scripts/letter_hmm.py`, `scripts/null_hmm.py`, FAKTA L, N6

### Útok na „slabika na slovo“
Totéž se 150 nejčastějšími slabikami.

**Výsledek:** **slabé.** Metoda nemá sílu: simulace i Voynich +0,02 až +0,07.

**Soubory:** `scripts/syllable_hmm.py`, FAKTA L

### Útok na „část slova = písmeno“
Každá část slova je znak šifry, mezery nic neznamenají. Kontrola: generátor bez obsahu.

**Výsledek:** **platí.** Voynich +0,13 až +0,19, generátor +0,14 až +0,17, simulovaná šifra +0,035 až +0,044. Vazby částí jsou stavba slova, stopa písmen žádná. První běh byl neplatný (model vydělával na rytmu stavby slova).

**Soubory:** `scripts/parts_hmm.py`, `data/parts_hmm.tsv`, FAKTA L

### Vazba sousedních částí slova proti písmenům jazyků
Při pevném typu dvojice, srovnáno s písmeny 44 jazykových skupin.

**Výsledek:** **slabé.** B 0,36 / 0,05 / 0,035 bitu na vzdálenost 1/2/3; písmena 0,28–0,93 / 0,09–0,33. Nerovností se čtení vyloučit nedá.

**Soubory:** `docs/log.md`, FAKTA L

### Lamač přísné záměny proti 463 textům
Nápad RemoteFox: střídat písmena, dokud to nezní jako jazyk. Kontrola: každý text pod náhodnou záměnou.

**Výsledek:** **platí** jen pro přísnou záměnu 1:1 se slovními mezerami. Lamač rozlomí každý text (nejhůř 96,5 % písmen, i z náhodného startu), Voynich pod žádným (nejníž 3,77–3,88; jiná kniha téhož jazyka 2,8–3,7). Latina s [volnými tvary](#2-volne-varianty-dva-tvary-jedno-pismeno) a ligaturami dá 3,4–5,9, takže takové písmo vyloučené není.

**Soubory:** `scripts/substitution_solver.py`, `data/substitution_solver.tsv`, `tests/test_night.py`, FAKTA L, N12

### Lamač ve čtyřech rozkladech textu na znaky
Co když je písmenem jiná jednotka. Proti 74 jazykovým skupinám.

**Výsledek:** **platí** (žádný zásah). Nejmenší odstup 0,41–0,68 při sloučených volných tvarech.

**Soubory:** `scripts/solver_tokens.py`

### Lamač s více znaky na písmeno, i bez mezer
Klíč je libovolná funkce znak → písmeno. Kontrola: [text návodu](docs/gramatika/navod_pisare.md) bez obsahu.

**Výsledek:** **slabé.** Skóre nic neříká: stejně vyjde zamíchaný Voynich i text bez obsahu a tři starty se liší víc (3,16–3,83) než tyto rozdíly. Na jiné knize téhož jazyka obnoví latinu na 99,8 %, hebrejštinu na 41 %.

**Soubory:** `scripts/homophone_solver.py`, `scripts/read_samples_nospace.py`, FAKTA L

### Útok přes jména rostlin
Hledá se klíč, pod kterým na co nejvíc stránkách některé slovo vyjde jako jméno nakreslené rostliny. Kontrola: rostliny rozdané stránkám náhodně.

**Výsledek:** **slabé.** Žádný klíč nečte líp než kontrola (latina 7,79 proti 8,82). Test by jméno našel, jen kdyby stálo asi na polovině stránek.

**Soubory:** `scripts/crib_plants.py`, `data/plants/identifications.tsv`, `docs/reserse/plant_identifications.md`

### Stačil by zodiak jako záchytný bod?
Odhad velikosti cribu na kruhovém textu zodiaku.

**Výsledek:** **otevřené** (odloženo). 966 slov na 12 stránkách, 567 typů, 441 jednorázových; crib je nejspíš podurčený a šifra, na kterou mířil, mezitím padla jinak.

**Soubory:** `docs/log.md`, FAKTA I8

### Najde lamač v rukopisu tabulku „písmeno na slovo“?
Zadání RemoteFox (6. 10.): brát text jako šifru a zkusit ji dekódovat. Nejprostší šifra, která pořadí řeči schová před mírami projektu, je tabulka: každý tvar slova je vždy totéž písmeno, nebo vždy nula, a písař si mezi tvary jednoho písmene volí. Adresát ji čte tabulkou, takže tabulku jde hledat. Klíč dává každému tvaru, který stojí aspoň čtyřikrát, písmeno, nebo z něj dělá nulu. Skóre klíče je věrohodnost přečtených písmen podle trojic písmen z jiných textů téhož jazyka, plus cena tabulky a podílu nul. Hledá se žíháním, tvar po tvaru, od teploty 40 k 0,2. Na začátku je každý tvar nerozhodnutý (stojí v řadě jako písmeno, které nikdo nezná); první dvě pětiny času smí být tvar písmeno nebo nerozhodnutý, potom i nula. Hledání se pouští několikrát od začátku, pokaždé na minutu (pětkrát na zkoušce, třikrát na rukopisu), a bere se klíč s nejlepším skóre; u každého startu se píše, jak velký díl textu čte stejně jako ten nejlepší. Zisk je skóre nejlepšího klíče nad klíčem, který nečte nic, v natech. Kontrola: latinský text zapsaný tabulkou rozdanou přes tvary rukopisu do řádků rukou 2 a 3, ruky 1 a ruky 3, bez nul a s 15, 30, 45 a 60 % nulových slov. Nula pro rukopis: lamač se přizpůsobí čemukoli, co v textu je, i švu, takže se rukopis srovnává sám se sebou se slovy prohozenými uvnitř stránky mezi místy se stejným prvním a posledním znakem (dvě semínka) a se stejným rámem slova (jedno). Tři ruce, tři jazyky (latina, italština, němčina), text, jak je psán. Předpověď před měřením: po nočním měření pořadí (F25) nic.

**Výsledek:** **nenašel nic. Zisk na skutečném textu se od zisků na zamíchaném neliší (z dvanácti případů je jednou těsně nad všemi třemi a čtyřikrát pod všemi třemi) a starty hledání se na klíči neshodnou. Zasazenou tabulku přitom lamač najde až se 45 % nulových slov v řádcích ruky 1, ruky 2 a rukou 2 a 3 dohromady a se 30 % v řádcích ruky 3.**

Zasazená tabulka: podíl nalezeného klíče a zisk (v závorce zisk pravého klíče).

| řádky | bez nul | 15 % nul | 30 % nul | 45 % nul | 60 % nul |
|---|---|---|---|---|---|
| ruce 2 a 3 | 96,0 %, 7 329 (7 224) | 96,4 %, 6 503 (6 314) | 96,2 %, 5 044 (4 802) | 95,5 %, 3 681 (3 372) | 66,0 %, 1 236 (2 216) |
| ruka 1 | 91,6 %, 2 696 (2 451) | 92,4 %, 2 310 (2 090) | 92,1 %, 1 847 (1 601) | 88,8 %, 1 542 (1 223) | 64,3 %, 837 (668) |
| ruka 2 | 95,5 %, 3 378 (3 299) | 96,1 %, 2 835 (2 739) | 95,8 %, 2 263 (2 156) | 94,8 %, 1 807 (1 675) | 62,7 %, 658 (1 103) |
| ruka 3 | 91,7 %, 2 997 (2 703) | 91,5 %, 2 430 (2 092) | 88,7 %, 1 973 (1 545) | 58,0 %, 1 052 (1 033) | 48,5 %, 930 (783) |

Kde lamač tabulku najde, čtou ostatní čtyři starty stejně jako nejlepší 73 až 99 % textu; kde ji nenajde, 46 až 64 %.

Rukopis: zisk na skutečném textu / na zamíchaném se švem (dvě semínka) / na zamíchaném s rámem.

| | latina | italština | němčina |
|---|---|---|---|
| ruka 1 | 589 / 637, 636 / 640 | 653 / 647, 678 / 639 | 637 / 653, 631 / 679 |
| ruka 2 | 398 / 194, 137 / 532 | 220 / 288, 236 / 129 | 306 / 528, 573 / 529 |
| ruka 3 | 675 / 714, 689 / 695 | 641 / 780, 606 / 749 | 747 / 762, 788 / 747 |
| ruce 2 a 3 dohromady | 184 / 557, 867 / 948 | 415 / 353, 324 / 137 | 1 011 / 1 012, 992 / 744 |

- **U tří rukou zvlášť má skutečný text zisk 220 až 747, zamíchaný 129 až 788.** Nad všemi třemi svými zamíchanými verzemi neleží skutečný text ani v jednom z devíti případů, a z 27 zamíchaných zisků je 19 vyšších než zisk skutečného textu vedle nich. U rukou 2 a 3 dohromady je to 184 až 1 011 proti 137 až 1 012; s italštinou tam skutečný text leží nad všemi třemi zamíchanými, o 62 natů (415 proti 353), a zasazená tabulka by v těch řádcích dala 3 681 až 7 329. Samo o sobě je „ani jednou z devíti“ slabé: se třemi zamíchanými verzemi na případ by to náhodou vyšlo v 7,5 % pokusů, a devět případů sdílí text i postup, takže nezávislých je míň. Váhu nese srovnání se zasazenou tabulkou a to, že se starty neshodnou.
- **Starty se neshodnou.** Další dva starty čtou stejně jako nejlepší 44 až 69 % skutečného textu a 37 až 68 % zamíchaného; u zasazené tabulky, kterou lamač našel, je to 73 až 99 %. Shoda kolem poloviny je hlavně shoda na tom, která slova škrtnout.
- **Zisk 589 až 788 u rukou 1 a 3 je cena škrtání, ne čtení.** Klíč pro rukopis dělá z 55 až 73 % slov nuly (pro zamíchaný text z 49 až 75 %) a stejný zisk má v textu bez pořadí. Kde zisk pravého klíče zasazené tabulky klesne na tuhle úroveň (60 % nul: 668 a 783 u rukou 1 a 3), dosah lamače končí.
- **Zasazená tabulka** dá v řádcích ruky 1 1 542 až 2 696 (do 45 % nul) a v řádcích ruky 3 1 973 až 2 997 (do 30 % nul), tedy 2,4 až 4,7krát víc než rukopis.
- **Ruka 1**, u které nerozhodlo měření pořadí (F25) ani zkouška tabulky se stavem (I36), tu má odpověď: 589 / 653 / 637 proti 631 až 679 na zamíchaném.
- **Čtení z rukopisu nejsou text** (`?ti?e?ti ?a?a?aa ?sa??? me???…`); ze zasazené tabulky lamač čte `am?cumind uit?uiu stisamicorum…` (správně `amicumind uitquiiu stisamicorum`).

**První běh a co na něm bylo špatně** (`data/table_solver_bench_first.txt`, `data/table_solver_run_first.txt`). Jeden start na pět minut, teplota od 1,5. Tabulku se 30 % nul našel jen v řádcích ruky 3 (46,9 % klíče u rukou 2 a 3), u ruky 1 nezvládl už 15 % nul (47,9 %), a první zápis z toho udělal mez metody. Byla to chyba hledání. Při teplotě 1,5 jsou časté tvary od prvního průchodu zamrzlé a třetina až dvě třetiny startů skončí u klíče, který nečte nic (zisk pod nulou, žádný tvar správně); ukázalo se to, až když stejná úloha vyšla jednou na 98 % a jednou na 0 %. Rukopis dopadl v prvním běhu stejně jako teď (skutečný text −393 až 262, zamíchaný −591 až 339), jen bez síly, kterou zápis tvrdil. Ještě dřív padly dvě jiné podoby: měkká verze (EM nad skrytým Markovovým modelem s kanálem nul, stavěná agentem), jejíž věrohodnost pravdu nepozná (z náhodného startu vystoupala nad věrohodnost pravého klíče se čtvrtinou klíče správně), a tvrdé hledání, které smí škrtat od začátku a skončí se dvěma třetinami textu škrtnutými.

Meze. Lamač hledá jednu tabulku na ruku; tabulku, která se mění po arších nebo po oddílech, by nenašel. Hledá písmeno na slovo; dvojice písmen na slovo ani slabiky nehledá. Tři jazyky; čeština, okcitánština a kastilština neběžely. Nad 45 % nulových slov (u ruky 3 nad 30 %) nevidí nic. Zisky na rukou 2 a 3 dohromady kolísají běh od běhu o stovky natů (184 až 1 012), takže rozdíl 62 natů u italštiny neznamená nic. Pořadí řeči předpokládá: tabulku se slovy přeházenými v řádku nenajde (zkouška níž). Na zkoušce běží pět startů, na rukopisu tři; kde lamač na zkoušce tabulku do 45 % nul našel, došlo k ní všech pět startů (u slov bez začátku jednou čtyři z pěti), takže tři starty ji minou sotva, ale stejné to není. Předpověď vyšla. Celá slova prošla [sedmou recenzí](docs/pozorovani/recenze_2026-10-06_d.md) (tři potvrzené nálezy: věta výsledku byla věcně špatně, „ani jednou z devíti“ je slabé a chyběla mez o počtu startů; opraveno); slova bez začátku a vrácená prohození doběhly až po ní.

**Pět podob textu** (doplněno 6. 10. večer; námitka RemoteFox, že lamač běžel jen nad textem, jak je psán, a mezery rukopisu nejsou spolehlivé hranice slov). Totéž hledání nad textem očištěným, opatrně a volně rozděleným a rozděleným na samostatná slova; zkouška i rukopis, tři ruce a ruce 2 a 3 dohromady, tři jazyky. Předpověď: nic.

Zasazená tabulka, podíl nalezeného klíče (zisk) bez nul / 15 / 30 / 45 / 60 % nul:

| podoba | řádky rukou 2 a 3 | ruka 1 | ruka 3 |
|---|---|---|---|
| očištěný | 96,7 % (7 536) / 97,1 % / 96,6 % / 96,5 % (3 831) / 77,8 % | 94,4 % (2 797) / 94,5 % / 93,7 % / 90,5 % (1 402) / 47,8 % | 94,3 % (3 322) / 91,4 % / 91,5 % / 89,6 % (1 679) / 65,1 % |
| opatrný řez | 98,6 % (11 936) / 99,2 % / 99,2 % / 99,2 % / 98,8 % (4 064) | 97,7 % (4 546) / 97,4 % / 98,0 % / 98,1 % / 96,0 % (1 715) | 97,6 % (5 594) / 98,8 % / 98,8 % / 98,0 % / 97,9 % (2 050) |
| volný řez | 98,9 % (12 969) / 99,3 % / 99,2 % / 99,4 % / 99,2 % (4 690) | 97,9 % (5 124) / 98,5 % / 98,8 % / 98,5 % / 97,4 % (2 020) | 98,1 % (6 360) / 98,7 % / 99,0 % / 98,6 % / 98,0 % (2 349) |
| na samostatná slova | 98,6 % (11 353) / 99,6 % / 99,5 % / 99,0 % / 99,1 % (3 891) | 97,5 % (4 534) / 98,0 % / 98,1 % / 97,6 % / 97,4 % (1 649) | 98,2 % (5 447) / 98,3 % / 98,4 % / 98,2 % / 98,5 % (2 062) |

Rukopis, zisk nejlepšího klíče na skutečném textu a na třech zamíchaných verzích (rozsah přes ruce 1, 2, 3, ruce 2 a 3 dohromady a tři jazyky), a kolikrát z dvanácti leží skutečný text nad všemi třemi zamíchanými a pod všemi třemi:

| podoba | skutečný text | zamíchaný | nad všemi | pod všemi |
|---|---|---|---|---|
| očištěný | −84 až 739 | 75 až 900 | 2 | 4 |
| opatrný řez | −1 998 až 553 | −2 598 až 572 | 2 | 7 |
| volný řez | −2 402 až 248 | −3 347 až 584 | 4 | 3 |
| na samostatná slova | −605 až 533 | −1 338 až 600 | 3 | 2 |

- **Nic v žádné podobě.** Ze 48 případů leží skutečný text nad všemi třemi zamíchanými v 11 a pod všemi v 16; náhodou by to bylo po dvanácti. Kde leží nad, je to o desítky až stovky natů (nejvíc ruka 2 s latinou na samostatných slovech, 394 proti −116 až −330, a ruce 2 a 3 s latinou po volném řezu, −163 proti −1 073 až −3 347); zasazená tabulka dá v týchž řádcích 1 649 až 12 969.
- **Po řezu jsou zisky často záporné:** nejlepší klíč, který lamač za tři minuty najde, čte hůř než klíč, který nečte nic. Starty se shodnou na 31 až 79 % textu; u zasazené tabulky na 99 až 100 %.
- **Síla je po řezu větší než v psaném textu:** tabulku najde lamač i se 60 % nulových slov (96,0 až 99,2 % klíče), v psaném a očištěném textu jen do 45 %.
- **Obava z předávky se nenaplnila.** Řez sám vyrábí pořadí (kusy jednoho slova stojí vedle sebe), takže zisk nad obyčejně zamíchaným textem by po řezu ještě šifru neznamenal a chtěl by nulu, která prohazuje celá psaná slova. Skutečný text ale nad obyčejnou nulu nevyšel, takže je to čistý záporný výsledek a ta nula potřeba není.

Meze jako výš (jedna tabulka na ruku, písmeno na slovo, tři jazyky, pořadí řeči, pět startů na zkoušce a tři na rukopisu). Zkouška v řádcích samotné ruky 2 v těch čtyřech podobách neběžela. Slova bez začátku (F29) a vrácená prohození (F30) běžela dál jen nad textem, jak je psán; bucket korpus lamač nezná. Při krocích nad opatrným řezem a očištěným textem běžely na stroji další dva procesy se sníženou prioritou. Bez recenze.

**Slova bez začátku.** Totéž hledání s jinou jednotkou: jádro s koncovkou, a začátek slova (`qo`, `o`, `d`, `y`, `s`) se bere jako znak navíc, který nic nečte. Je to jedna ze stop RemoteFox a kus, u kterého pokus o nosiči u ruky 1 nerozhodl (F24). Zasazená tabulka je rozdaná přes slova bez začátku a celé slovo se losuje mezi slovy rukopisu s tím zbytkem; nula prohazuje celá slova a začátek se odřízne až potom.

| řádky | bez nul | 15 % nul | 30 % nul | 45 % nul | 60 % nul |
|---|---|---|---|---|---|
| ruce 2 a 3 | 98,0 %, 8 789 (8 851) | 98,3 %, 7 326 (7 301) | 98,1 %, 5 804 (5 692) | 97,6 %, 4 230 (4 060) | 96,2 %, 2 892 (2 672) |
| ruka 1 | 96,3 %, 3 411 (3 330) | 96,7 %, 2 828 (2 788) | 96,8 %, 2 330 (2 231) | 95,0 %, 1 767 (1 624) | 93,0 %, 1 202 (1 055) |
| ruka 3 | 96,4 %, 3 805 (3 718) | 96,6 %, 2 804 (2 724) | 95,4 %, 2 385 (2 195) | 93,3 %, 1 859 (1 666) | 77,3 %, 839 (1 085) |

| | latina | italština | němčina |
|---|---|---|---|
| ruka 1 | 445 / 433, 468 / 441 | 436 / 437, 468 / 477 | 457 / 467, 444 / 447 |
| ruka 2 | 382 / 382, 367 / 359 | 363 / 376, 377 / 394 | 369 / 397, 390 / 397 |
| ruka 3 | 419 / 553, 561 / 536 | 364 / 406, 591 / 544 | 575 / 599, 588 / 540 |
| ruce 2 a 3 dohromady | 714 / 776, 779 / 687 | 738 / 762, 760 / 724 | 760 / 786, 783 / 699 |

Nic. U rukou zvlášť získá skutečný text 363 až 575, zamíchaný 359 až 599, a nad všemi třemi svými zamíchanými verzemi neleží skutečný text ani jednou z devíti. U rukou 2 a 3 dohromady 714 až 760 proti 687 až 786; zasazená tabulka by tam dala 2 892 až 8 789 i se 60 % nul. Zasazená tabulka dá v řádcích jedné ruky 1 767 až 3 805 (do 45 % nul), tedy třikrát až desetkrát víc. Klíč pro rukopis škrtá 66 až 84 % slov (pro zamíchaný text 67 až 83 %). Shoda startů tu nic neříká: na škrtání se starty shodnou i v zamíchaném textu (49 až 83 %, skutečný 58 až 82 %). U ruky 1 se 60 % nul našel tabulku jeden start z pěti. Tím je rozhodnuté i místo, které pokus o nosiči nechal otevřené: slovo bez začátku písmeno v pořadí řeči nenese ani u ruky 1.

**Vrácená prohození.** Tři podoby čtení středu kola jako „prohazuj řetězce“: před čtením se slova každého řádku vrátí z prohození po dvou (2 1 4 3), po čtyřech (3 4 1 2) nebo z obráceného pořadí. Všechna tři prohození vrátí sama sebe, takže stačí je na text použít. Kontrola, že to má smysl: zasazenou tabulku v řádcích rukou 2 a 3, jejíž slova někdo takhle prohodil a nikdo je nevrátil, lamač nepřečte (po dvou 1,2 % klíče, po čtyřech 5,4 %, pozpátku 11,7 %; zisk 885 až 1 088 místo 7 329). Celá slova, latina a italština, jedna zamíchaná verze na případ; zisk na skutečném textu / na zamíchaném.

| vráceno | ruka 1: latina; italština | ruka 2 | ruka 3 |
|---|---|---|---|
| po dvou | 611 / 640; 656 / 647 | 533 / 546; 534 / 545 | 730 / 732; 740 / 737 |
| po čtyřech | 652 / 605; 643 / 646 | 547 / 564; 531 / 555 | 680 / 720; 743 / 717 |
| pozpátku | 614 / 608; 626 / 652 | 285 / 238; 89 / 224 | 704 / 752; 707 / 647 |

Nic. Skutečný text se od zamíchaného liší o −135 až +60 natů; tabulka do 45 % nul (u ruky 3 do 30 %) by po vrácení správného prohození dala v řádcích ruky 1 a ruky 3 o 900 až 2 400 natů víc než rukopis. Meze: jedna zamíchaná verze na případ a dva jazyky; prohození se počítá od začátku řádku včetně prvního slova (dvojice, která by začínala až druhým slovem, zkoušená není); jen celá slova. Bez recenze.

**Slova se stavem:** tabulka otáčená posledním znakem předchozího slova je hotová a zapsaná ve [Značkách](remotefox_analyza_kola_pokusy.md#does-the-last-sign-of-the-previous-word-turn-the-table-state-from-the-seam).

**Soubory:** `scripts/table_solver.py`, `scripts/table_cipher_bench.py`, `data/table_solver_bench.txt`, `data/table_solver_run.txt`, `data/table_solver_run_23.txt`, `data/table_solver_tail_bench.txt`, `data/table_solver_tail_run.txt`, `data/table_solver_tail_run_23.txt`, `data/table_solver_twos_bench.txt`, `data/table_solver_twos_run.txt` (a totéž s `fours` a `backwards`), první běh `data/table_solver_bench_first.txt`, `data/table_solver_run_first.txt`, FAKTA F27, F29, F30

## 13. Generátory a síto faktů

### Síto faktů
Nápad RemoteFox: každý naměřený fakt jako automatický test. Rostlo z 13 na 21 faktů.

**Výsledek:** **platí.** Obě půlky Voynichu B projdou 21 z 21, prostá italština 2.

**Soubory:** `scripts/facts.py`, `tests/test_facts.py`, FAKTA M

### Složený generátor ze všeho naměřeného (H18)
Italština po úsecích vět, bez samohlásek, se [švem](PROPERTIES.md#seam-between-words), značkou na začátku a zkratkou na konci řádku.

**Výsledek:** **platí** (nepomohl). Hranice slov a řádků napodobí, slovník ne: na nepoužitých rysech 0,41–0,50, stejně jako prostá italština bez samohlásek.

**Soubory:** `scripts/composite.py`

### Souhláskový skelet se společnou koncovou značkou (H19)
Italština bez samohlásek, koncová samohláska jako jeden znak.

**Výsledek:** **slabé.** Sedí ve čtyřech rysech (rozptyl délek 1,55, pevnost 0,79), nesedí délka slova a informace na znak (2,43 proti 1,89). Průlom ne.

**Soubory:** `scripts/skeleton.py`

### Generátor podle šablony slova (H20)
Italština → jádro ze souhlásek + koncovka z malé sady + předpona podle souseda.

**Výsledek:** **platí** jako „stačí na většinu“. 10 z 13 faktů; mezi nejčastějšími slovy vznikly tvary `kedy`, `kain`, `qokedy`.

**Soubory:** `scripts/h20.py`, FAKTA L

### Koncovka jako přízvučná samohláska kmene
Varianta H20 nad italskými recepty.

**Výsledek:** **staženo.** 13 z 15, ale přeučeno: na třech neladěných rysech (shluky souhlásek, skoro-dvojčata, slovosled) selhal.

**Soubory:** `scripts/h20.py`, FAKTA L

### Opisování s obměnou (Timm & Schinner)
Vlastní opisovací generátor a test „skoro dvojčat“.

**Výsledek:** **platí** (vyloučen v jejich podobě). Test dvojčat ho sám nevyloučí, ale generátor má [ABA](EXPERIMENTY_do_2026-10-29.md#opakovani-slova-ob-jedno-aba) 49×, zarovnaná opakování 4–6× a šev jen 0,03–0,05.

**Soubory:** `scripts/self_citation.py`, `scripts/lm_gain.py`, FAKTA L

### Generátor bez obsahu `gen_a`
Tvary slov z pravidel písma, téma odstavce, tabulka švu; bez Voynichova slovníku.

**Výsledek:** **platí.** 18 z 21; padá podíl jednorázových slov (0,52), shluky (asi 1,1) a počasí koncovek (asi 20).

**Soubory:** `scripts/gen_a.py`, FAKTA L

### Generátor s opisováním z vlastního archu
`gen_a` + opisování a obměna slov z téhož archu.

**Výsledek:** **platí** (nestačí). Nejvýš 18 z 21; stav [archu](EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu) opisováním nevznikne.

**Soubory:** `scripts/gen_c.py`, FAKTA L

### Generátor s nastavením po arších
Obliba koncovek a začátků jader přelosovaná po 1100 slovech, průběžná tvorba nových slov.

**Výsledek:** **platí** s výhradou. 19–21 z 21 podle semínka; sedí i na šesti z devíti neladěných měr. Laděno ve třech kolech proti sítu, takže síto samo už není nezávislý test.

**Soubory:** `scripts/gen_d.py`, FAKTA L

### Návod pro písaře z výslovných pravidel
[Postup bez obsahu](HYPOTHESES_2026-10-29.md#procedure-without-readable-content) jako pravidla a tabulky o desítkách položek; i na [A](MANUSCRIPT.md#two-forms-of-the-text-a-and-b).

**Výsledek:** **slabé** jako důkaz. 19–21 z 21, ale z větší části kruh: tabulky jsou spočítané na měřeném textu (pytel slov B 13, tabulky bez voleb 15). Na A 13 z 21.

**Soubory:** `scripts/gen_e.py`, `docs/gramatika/navod_pisare.md`, FAKTA L, N16

### Míra návaznosti slov, která neoslepne u volných tvarů
Recenze: když má písmeno [dva volné tvary](EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno), slovník se rozdrobí a míra [„předchozí slovo říká něco o dalším“](EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) nevidí nic, takže nulu u rukopisu nejde brát jako důkaz. Nová míra nejdřív spáruje zaměnitelné znaky (jen z počtů slov, bez pořadí) a pak měří totéž.

**Výsledek:** **platí** (nula u rukopisu není slepota míry). Skutečný text v písmu s tvary 50:50: stará míra 0,002, nová 0,357, při velikosti jedné ruky nejméně 0,049 u všech 35 jazyků. Rukopis 0,001–0,002. Kryje jen písmo, kde má znak jeden volný druhý tvar.

**Soubory:** `scripts/todo_scripts.py order`, FAKTA oddíl L

### Síto bez faktů, která má písmo zadarmo
Kolik faktů písmo splní, když se odečtou ta daná konstrukcí a ta nemožná.

**Výsledek:** **neplatí** (žádné písmo není blíž než prostý text). Podíl splněných 0,18–0,29, prostý text 0,24. Tvar písmene podle sousedního znaku ubere jen 0,03–0,17 bitu na znak.

**Soubory:** `scripts/todo_scripts.py fair`, `scripts/todo_scripts.py neighbour`

### Zkratka nad hesly: shluky a pokrytí častými slovy
Padala [zkratka](docs/archiv/HYPOTEZY_2026-10-13.md#hesla-ve-zkratce) na shlucích jen kvůli blokům po 300? A proč jí deset nejčastějších slov pokrývá míň textu?

**Výsledek:** **zčásti**. Shluky byly artefakt bloku u podkladů, které shluky mají; strop zůstal 19 z 21. Pokrytí sráží volná koncovka, a ta zároveň vyrábí šev: v téhle stavbě jde jedno proti druhému.

**Soubory:** `scripts/todo_scripts.py blocks`, `scripts/todo_scripts.py coverage`

### Návod pro písaře na podobě A
Generátor s tabulkami z A, měřený proti A stejně jako B proti B.

**Výsledek:** **platí** (tentýž postup s jinými tabulkami). S větší zásobou jader 16 z 21 faktů do ± 20 %, stejně jako půlka A proti celé A. Nesedí šev (slabší) a návraty ob slovo (silnější).

**Soubory:** `scripts/todo_anchors.py recipe`, FAKTA P42

## 14. Čtení očima a pokusy s agenty

### První pokus: slepé vzorky v přeházené abecedě
Čtyři texty stejného tvaru, agent má odvodit gramatiku.

**Výsledek:** **platí** zčásti. RemoteFox pokus zastavuje jako další statistiku; doběhly dva vzorky. Latinský herbář agent rozluštil a přečetl, Voynich ve stejném přestrojení ne.

**Soubory:** `scripts/agent_samples.py`, `data/agent_grammar/`

### Sedm čtenářů: čtení očima
Každý agent jeden díl rukopisu, jen čtení, pozorování s adresami řádků. Ověřeno 30 citovaných řádků.

**Výsledek:** **platí.** Všech sedm nezávisle: [písmeno navíc před prvním slovem řádku](EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic), `p/f` v prvním řádku odstavce, `-m` na konci řádku, „barva“ koncovek stránky. Četnosti jsou dojmy; řada postřehů pak změřena.

**Soubory:** `scripts/reading_files.py`, `data/cteni/`, `docs/pozorovani/SOUHRN.md`, FAKTA P

### Tři lingvisté: pokus o gramatiku
Tři kapitoly nezávisle, s postojem „je to jazyk“.

**Výsledek:** **platí.** Všichni tři: tvarosloví ano, skladba ne; žádné nepravidelné slovo; pravidla, která se nerozbila, jsou všechna o poloze v řádku a odstavci.

**Soubory:** `docs/gramatika/herbar_ruka1.md`, `docs/gramatika/lazne_ruka2.md`, `docs/gramatika/recepty_ruka3.md`, FAKTA P

### Slepé čtení výstupů přísného lamače
Šest čtenářů, každý svůj jazyk a tři vzorky: skutečný text s 8 % překlepů, cizí jazyk pod špatným klíčem, rozlomený Voynich.

**Výsledek:** **platí** s omezením. Skutečný text přečetlo 6 ze 6, Voynich odmítlo 6 ze 6 (jistota 97–99 %). Čtenáři četli výstup téhož lamače; platí pro [přísnou záměnu](EXPERIMENTY_do_2026-10-29.md#lamac-prisne-zameny-proti-463-textum).

**Soubory:** `scripts/read_samples_strict.py`, `data/substitution_read/`, `data/substitution_read_key.txt`

### Slepé čtení výstupů lamače s více znaky na písmeno
Tři jazyky, vzorky s mezerami i bez; kontrola je [text návodu](docs/gramatika/navod_pisare.md) bez obsahu.

**Výsledek:** **slabé.** Voynich ani návod nikdo nepřečetl, skutečný text s překlepy ano. Voynich není čitelnější než text bez obsahu. [Lamač](EXPERIMENTY_do_2026-10-29.md#lamac-s-vice-znaky-na-pismeno-i-bez-mezer) sám není spolehlivý.

**Soubory:** `scripts/read_samples_variants.py`, `scripts/read_samples_nospace.py`, `data/homophone_read/`, `data/nospace_read/`, FAKTA L

### Poznají čtenáři jazyk pod napůl špatným klíčem?
Skutečný text se 40–63 % soustavně zaměněných písmen vedle rozluštěného Voynichu.

**Výsledek:** **slabé.** Jazyk poznali a věty obnovili ve 3 nezávislých případech, Voynich odmítli. Záměna je ale pořád 1:1; pro klíč, který písmena slévá a štěpí, kontrola chybí.

**Soubory:** `scripts/read_samples_partial.py`, `data/partial_read/`

### Slepé srovnání rukopis × návod
Devět čtenářů ve třech kolech dostalo dvojici „rukopis / text návodu“.

**Výsledek:** **platí.** Osm poznalo rukopis (jistota 65–88 %), devátý označil za rukopis text návodu. Návod se po každém kole opravoval podle toho, čím se prozradil.

**Soubory:** `data/turing/`, `data/turing_key.txt`, `scripts/gen_e.py`

### Tři recenze noční práce
Agent se zadáním „hledej, co je špatně“, třikrát po sobě.

**Výsledek:** **platí.** Každá našla přehnaná tvrzení: lamač vylučuje jen přísnou záměnu, [opakované řady nechybějí u ruky 2](EXPERIMENTY_do_2026-10-29.md#opakovane-rady-slov-ruky-2-co-to-je), [akrostich je vyloučen jen slabě](EXPERIMENTY_do_2026-10-29.md#akrostich-zprava-v-prvnich-znacich-radku), [návod je z větší části kruh](EXPERIMENTY_do_2026-10-29.md#navod-pro-pisare-z-vyslovnych-pravidel), [míra návaznosti podhodnocuje pětkrát](EXPERIMENTY_do_2026-10-29.md#mira-navaznosti-slov-ktera-neoslepne-u-volnych-tvaru).

**Soubory:** `docs/log.md`, FAKTA N12–N17

### Syntéza gramatiky: dají se odvodit slovní druhy?
Jeden čtenář dostal všechny dokumenty, [tři pokusy o gramatiku](EXPERIMENTY_do_2026-10-29.md#tri-lingviste-pokus-o-gramatiku), [pozorování sedmi čtenářů](EXPERIMENTY_do_2026-10-29.md#sedm-ctenaru-cteni-ocima) a [stránky popisků](docs/popisky/PREHLED.md) a měl říct, co může být jméno a co sloveso. Jen čtení a dohledávání příkladů.

**Výsledek:** **platí** jako rozbor. Tvarosloví bez skladby, a většina toho tvarosloví je pravopis polohy (začátek slova je [šev](PROPERTIES.md#seam-between-words) a značka místa v řádku). Po odečtení polohy zbývá jádro a rodina koncovky. Jméno od slovesa odlišit nejde: všechny třídy slov berou stejné konce a stojí v libovolném pořadí.

**Soubory:** `docs/gramatika/SYNTEZA.md`

### Je `chol daiin` u ruky 1 pořadí slov?
Jediný kandidát na skladbu [ze syntézy](EXPERIMENTY_do_2026-10-29.md#synteza-gramatiky-daji-se-odvodit-slovni-druhy). Počítáno jen na vnitřních místech řádku, proti zamíchání, které drží slovo v jeho pětině řádku.

**Výsledek:** **platí** (není). Slovo na `-l` stojí před slovem na `d-` častěji než za ním (165 proti 91, tedy 0,64 při základu 0,55); je to šev znaků `-l` → `d-`. `chol` před `daiin` 21× a za ním 5×, ale od ostatních slov na `-l` se průkazně neliší.

**Soubory:** `scripts/grammar_tests.py`, FAKTA P9

### Je popisek jen slovo, za kterým nic nenásleduje?
V lázních srovnány [jednoslovné popisky](EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedno-slovo), poslední slova řádků a vnitřní slova.

**Výsledek:** **slabé.** Koncovku má popisek stejnou jako poslední slovo řádku a začátek jako první slovo řádku (nic před ním nestojí). Rozdíl v jádrech, který vyšel napoprvé, je délka slova: popisky jsou delší a při stejné délce mají vysoký znak stejně často jako ostatní slova. 99 popisků z 11 stránek.

**Soubory:** `scripts/grammar_tests.py`, FAKTA P10

### Chovají se slova stavěná jako popisky jako obsahová slova?
V jazyce se obsahová slova drží stránek, kde se o věci mluví, a funkční jsou všude. Měřeno, na kolika stránkách slovo stojí proti náhodnému rozmístění, podle třídy slova.

**Výsledek:** **slabé.** Slova s vysokým znakem 0,93, slova na `ch`/`sh` 0,90, ostatní 0,93, žádný rozdíl. Test by ale poznal jen to, kdyby se stránek držela aspoň třetina slov třídy; menšinu jmen nevylučuje.

**Soubory:** `scripts/grammar_tests.py`, FAKTA P11

### Řadí koncovka slovo do nějaké třídy?
Slova se stejnou koncovkou a jiným jádrem: mají podobné okolí vlevo, nebo vpravo? V jazyce určuje druh slova hlavně to, co stojí před ním. Kontrola: stránka se zamíchanými slovy, 14 skutečných textů, zasazený signál.

**Výsledek:** **platí** (neřadí). Ve Voynichu je podobnost hlavně vpravo (B 1,47 proti 1,10 vlevo), tedy šev; jazyky to mají obráceně. V B zbývá vlevo malý signál a je to ozvěna téže koncovky u sousedů.

**Soubory:** `scripts/grammar_tests2.py`, FAKTA P12

### Je `-edy` v B přilepené `d`, které v A stojí volně?
Domněnka ze syntézy: `d` je jedna vrstva, v A psaná zvlášť (`daiin`, `dy`), v B přilepená (`chedy`). Pak by součet volného a přilepeného `d` na stránce měl být všude stejný.

**Výsledek:** **platí** (není). Součet roste od čisté A po čistou B skoro dvakrát (14,5 → 27,8 na 100 slov). `-edy` je z větší části nová koncovka. Uvnitř A součet drží.

**Soubory:** `scripts/grammar_tests2.py`, FAKTA P13

### Drží se v receptech slovo jednoho odstavce?
Kdyby odstavec byl heslo o jedné věci, mělo by v něm být slovo, které se opakuje a jinde okolo není. Kontrola: zamíchaná slova a řádky, latinský herbář a lékařský spis, zasazené vlastní slovo.

**Výsledek:** **platí** (nedrží), s omezenou silou. Slov vázaných na odstavec je stejně jako v zamíchaném textu (391 proti 384); skutečný herbář je má 17 směrodatných odchylek nad zamícháním. Test by viděl, kdyby vlastní slovo měla čtvrtina odstavců a víc.

**Soubory:** `scripts/grammar_tests2.py`, FAKTA P14

### Začne text dávat smysl, když se popisková slova nahradí věcmi?
V textu každé stránky je u slova, které někde stojí jako popisek, připsáno, u čeho stojí (postava, trubka, kus rostliny, hvězda). Dva čtenáři četli osm stránek lázní s mapou popisků a výřezy a zkoušeli číst „přes věci“.

**Výsledek:** **platí** (nezačne), jako čtení bez počítání. Popisková slova jsou z velké části nejběžnější slova oddílu a totéž slovo stojí u ženy i u trubky. Text u kresby o kresbě nemluví. Dojem čtenářů, že [popisky jedné kresby jsou obměny jednoho jádra](EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedne-kresby-sourozenci-vic-nez-da-mala-zasoba-t7), se počtem nepotvrdil.

**Soubory:** `docs/pozorovani/popisky_lazne_1.md`, `docs/pozorovani/popisky_lazne_2.md`, `docs/popisky/SLOVA.md`, `scripts/label_pages.py`, FAKTA P15

### Stojí slovo z popisku kořene u rostliny, která takový kořen má?
Čtenář vzal 13 vzácných slov z popisků u výrazných kusů rostlin ve farmacii, došel na všechny herbářové stránky, kde to slovo stojí v textu, a srovnal výřez kusu se skenem rostliny.

**Výsledek:** **platí** (nestojí), jako čtení jedněma očima. Z 25 dvojic nemá 22 žádnou podobu kresby. Totéž slovo stojí u tří nepodobných kusů a slouží jako popisek i u hvězd. [Dvakrát stálo slovo na líci listu a podobná rostlina na rubu](EXPERIMENTY_do_2026-10-29.md#stoji-slovo-popisku-na-druhe-strane-listu-kde-je-podobna-rostlina); to je k ověření počtem.

**Soubory:** `docs/pozorovani/popisky_farmacie.md`, `docs/popisky/SLOVA.md`, FAKTA P16

### Dají se najít číslovky psané slovy?
Na 272 skutečných textech změřeno, jak se číslovky chovají bez ohledu na větnou stavbu (podíl, shlukování, délka), a hledána skupina slov se stejným otiskem.

**Výsledek:** **slabé.** Hledání číslovky nenajde ani ve skutečných textech se zamaskovanými slovy (2 z 35) ani zasazené ve Voynichu (5 z 39). „Nenašla se“ tedy nic neříká.

**Soubory:** `scripts/numerals_hunt.py`, `docs/pozorovani/cisla.md`

### Pátá recenze: hesla ve zkratce, strom, zodiak, názvy
Nezávislý recenzent dostal výsledky z 2. 10. večer s úkolem je rozbít. Zkratku pustil nad podklady bez obsahu, měřil návaznost v jednotlivých krocích zkratky a přitvrdil kontroly u zodiaku a názvů.

**Výsledek:** **hesla ve zkratce neprošla.** Šum bez jazyka dá přes tutéž zkratku 18 z 21; na jádrech zůstává pořadí hesel (0,03–0,06 bitu, rukopis 0,003); čtvrtina až třetina napsaných slov v rukopisu existuje. Zodiak a názvy: závěry drží v užší podobě (jednotně psaná řada; běžné hláskování bez předpony). Strom: závěr drží.

**Soubory:** `HYPOTHESES.md`, `docs/FACTS.md` oddíl L, I18, I20; `scripts/core_gain.py`

### Zůstává po zkratce nad hesly pořadí hesel v jádrech?
Test z páté recenze přes všechny jazykové skupiny: text zapsaný zkratkou, z každého slova jen jádro, a kolik jádro říká o jádru dalšího slova. Kontrola: tatáž slova zamíchaná před zápisem.

**Výsledek:** **platí** (zůstává, a rukopis ho nemá). Se značkami medián 0,047 bitu, nejméně 0,009; zamíchané 0,000–0,002; rukopis 0,000–0,003. S vynechanými běžnými slovy je rozdíl menší (sedm textů z 62 pod 0,010).

**Soubory:** `scripts/core_gain.py`, FAKTA oddíl L

### Drží „tvarosloví ano, skladba ne“ i po rozdělení slitých slov?
Otázka RemoteFox: děláme srovnání s jazyky a gramatiku i na takhle normalizovaném textu? Pokusy o gramatiku běžely na slovech, jak jsou psaná. Všechny staré testy se zopakovaly na opatrně a volně rozděleném textu, vždy s psaným textem vedle. Kontrola se známou odpovědí: osm textů jazyků, kterým se krátká slova slila podle zvyku rukopisu a zase rozdělila se stejnou chybovostí, jakou má opatrný řez (85 % hranic správně).

> !! **Po páté recenzi** ([recenze](docs/pozorovani/recenze_2026-10-05_e.md)). Verdikt „tvarosloví ano, skladba ne“ stojí. Dvě věci níž ne tak, jak jsou napsané: (1) číslo „93 proti 380 až 703“ platí jen mezi častými slovy; přes všechna slova má rukopis 75 a jazyky 93 až 333, a hebrejština s arabštinou rozříznuté obdobným pravidlem vyjdou pod rukopisem. (2) Test mince není doklad, že slitá slova jsou slitá: psaná slova zamíchaná uvnitř stránky dají skoro totéž.

**Výsledek:** **verdikt se nemění. Slévání pořadí řeči neschová: jazyky si ho po stejném zacházení udrží, rukopis ho nemá.**

| tisíciny bitu, pořadí tříd nad šev | jak je psán | po opatrném řezu | po volném řezu |
|---|---|---|---|
| rukopis, jazyk B | 58 | 93 | 112 |
| rukopis, jen mezi celými psanými slovy | 58 | 49 | 50 |
| osm jazyků, jak jsou psány | 334 až 759 | | |
| osm jazyků, slité | 179 až 759 | | |
| osm jazyků, slité a zase rozdělené | | 380 až 703 | |

- **Pořadí:** co po řezu přibude, je celé uvnitř psaných slov (vazba kusu na slovo, od kterého byl odříznut). Mezi psanými slovy zůstává, co bylo.
- **Staré testy P9 až P14** platí i po řezu, některé slaběji.
- **Koncovka ani začátek** slovo do třídy neřadí (začátek vpravo 1,01 / 1,02 / 1,00; jazyky 1,24 až 1,94).
- **Kusy:** po řezu jsou čtvrtina slov (26,5 % místo 11,4 %) a tvoří vlastní třídy. O dalším slově ale říkají polovinu toho co krátká slova nejslabšího jazyka (+0,093 proti +0,17 až +0,47 bitu) a řetězí se za sebou. Míra nerozliší pomocné slovo od kusu slova, který osamostatnil řez.
- **Slévání je zvyk v psaní mezer, ne dlouhá slova** (test mince): táž dvojice kus + slovo se píše jednou dohromady a jindy zvlášť (`ol` + `shedy` 24 a 29, `or` + `aiin` 25 a 49). Jen jednou cestou se píše 25 % dvojic; u jazyků jen rozříznutých naším pravidlem 75 až 97 %. Jak často se slévá, řídí hlavně první znak druhého slova.
- **Paralelní místa:** po řezu jich nepřibude. Případ „tady slité, tam zvlášť“ je v nich jediný, ale test na to nemá sílu.

Meze: analogický řez u jazyků vrací jen 44 až 86 % hranic (hebrejština 8 %), proto vedle něj stojí podoba se zadanou chybovostí; slévají se jen přední kusy, rukopis lepí i zadní; třídy podle okolí jsou z velké části třídy švu. V původním `grammar_tests.py` je drobná chyba ve výpisu třídy bez jádra (verdikt nemění) a FAKTA P12 uvádí „asi 35 tisícin“, kde skript dává 54.

**Soubory:** `scripts/cut_texts.py`, `cut_grammar_tests.py`, `cut_classes.py`, `cut_endings.py`, `cut_parallels.py` a jejich výpisy `data/cut_*_run.txt`; [dokument](docs/gramatika/po_rezu.md); FAKTA P44 až P49


## 15. Obrázky, rostliny, popisky

### Prohlídka kreseb lázní
Popis f77r a f78r: trubky, tekutiny, bazény, [popisky](PROPERTIES.md#labels-and-pictures) u konců trubek.

**Výsledek:** **platí** jako pozorování, bez měření.

**Soubory:** `images/f77r.jpg`, `images/f78r.jpg`, `docs/log.md`

### Abeceda z obrázků, milník 1
Nápad Bherzeta: jít pod přepis. 28 skenů, 4026 výřezů znaků, shlukování podle tvaru. Kalibrace na uměle vykresleném textu.

**Výsledek:** **platí** s velkým šumem (25–40 % chybných štítků). Žádná dvojice znaků přepisu nesplynula.

**Soubory:** `scripts/glyphs/analysis.py`, `scripts/glyphs/calibrate.py`, `docs/reserse/glyph_results.md`, `docs/reserse/glyph_alphabet.md`

### Abeceda z obrázků, milník 2
Lepší řezání, [víc písařů](SCRIBES.md), kalibrace na gotickém rukopisu ze 14. století.

**Výsledek:** **platí.** `a/o` jsou dvě písmena (0,93–0,96); `k/t` 0,78 a `ch/sh` 0,71–0,78 jsou tvarem různé, chováním stejné; počet tahů = počet `i` u 93–100 %. Písaři 2, 3, 5 píšou gallows stejně, písař 1 jinak. Písmena ze stejných tahů linka naslepo nerozliší.

**Soubory:** `scripts/glyphs/analysis2.py`, `scripts/glyphs/hand.py`, `scripts/glyphs/iruns2.py`, `scripts/glyphs/gothic_run.py`, `docs/reserse/glyph_results.md`, FAKTA B6

### Skrývá některý znak dvě písmena? (z obrázků, milník 3)
Předpoví kontext tvar znaku? Kontrola: uměle sloučené `a+o` (najde) a `k+t` (nenajde).

**Výsledek:** **platí** (nenašlo se). Žádný znak se neblíží kontrole `a+o`; `t` a další vzácné znaky jsou pod prahem síly.

**Soubory:** `scripts/glyphs/hidden_run.py`, `scripts/glyphs/hidden_lib.py`, `scripts/glyphs/hidden_probe.py`, `docs/reserse/glyph_results.md`, FAKTA B7

### Jsou popisky jedno slovo?
1029 popisků podle sekcí.

**Výsledek:** **platí.** 87 % jednoslovných (farmacie 94 %, zodiak 86 %).

**Soubory:** `docs/log.md`, FAKTA I1

### Jsou popisky z častých slov?
Popisky proti nejčastějším slovům textu.

**Výsledek:** **platí** (nejsou). 13 % mezi 100 nejčastějšími typy (náhodné slovo 45 %); 47 % se v textu nevyskytuje.

**Soubory:** `docs/log.md`, FAKTA I2

### Jsou popisky zodiaku čísla?
Tři pohledy: opakují se popisky napříč stránkami, podobají se sousedé v kruhu, postupuje řada o jednu.

**Výsledek:** **platí** (nejsou). Na dvou a více stránkách 15 % popisků (náhodná slova 22 %); v jednom prstenci se popisky opakují (`okaly` 3× na f72r2). Test podobnosti sousedů v kruhu nerozhodl.

**Soubory:** `docs/log.md`, FAKTA I3, I15

### Odkazují popisky na text vlastní stránky?
Výskyt slova z popisku v textu vlastní stránky, téhož archu a zbytku sekce.

**Výsledek:** **slabé.** Lázně 3,86 proti 3,08 (p = 0,006, po korekci na hraně); farmacie nic. 60 % popisků je někde v textu, 16 % na vlastní stránce.

**Soubory:** `scripts/label_links.py`, FAKTA I5, I10, I11

### Lázně: liší se popisky postav a popisky vody?
Druh popisku podle přepisu, ověřeno na skenu f84r.

**Výsledek:** **platí** (neliší). Druh z tvaru uhodnut v 46,6 % (zamíchané 48,5 %). Vazbu na text vlastní stránky mají popisky postav (1,54×, p 0,003), ne vody; dělají ji běžná slova.

**Soubory:** `scripts/balneo_labels.py`, `scripts/label_links.py`, FAKTA I12, I13, I14

### Táž rostlina dvakrát: podobá se popisek slovu na herbářové stránce?
[Páry z literatury](docs/reserse/pharma_herbal_matches.md), popisky ověřené na skenech.

**Výsledek:** **slabé.** U 5 silných párů ano (21. percentil, p = 0,005), u 24 slabých ne (0,52). Čtyři z pěti silných párů test původně inspirovaly.

**Soubory:** `scripts/plants/label_test.py`, `scripts/plants/hires.py`, `scripts/plants/view.py`, `docs/reserse/pharma_herbal_matches.md`, FAKTA I4

### Obrazové párování farmacie ↔ herbář
Model DINOv2 hledá k výřezu rostliny herbářovou stránku. Ověřeno na [9 silných párech](EXPERIMENTY_do_2026-10-29.md#pary-rostlin-v-literature-a-urceni-rostlin).

**Výsledek:** **platí** zčásti. Medián pořadí 8 ze 129 (náhoda 65); nové páry neurčí a popisky ke kresbám přiřadit neumí (0 ze 4). První předregistrovaný test proto nebyl proveden.

**Soubory:** `scripts/plants/match.py`, `scripts/plants/embed.py`, `scripts/plants/report.py`, `data/plants/pairs.tsv`, `docs/reserse/plant_matches.md`, FAKTA I6

### Předregistrovaný test párů rostlin
Tři posuzovatelé naslepo, jen z kreseb; páry zapsány dřív, než se četly popisky.

**Výsledek:** **otevřené.** Na 8 nových párech žádná podobnost (0,53 / 0,46 / 0,50); [dřívější nález](EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) se nepotvrdil. Test by signál viděl, jen kdyby byla většina párů pravá (5 z 8: 92 %, 3 z 8: 27 %). Posuzovatelé jsou běhy téhož modelu.

**Soubory:** `scripts/plants/rating_sheets.py`, `scripts/plants/prereg_test.py`, `data/plants/rating/`, FAKTA I17

### Končí herbářová stránka jménem rostliny?
Jednorázová slova na konci stránky proti farmaceutickým popiskům.

**Výsledek:** **platí** (ne). Rozdíl dělá [tvar slova „o samotě“](EXPERIMENTY_do_2026-10-29.md#jaky-tvar-ma-slovo-o-samote-popisky); proti posledním slovům jiných řádků není průkazný (p 0,12).

**Soubory:** `docs/log.md`

### Jsou popisky zodiaku číselná řada (stupně, dny)?
Každá stránka zodiaku má 15 nebo 30 postav s popiskem, v prstencích. Kdyby to byla čísla 1–30, popisky by se na stránce neopakovaly, stránky by je sdílely, sousedé by si byli podobní a stejné místo na dvou stránkách by mělo stejný popisek. Kontrola: tytéž prstence popsané římskými číslicemi a latinskými číslovkami s pětinou chyb, i s neznámým začátkem a směrem.

**Výsledek:** **platí** (nejsou). Všechny míry leží do 1,6 směrodatné odchylky od zamíchaných popisků; na kontrolách vycházejí 11 až 83 odchylek. `ok` a `ot` nejsou desítky, střídají se náhodně. Jen 9 % popisků je na víc než jedné stránce.

**Soubory:** `scripts/zodiac_order.py`, FAKTA I18, `docs/reserse/anchors.md`

### Stojí slovo popisku na druhé straně listu, kde je podobná rostlina?
Čtenář farmacie si dvakrát všiml, že slovo popisku stálo na líci herbářového listu a podobná rostlina byla na rubu. Spočítáno na 28 párech „táž rostlina ve farmacii a v herbáři“ z rešerše, stejnou mírou jako dřívější test stránky.

**Výsledek:** **slabé.** Na druhé straně listu vychází pořadí 0,39–0,42 místo 0,5 (p 0,008–0,039), ale bez dvou párů, ze kterých domněnka vznikla, 0,41–0,45 (p 0,035–0,14), a testů bylo osmnáct. Spolehlivý vztah tam není.

**Soubory:** `scripts/plants/leaf_test.py`, `scripts/plants/label_test.py`, FAKTA I19

### Vypadnou z popisků názvy měsíců, znamení nebo hvězd?
Za každý popisek zodiaku a astronomických stránek se dosadil každý název se stejným vzorem znaků (651 názvů: znamení, měsíce, planety, hvězdy, měsíční stanice; jedenáct seznamů včetně hebrejštiny, arabštiny, řečtiny a perštiny). Vzniklý kus klíče se dosadil do ostatních popisků a hledaly se klíče, které jich přečtou co nejvíc. Zvlášť návrh z literatury `doaro` = Taurus a zodiak podle znamení. Kontrola: zasazené názvy a náhodná slova textu.

**Výsledek:** **platí** (nevypadnou). Nejlepší klíč přečte 4–7 popisků z 380, stejně jako u náhodných slov textu. Zasazených deset názvů mezi všemi popisky metoda najde skoro vždy. `doaro` = Taurus nepřečte žádný další popisek. Platí pro prostou záměnu znak ↔ písmeno (i bez samohlásek); zkratky a slabičný zápis by metoda neviděla. Tři čtenáři naslepo dali zasazeným názvům s polovinou klíče 5 z 5, skutečným popiskům i náhodným slovům textu shodně 1–2.

**Soubory:** `scripts/label_crib.py`, `data/names/`, `data/label_crib.tsv`, `data/crib_read/`, FAKTA I20

### Sedm otázek o popiscích spočítaných
Čtenáři popisků navrhli, co spočítat: jsou popisky jedné kresby řada jednoho jádra; mluví text stránky o jejích popiscích, nebo jen nosí stejnou módu; stojí popisková slova na okraji řádku; stojí sousední popisky v textu blízko sebe; stojí totéž slovo vždy u stejného druhu věci.

**Výsledek:** **platí** (ne, ve všech bodech). Popisky jedné skupiny sdílejí jádro stejně často jako náhodné (7,0 proti 7,1 % v lázních); jen sousedé v prstenci zodiaku dvakrát častěji. Přebytek popiskového slova na vlastní stránce je stejný jako u slov téže rodiny, která popiskem nejsou. Většina slov, která jsou popiskem víckrát, stojí u více druhů věcí. U postav v lázních samotných test nemá sílu.

**Soubory:** `scripts/todo_labels.py`, FAKTA P17–P20

### Co je nakresleno na stránkách lázní
Čtenář popsal všech 20 stránek jen ze skenů, bez znalosti textu a hypotéz: kresby, postavy, nádoby, co drží, barva vody.

**Výsledek:** **popis, ne test**. Asi 231 postav; dva typy stránek (plné bazény bez předmětů; málo postav s trubkami a předměty); tři opakovaná uspořádání; f78r a f84v skoro zrcadlové.

**Soubory:** `docs/pozorovani/obrazky_lazne.md`, `data/lazne_obrazky.tsv`, FAKTA P33

### Zodiak a astronomie čtené s vyznačenými popisky
Text prstenců a paprsků s vyznačenými slovy, která jsou někde popiskem; čtenář hledal, jestli z toho vychází smysl.

**Výsledek:** **neplatí** (smysl nevychází). Vedlejší pozorování: text prstence začíná slovem sousedního popisku; popisky nosí módu stránky; vzácné popisky se opakují na témže složeném listu.

**Soubory:** `docs/pozorovani/popisky_zodiak_astro.md`, `scripts/label_pages.py`

### Začíná text prstence popiskem své stránky?
Pozorování z předchozího čtení, spočítané pro všechny prstence a paprsky s aspoň šesti slovy.

**Výsledek:** **slabě, a dělá to tvar slova**. Zodiak: 22 % prstenců má mezi prvními třemi slovy popisek vlastní stránky, proti 12 % pro popisky cizí stránky; po odříznutí začátku slova 17 proti 17 %. V astronomii nic (4 % proti 8–12 %).

**Soubory:** `scripts/ring_start.py`, FAKTA P34

### Písařské opravy na skenech
Oprava by ukázala, co písař považoval za chybu: kdyby měnila běžné slovo na jiné běžné slovo, text by měl předlohu, na které záleží. Prohlédnuta všechna místa označená v přepisu a šest stránek po dlaždicích.

**Výsledek:** **nerozhodnuto** (oprav je málo a nic neříkají). Jistý zásah na třech místech; žádný nemění běžné slovo na běžné. Chybí celé druhy oprav typické pro opisování (přeškrtnutí, slovo dopsané nad řádek).

![Vymazané slovo na f78r.29: setřená plocha mezi chy a ol](images/opravy/f78r.29.jpg)

**Soubory:** `docs/pozorovani/opravy.md`, `images/opravy/`, FAKTA P35

### Tři kontroly očima: kusy rostlin, sloupec na f66r, paralely
Jsou si kusy rostlin se stejným popiskem podobné (naslepo, proti náhodným dvojicím)? Souvisí sloupec znaků na f66r s řádky vedle? Vypadá některé z deseti nejsilnějších paralelních míst na skenu jako opis?

**Výsledek:** **neplatí** ve všech třech. Stejný popisek 3 podobné z 19, náhodné dvojice 4 z 19. Znaky na f66r stojí u řádků, ale s jejich obsahem nesouvisejí. Opis žádný, tři místa „možná“.

**Soubory:** `docs/pozorovani/ocima_kontroly.md`, `images/ocima/`, FAKTA P36–P38

### Má herbářová stránka slovo, které je jen na ní?
Kdyby stránka o rostlině obsahovala její jméno, bylo by na ní slovo, které jinde není a opakuje se. Proti zamíchání uvnitř archu, proti zasazeným jménům a proti dvěma skutečným herbářům.

**Výsledek:** **neplatí**. V celém herbáři pět takových slov, skutečný herbář jich má šestkrát až desetkrát víc na heslo. Stránky s jistějším určením rostliny se neliší. Stránky se stejným rodem nesdílejí vzácná slova, ale ta určení mají většinou jediný zdroj.

**Soubory:** `scripts/todo_anchors.py plants`, FAKTA P39

### Počítají stupnice uvnitř kreseb?
Prohlídka okrajů našla v kresbách místa s povahou stupnice. Na výřezech v plném rozlišení a na narovnaných prstencích spočítány čárky, zoubky, rámečky a kroužky: vnější prstenec f67r2, rámečky na f67v, malý kruh a řada kroužků na rozetách, řada kroužků na f70r1, střed f69r.

**Výsledek:** **nepočítají.** f67r2: 12 hřebenů po 4 až 8 zoubcích a nejméně 23 krátkých skupin po 2 až 4 čárkách, bez pravidla. f67v: 24 viditelných rámečků, v každém čtyři značky do kříže, nejsou to písmena. Rozety: 8 skupin po třech čárkách; řada 8 až 9 kroužků. f70r1: 9 kroužků. f69r: 6 znaků v 6 polích a nově pruh se šesti skupinami čárek. Žádná řada počtů neroste po jedné jako počítadlo a sedmnáctka se neobjevuje nikde.

![Rámečky ve vnějším prstenci f67v: 24 viditelných, v každém čtyři značky do kříže](images/znacky/f67v_ramecky_24.jpg)

**Soubory:** `docs/pozorovani/skeny_dluhy.md` (oddíl C), `docs/pozorovani/okraje_skenu.md`, `images/znacky/`, FAKTA I26

### Jsou popisky jedné kresby sourozenci víc, než dá malá zásoba? (T7)
Skupiny aspoň pěti popisků jedné kresby (62 skupin, 3 117 dvojic): podíl dvojic se stejným jádrem, průměrná vzdálenost a počet doslova stejných dvojic. Proti losování z popisků oddílu, z konců řádků téže a jiné stránky archu a ze slov textu téže stránky stejné délky. Kontroly: tytéž skupiny popsané jmény, římskými čísly a deseti třídami.

**Výsledek:** **neplatí: popisky nejsou řada ani jména po jednom, jsou to slova ve stavu stránky.** Proti popiskům oddílu jsou si popisky jedné kresby o něco bližší (vzdálenost 0,68 proti 0,70) a doslova stejných dvojic je 22 proti 10,2. Proti slovům textu téže stránky stejné délky je vzdálenost stejná (0,67 proti 0,66) a stejných jader spíš míň (3,65 % proti 4,89 %). Kontrola se jmény dá 0 stejných dvojic, počítání od jedné −15,2 odchylky, třídy +8,4. Záporné odchylky proti koncům řádků mizí, když se srovná délka slov.

**Soubory:** `scripts/todo_mechanism.py t7`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T7), FAKTA I27

### Stojí stejný popisek u stejné věci? (všech 121 opakovaných popisků očima)
Otázka RemoteFox k podezření na klíč podle stránky ([Vlastnosti šifry, popisky](SIFRA_2026-10-13.md#popisky)). Ke každému ze 121 slov, která jsou popiskem aspoň dvakrát (357 výskytů), se vyřízly všechny výskyty ze skenů vedle sebe a prohlédly: co je u popisku nakreslené a jestli jde o stejnou věc, stejný druh, podobnou, nebo úplně jinou. Výřez byl k dispozici u 331 výskytů; 18 chybí (12 na růžicích). Posuzovala jedna čtenářka, ne naslepo.

**Výsledek:** **stejné slovo stojí u úplně jiných věcí u 75 slov ze 121 (62 %); u slov, která jsou popiskem aspoň třikrát, u 39 ze 45 (87 %).**

- **Stejný druh věci:** 28 slov, ale 17 z nich je jen v zodiaku, kde jsou u všech popisků postavy. Zbývá 5 slov u nahé ženy v zodiaku i v lázních (`okaly`, `okaldy`, `oty`, `okolshy`, `ory`), 3 u kořenů (`otoldy`, `otoky`, `chor`; kořeny si podobné nejsou) a 1 u hvězdy (`dchol`).
- **Stejná věc:** u žádného celého slova. Jediná dvojice je `dar` na líci a rubu listu 99, u téhož tmavě červeného kořene.
- **Proti náhodě slabý přebytek:** u jednoho druhu stojí 36 slov, po zamíchání slov mezi popisky 21,4 ± 3,9. Zamíchání ale nedrží oblibu stránky a oddílu, takže přebytek může být jen ona.
- **Na jedné stránce stojí stejné slovo u dvou různých věcí:** `oky` na f99r u dvou různě vypadajících kořenů, `okeody` na f102v1 u dvou sousedních různých kořenů, `daldy` a `dal` na f75v pokaždé u dvou různých žen téže řady. To mluví proti čtení „jméno věci pod klíčem stránky“: uvnitř jedné stránky je klíč jeden a dvě různé věci by měly dostat různá jména.
- **Dvojic „stejné slovo, úplně jiná věc, různé stránky“ je 275** u 70 slov: postava × kus rostliny 79, postava × růžice 42, postava × pás diagramu 35, postava × voda 29.
- **Co mají věci se stejným slovem společného:** tvar, barva ani velikost nic. Opakovaná slova stojí pohromadě v řadách stejných věcí (přihrádky nad ženami na f75v, řada postav na f80r, sedm hvězd na f68r1). Ve víceslovném popisku si slovo drží místo: `ary`, `arar`, `shar`, `dan` vždy poslední, `otar`, `oteos`, `otair` vždy první.

Mezi „obecná slova“ a „klíč podle stránky“ oči nerozhodnou; obě čtení předpovídají stejné slovo u různých věcí na různých stránkách. Kam popisek patří, je místy nejisté (v zodiaku stojí mezi dvěma postavami, v lázních u okraje kádě).

**Soubory:** `scripts/label_crops.py`, `docs/pozorovani/popisky_opakovane.md`, `images/popisky_opakovane/`, FAKTA I28

### Jsou popisky jména věcí zapsaná klíčem podle stránky?
Námět RemoteFox: stejná věc má na každé stránce jiný popisek a existuje pravidlo, které popisek stránky A převede na popisek stránky B. Pět zkoušek, každá proti zamíchání a se zasazeným klíčem (pevný seznam třiceti věcí napsaný na každou stránku zodiaku klíčem stránky nad osmi koncovkami, jednou jako permutace, jednou jako krok po kruhu; drží se ho 100, 70, 50 nebo 25 % popisků) a s opačnou kontrolou (popisky složené náhodně z obliby stránky).

**Výsledek:** **v silné podobě neplatí; ve slabších test nemá sílu. Žádná z pěti zkoušek pravidlo nenašla.** ([Recenze](docs/pozorovani/recenze_2026-10-05_a.md) opravila tři věty níž; jsou označené.)

| zkouška | rukopis (odchylka od zamíchaného) | zasazený klíč | pozorování |
|---|---|---|---|
| zodiak: koncovka na stejném místě dvou stránek, nejlepší pootočení a směr | +0,9 | +48,9 a +60,9; při 70 % popisků +8,2 a +2,1; při 50 % nic | 34 dvojic stránek, 923 míst |
| totéž, ostatních šest rysů slova | −1,7 až +1,0 | | |
| jedna záměna koncovky mezi dvěma stránkami, zodiak | −1,6 | +46,7 a +40,2; při 50 % +9,2 a +7,2; při 25 % nic | 66 dvojic stránek |
| totéž, všech 43 stránek: koncovka / začátek / vysoký znak | −2,5 / −6,1 / −2,5 | | 903 dvojic stránek |
| 40 párů „táž rostlina ve farmacii a v herbáři“, průměrné pořadí vlastní stránky | 0,50; s volnou koncovkou 0,51 | 10 pravých párů ze 40 najde v 98 %, 5 ve 22 % | |

- **Stránky sdílejí celá slova, ne slova s vyměněnou částí:** stejných slov mezi dvojicemi stránek je 367 proti 300 při rozdání; záměna části nevysvětlí nic navíc. Záporné odchylky v tabulce (až −6,1) jsou zčásti vlastnost míry: mezi dvojicemi nestejných slov vychází −0,8 až −2,0. Zasazený klíč je jen nad koncovkami v zodiaku; pro začátek, vysoký znak a ostatní oddíly kontrola není, tam je výsledek jen slabý.
- **Popisek se opakuje hlavně uvnitř své stránky** (opraveno recenzí): na téže stránce se slovo jako popisek vrací 35krát proti 17,6 ± 3,8 při rozdání (+4,6 odchylky). Původní věta „mezi stránkami se sdílí míň než náhodou (377 proti 433)“ byla vlastnost nuly, ne rukopisu. Stránky, které popisek sdílejí, nemají společného nic kromě oddílu.
- **Sdílené popisky jsou běžná slova textu:** medián 14 výskytů v textu a jen 8 % v textu není. Popisky, které stojí na jediné stránce, mají medián 0 a 60 % jich v textu není. Mezi čteními to ale nerozhoduje: slovo, které stojí na víc stránkách, je častější už výběrem.
- **Oblibu koncovek své stránky nosí popisky slabě:** korelace +0,13 proti +0,34 u slov vytažených z textu stránky; jen v lázních stejně jako text (+0,29 proti +0,33), v zodiaku vůbec (−0,08 proti +0,31). Polovinu toho rozdílu dělá druh slova: slova na `ok-` a `ot-` vytažená z textu mají +0,20, popisky +0,11. Že by čtení „popisek je jen slovo v oblibě stránky“ zesláblo, podložené není.

Test nevidí: klíč nad celým slovem (všechny zkoušky kromě první potřebují, aby z popisku něco zůstalo stát), jiný seznam věcí na každé stránce zodiaku, klíč nad jádry (79 % jader stojí mezi popisky své stránky jednou), klíč, kterého se drží míň než polovina popisků, a prstence zodiaku začínající každý jinde. Míra z H17 na popiscích sílu nemá. Nezávislou recenzí neprošlo.

**Soubory:** `scripts/label_key.py`, `data/label_key_run.txt`, `docs/pozorovani/popisky_klic.md`, FAKTA I29

### Jsou popisky běžná slova s jedním nebo dvěma znaky navíc vpředu?
Sázka RemoteFox: popisky jsou normální slova, jen mají před sebou pár znaků navíc, a ten první znak je nastavení nebo klíč. U prvního slova řádku to tak je (A21). Stejné pravidlo: znak se sejme, když zbytek stojí uvnitř řádků aspoň pětkrát a aspoň desetkrát častěji než celé slovo. Zvlášť jeden znak a dva znaky. Proti prvnímu slovu řádku (kde jev známe), slovům uvnitř řádku, slovům stejné délky a slovům uvnitř řádku psaným jednou (popisky jsou vzácná slova, takže poctivé srovnání jsou vzácná slova).

**Výsledek:** **ne. Popisky znak navíc vpředu nemají víc než jakákoli jiná slova.**

| | slov | po sejmutí jednoho znaku zbyde běžné slovo | po sejmutí dvou |
|---|---|---|---|
| popisky | 1 038 | 7,9 % | 19,1 % |
| popisky, které v textu skoro nejsou | 473 | 9,7 % | 23,0 % |
| první slovo řádku | 3 772 | 33,1 % | 10,6 % |
| slova uvnitř řádku | 21 352 | 7,3 % | 10,9 % |
| uvnitř řádku, stejně dlouhá jako popisky | 1 038 | 6,7 % | 10,8 % |
| uvnitř řádku, psaná jednou | 1 698 | 15,5 % | 24,4 % |

- **Jeden znak:** popisky 7,9 %, slova uvnitř řádku 7,3 %. První slovo řádku má 33,1 %; tam jev je, u popisků ne.
- **Dva znaky:** popisky 19,1 % proti 10,9 % uvnitř řádku, ale slova psaná jednou mají 24,4 %. Je to vlastnost vzácných slov (dá se z nich častěji ukrojit běžné slovo), ne popisků.
- **Stejný zbytek pod různým prvním znakem na jedné stránce: zkouška bez síly** (námitka RemoteFox). „0 z 82“ neříká nic: 82 popisků se znakem před běžným slovem leží na 30 stránkách a žádný zbytek se na své stránce neopakuje ani jednou, takže kladně to vyjít nemohlo. Přes celý rukopis stojí 9 z 65 různých zbytků pod víc prvními znaky (`dain` pod `o` a `ch`, `chol` pod `o` a `d`, `chey` pod `o` a `k`); srovnání se slovy z textu k tomu chybí.
- Sedí to s dřívějším: předponu `o-` dostává v popiscích stejná třída jader jako v textu, takže to není značka jména ([zápis](#jaky-tvar-ma-slovo-o-samote-popisky)); a záměna začátku mezi stránkami nevysvětlí nic navíc (I29).

Pravidlo vidí jen znak před slovem, které je v textu běžné. Kdyby za znakem stálo slovo, které jinde není, test to nepozná.

**Soubory:** `scripts/label_first_glyph.py`, `data/label_first_glyph_run.txt`, FAKTA I34


### Co vidí v lázních člověk z roku 1450? (šest čtenářů naslepo)
Námět RemoteFox: subagent bez informací z projektu, s rámcem „žiješ v roce 1450 s tehdejším poznáním světa“. Šest čtenářů s různým řemeslem a krajem (lazebník, lékař, apatykář, hvězdář, alchymista, porodní bába) dostalo dvacet listů lázní zamíchaných, pod náhodnými jmény a se zakrytým číslem listu. Měli popsat, co je nakresleno a dá se spočítat, říct, co je to za knihu, seřadit listy a napsat tři věci, které by musely platit o písmu. Malý pokus na zkoušku formy.

**Výsledek:** **popis kreseb je opakovatelný, výklad se sbíhá ke dvěma čtením známým z literatury a předpovědi o písmu nic nového nedaly.**

- **Počty:** počet postav na listu se u šesti čtenářů liší nejvýš o jednu na 16 listech z 20; barva vody stejně na 18 z 20. Je to šest běhů téhož modelu, proti skenu nekontrolováno.
- **Pořadí neměřeno:** čtenáři složili pořadí z proužku protější strany na okraji snímku a z prosáklé barvy (11 až 17 sousedství z 19 jako ve vazbě), ne z děje.
- **Čtení:** lázně pro ženy, nebo podobenství vnitřku těla či destilace; všem chybí muž, oheň, nářadí a bylina.
- **Slovo podle barvy vody:** tři slova jsou na všech sedmi zelených listech a třikrát řidší na čtyřech modrých (`chckhy`, `dy`, `okar`); náhodné rozdělení týchž listů dá aspoň tři v 7,5 % případů a barva jde z části s archem.
- **Nápisy:** že se nápisy na f75v neopakují, neplatí (6 z 36 slov dvakrát); že se vracejí na f84r, platí jen pro obecná slova (`okedy`, `okoly`).

`scripts/readers_1450.py` → `data/readers_1450_run.txt`; čtení v `data/readers_1450/`; [dokument](docs/pozorovani/lazne_ctenari_1450.md); `docs/FACTS.md` I30.


## 16. Rešerše

### Aljamiado a směr čtení
Hledání vyvracející studie a návrhů.

**Výsledek:** **platí.** Vyvracející studie nenalezena; návrh je jen na osobním blogu. Parisel 2026: uvnitř slov struktura zprava doleva, na hranicích zleva doprava.

**Soubory:** `docs/log.md`

### Záchytné body a priorita nálezu na hranici slov
Měsíce na zodiaku, f116v, určené rostliny, co je už publikované.

**Výsledek:** **platí.** Názvy měsíců jsou pozdější ruka, severní francouzština; f116v a poznámky k barvám ukazují na německy mluvícího přispěvatele. Jev na [hranici slov](PROPERTIES.md#seam-between-words) je publikovaný; nové je měření uvnitř téhož jádra a kalibrace.

**Soubory:** `docs/reserse/anchors.md`, FAKTA J

### Která nářečí mají všechny rysy?
Šest rysů hranice a konců slov u 17 románských variet.

**Výsledek:** **platí.** Žádná varieta nemá všechny; rysy se dělí podél linie La Spezia–Rimini.

**Soubory:** `docs/reserse/dialect_survey.md`, FAKTA J

### Literatura k pořadí slov
Je [nulový zisk slova](EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) nový?

**Výsledek:** **platí.** Jádro je publikované (Reddy & Knight 2011, Rozanova & Temerev 2026); naše je held-out test na celé slovo a kontroly.

**Soubory:** `docs/reserse/word_order_literature.md`

### Literatura k nálezům z 1. 10.
[Arch](EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu), [přechod A→B](EXPERIMENTY_do_2026-10-29.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che), slova jako slabiky, koncovky, mezery, popisky, gallows, zkratky.

**Výsledek:** **platí.** Většina je známá (Layfield & Davis 2026, Zandbergen, Stolfi, Tiltman, Ponzi). Nové je šíře srovnání a test [gallows jako oddělovače](EXPERIMENTY_do_2026-10-29.md#je-vysoky-znak-skutecny-oddelovac-slov).

**Soubory:** `docs/reserse/literatura_2026-10-01.md`, FAKTA O

### Páry rostlin v literatuře a určení rostlin
Seznam párů farmacie ↔ herbář a botanická určení herbářových stránek.

**Výsledek:** **platí.** 38 publikovaných párů, 9 silných. Určení: 124 stránek, shoda silná u 13 a střední u 24; středověká jména jsou z paměti agenta, neověřená.

**Soubory:** `docs/reserse/pharma_herbal_matches.md`, `docs/reserse/plant_identifications.md`

### „Hlavně proč“: dobové obdoby postupu
Rozbor agenta-historika: Lullovy kruhy, Giovanni Fontana, paměťová slova, knihy losů.

**Výsledek:** **slabé.** Údaje jsou z paměti agenta, neověřené. K čemu text byl, z něj vyčíst nejde.

**Soubory:** `docs/archiv/hypotezy_agenti/historik.md`, `docs/log.md`

### Úvahy z první noci bez měření
[Podvrh pro Rudolfa II.](docs/archiv/HYPOTEZY_2026-10-13.md#podvrh-pro-rudolfa-ii) (pergamen je starší); „nesmysl nikdo nekoupí“; šifra podle tabulky by nebyla plynulá.

**Výsledek:** **otevřené.** Datování je vnější fakt. Úvaha proti textu bez obsahu neplatí jako závěr: [postup bez čitelného obsahu](HYPOTHESES_2026-10-29.md#procedure-without-readable-content) je dnes jedna z možností ve hře.

**Soubory:** `docs/log.md`, `HYPOTHESES.md`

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
- `scripts/facts.py`: síto faktů.
- `scripts/lm_gain.py`: návaznost slov a čtení srovnávacích textů.

Generované stránky: `scripts/part_catalog.py` ([katalog částí slova](docs/gramatika/KATALOG.md)), `scripts/parallels.py` ([paralelní místa](docs/gramatika/PARALELY.md)), `scripts/label_pages.py` ([popisky](docs/popisky/PREHLED.md)), `scripts/gen_e.py recipe` ([návod pro písaře](docs/gramatika/navod_pisare.md)), `scripts/corpus_table.py` (přehled srovnávacích textů). Prezentaci staví `uv run python scripts/build_site.py` z kořene projektu; po změně dokumentů se pouští znovu.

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
