## 5. 10. 2026, noc: popisky, řádek, zbylá vyloučení

RemoteFox šel spát s tím, že do rána je volná ruka. Čtyři úlohy běžely souběžně, každou dělal jeden subagent a výsledky se zapisovaly po kontrole.

### 4. 10. 23:49 · Stojí stejný popisek u stejné věci? Všech 121 opakovaných popisků očima (`scripts/label_crops.py`, `docs/pozorovani/popisky_opakovane.md`; FAKTA I28; otázka RemoteFox, prohlédl subagent)
- 121 slov, 357 výskytů; výřez u 331, bez výřezu 18 (12 na růžicích), osm na f66r viděno jen na celé stránce.
- úplně jiné věci 75 slov (62 %), stejný druh 28, podobné 4, nejde poznat 14; u slov s třemi a více výskyty úplně jiné věci 39 ze 45.
- ze 28 slov „stejný druh“ je 17 jen v zodiaku; 5 u nahé ženy v zodiaku i lázních, 3 u kořenů, 1 u hvězdy.
- stejná věc jen `dar` na f99r a f99v (týž kořen na líci a rubu).
- u jednoho druhu podle přepisu 36 slov, po zamíchání 21,4 ± 3,9 (zamíchání nedrží oblibu stránky).
- na jedné stránce u dvou různých věcí: `oky` f99r, `okeody` f102v1, `daldy` a `dal` f75v.
- dvojic „stejné slovo, jiná věc, jiná stránka“ 275 u 70 slov: postava × rostlina 79, postava × růžice 42, postava × pás diagramu 35, postava × voda 29.
- → jména věcí to nejsou; mezi obecnými slovy a klíčem podle stránky oči nerozhodnou, stejné slovo u dvou věcí na téže stránce mluví spíš pro obecná slova.

### 5. 10. 00:12 · Jsou popisky jména věcí zapsaná klíčem podle stránky? (`scripts/label_key.py`, `data/label_key_run.txt`, `docs/pozorovani/popisky_klic.md`; FAKTA I29; námět RemoteFox, spočítal subagent)
- zodiak, koncovka na stejném místě dvou stránek při nejlepším pootočení a směru: 1,606 proti 1,595 ± 0,013 bitu (+0,9); 34 dvojic stránek, 923 míst, 200 zamíchání uvnitř prstence. Zasazený klíč +48,9 (permutace) a +60,9 (krok po kruhu); při 70 % popisků +8,2 a +2,1; při 50 % +0,7 a +1,4. Když každý prstenec začíná jinde, +5,9 a +6,7 jen při 100 %.
- ostatních šest rysů, obě zarovnání: −1,7 až +1,0.
- jedna záměna koncovky mezi dvěma stránkami, zodiak: zisk 0,281 proti 0,314 ± 0,021 (−1,6); zasazený klíč +46,7 a +40,2, při 50 % +9,2 a +7,2, při 25 % −2,0 a +0,5. Všech 43 stránek: koncovka −2,5, začátek −6,1, vysoký znak −2,5; stejných slov 367 proti 300.
- míra z H17 na popiscích: zodiak −1,3, farmacie +0,7; zasazený klíč +0,1 a −0,6, tedy bez síly.
- 40 párů rostlin: pořadí vlastní herbářové stránky 0,499 psané, 0,509 s volnou koncovkou, 0,443 s volným vysokým znakem (p 0,09); kontrola najde 10 pravých párů ze 40 v 98 %, 5 ve 22 %. Pět silných párů 0,261 (p 0,023).
- stránky sdílející popisek: stejný oddíl +3,0 (uvnitř oddílu −2,2), ostatních sedm vlastností do ±2,3; sdílení 377 proti 432,8 ± 15,8.
- sdílená slova v textu: medián 14 výskytů, 8 % v textu není; slova z jedné stránky medián 0, 60 % není.
- obliba koncovek stránky v popiscích: korelace +0,127 (+2,4); slova vytažená z textu stránky +0,343 ± 0,060; lázně +0,29 proti +0,33, zodiak −0,08 proti +0,31.
- dvě chyby opravené během práce: nula u záměny napoprvé vyráběla zdvojená slova; kontrola u obliby stránky srovnávala slova s textem, ze kterého byla vylosována (+0,57 místo +0,34).
- → klíč podle stránky nad částí slova se společným seznamem věcí není; klíč nad celým slovem test nevidí; sdílené popisky vypadají jako obecná slova.

### 5. 10. 00:35 · Drží čtyři vyloučení šifer i po rozdělení slitých slov? (`scripts/recheck_exclusions.py`, `data/recheck/`, `docs/pozorovani/vylouceni_po_rezu.md`; spočítal subagent)
- přečtená slova: podoba B 23 188 psaný, 27 786 opatrně, 28 975 volně; ruce 1 / 2 / 3: 10 481 / 10 806 / 11 703 → 11 915 / 12 783 / 14 265 → 12 423 / 13 238 / 14 907.
- E8, B, vedle sebe / pod sebou (mbit): 178 / 20 → 372 / 40 → 435 / 39; latina 207 / 4, latina po sloupcích 8 / 166.
- E15, posun 0, celé slovo, A / B (bity): 0,002 / 0,003 → 0,001 / 0,008 → 0,001 / 0,006; 517 textů po sloupcích 5 % 0,068, medián 0,186.
- E7, B, vzdálenost 1 / 2 / 3 / 4 (mbit): 138 / 23 / 10 / −1 → 283 / 38 / 3 / −3 → 332 / 41 / 12 / −4; zamíchaný v řádku 8 až 25; bez odříznutých kusů 141 / 22 / 12 / 4. Stará čísla 146 / 45 / 33 se přesně nezopakovala (míra postavená znovu, původní skript není).
- A10: skoro jisté znaky 9,6 % ve všech třech podobách (po písmenech EVA 8,7 %); bity na znak 2,12 → 2,06 → 2,08; `i` / `n` / `q` 0,03 / 0,20 / 0,30 → 0,03 / 0,21 / 0,28 → 0,07 / 0,24 / 0,30.
- hesla ve zkratce, návaznost jader: rukopis B 0,003 → 0,011 → 0,012; šifra jak zapsaná nejméně 0,009, medián 0,047; obojí opatrně rozříznuté: šifra 0,084 / 0,150, šifra se zamíchanými slovy 0,007 / 0,065; volně 0,106 / 0,164 a 0,089 / 0,138; bez odříznutých kusů rukopis 0,003, šifra 0,005 / 0,040, zamíchaná 0,000.
- H17, přesunuto koncovek, ruce 1 / 2 / 3: 0 / 0 / 0 → 2 / 5 / 2 (z −0,2 / +1,3 / −0,8) → 2 / 5 / 3 (z +0,8 / +4,7 / +7,9); zisk nejvýš 0,104, zasazené pootočení 3,4 až 5,2 (z +112 až +737); bez odříznutých kusů 0 / 0 / 3.
- H17, stránky bez kreseb, ruka 3: z −0,0 → +10,7 → +8,5; bez kusů +3,9; přesouvá se `al` ↔ `am`.
- → přeskládání a výplň drží; hesla drží jen mezi plnými slovy, s kusy test nemá sílu; klíč po arších jako přejmenování sady drží, ale po řezu si pár podobných koncovek mění místa.

### 5. 10. 01:12 · Řádek jako jednotka: místo slova, konec řádku, kontrola k mřížce (`scripts/line_unit.py`, `data/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`; FAKTA A26 až A29, E23; spočítal subagent)
- výpis je složený ze tří běhů téhož skriptu (`place`, `end`, `grille`); plný běh trvá asi 45 minut a jako celek ověřený není.
- místo ~ část slova, očištěný korpus, ruce 1 / 2 / 3, bity nad slovy zamíchanými uvnitř řádku (60×): začátek 0,044 / 0,024 / 0,064, jádro 0,067 / 0,067 / 0,089, koncovka 0,064 / 0,060 / 0,090; bez prvního a posledního slova 0,017 / 0,006 / 0,006, 0,016 / 0,008 / 0,023, 0,007 / 0,006 / 0,016.
- poslední slovo: jednou 16,1 / 11,4 / 18,9 % (uvnitř 7,6 / 3,7 / 6,3 %), slité 18 / 34 / 38 % (uvnitř 9 / 15 / 18 %).
- druhé slovo se začátkem 33,2 / 48,4 / 37,1 %, uvnitř 48,3 / 56,4 / 49,0 %, předpověď ze švu 46,7 / 55,1 / 46,8 %; ruka 2: za prvním slovem se začátkem 43,7 %, bez něj 56,6 % (−3,7 odchylky; bez slitých slov 40,1 proti 59,8 %, −5,2); ruce 1 a 3 +1,2 a −0,4.
- kontrola místa: posun o 4 až 5 bodů −1,2 až +5,6 odchylky, o 11 až 18 bodů 5 až 16, o 24 až 35 bodů 28 až 65.
- konec řádku, označené konce: `am` 20×, `m` 18×, `ry` 12×, `im` 12×, `om` 10×, `ly` 5×, `ls` 5×, `an` 4×.
- zásahy poslední / předposlední slovo, očištěný: sejmutí 7,6 / 1,4 % (198 z 295 je `y`), záměna 8,9 / 1,4 % (`m` → `r` 146, `m` → `l` 115), doplnění 1,3 / 1,4 %, vše 15,7 / 3,5 %; ostatní korpusy 16,7 / 3,3, 16,4 / 2,1, 17,7 / 3,4 %.
- kontrola konce: sejmutí vráceno v 69 % (běžná slova 91 %); záměna zasáhne 52 %, správně vrátí 32 %.
- slova psaná jednou, poslední / uvnitř: očištěný 17,3 / 7,1 % (18,5 odchylky), po pravidlu 15,9 %, horní mez bez prahů 14,1 %; opatrně 8,4 / 3,8 %, volně 6,7 / 2,1 %; 61 % zbylých opatrný řez dělí (uvnitř 40 %).
- mřížka, bloky od druhého slova, N 8 až 12, rukopis v odchylkách nuly: zamíchaná stránka až +11,8; místo od začátku −0,3 až +5,3; a poslední slovo zůstává poslední −1,2 až +1,0; napříč rukou −3,1 až +0,2; bloky od prvního slova −2,4 až +1,1.
- kontrola mřížky: rukopis přeskládaný mřížkou 9 oken ve všech blocích +3,2 / +5,4 / −0,1 (opatrně) a +2,6 / +4,0 / +3,7 (volně); čtvrtinu a polovinu bloků test nevidí.
- → okraje řádku jsou zvláštní, vnitřek ne; na konci řádku se znak přidává nebo zaměňuje; signál mřížky po řezu byl místo slova v řádku.

### 5. 10. 01:35 · Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku? (`scripts/machines_selfsync.py`, `data/machines_selfsync_run.txt`, `docs/pozorovani/stroj_samosrovnani.md`; otázka RemoteFox, spočítal subagent)
- 110 běhů: 11 strojů × 10 textů, 20 000 slov, 36 měr, čtyři korpusy; asi 50 minut.
- měr v rozsahu (psaný / očištěný / opatrně / volně): N0 zásoba tvarů bez stavu 12 / 14 / 14 / 16; D1 kotouč celých slov 16 / 16 / 16 / 16; P1 začátek podle posledního znaku 15 / 14 / 18 / 21; P1x bez návratu do klidu 14 / 13 / 17 / 19; P2 se sléváním 16 / 14 / 17 / 22; L1 dvojice písmen 10 / 12 / 13 / 16; M2 nomenklátor 12 / 11 / 17 / 18; W2 heslo pro slovo 11 / 9 / 11 / 13; P3 na přeskáčku 17 / 15 / 20 / 23; P4 na přeskáčku a slévání 19 / 16 / 21 / 23; P1s zamíchaný vstup 17 / 17 / 20 / 22.
- šev (bity): N0 0,021, D1 0,012, P1 0,355, P1x 0,356, P2 0,349, P3 0,346, P4 0,336, W2 0,724; rukopis 0,245.
- přes konec řádku (mbit): N0 18,5, P1 31,3, P1x 337, P3 1,9, P4 5,1; rukopis 4,9.
- různých slov / jednou: N0 923 / 35 %, P1 1 471 / 41 %, P2 1 751 / 48 %, P4 1 934 / 52 %, W2 2 658 / 60 %; rukopis 1 807 / 65 %.
- návaznost slov: N0 1,12, P1 1,19, P3 0,039, P4 0,036, P1s 0,005; rukopis 0,005.
- čtení zpět: 100 % písmen (N0, D1, P1, L1, P3), 98,7 % P2, 99,1 % M2, 96,6 % P4, 89,4 % W2; poškozený znak 1,04 až 1,08 jednotky.
- O2 a O10: slovník 911 a 1 153, slova jednou 14 a 26 %, deset nejčastějších slov 5,7 % proti 23 %, vazba kusů 0,025 proti 0,33, obliba koncovek 2,8 mbit proti 169, šev 0,106.
- okraj řádku u stroje: začátek nebo vysoký znak u 53 % prvních slov proti 62 % vnitřních; rukopis 88 % proti 59 %.
- předpovědi v hlavičce skriptu, dvě nevyšly (kotouč celých slov šev nedá; první slovo řádku má začátek méně často).
- → šev a jeho přetržení na konci řádku padají z postupu samy, když stav mění začátek slova; pořadí řeči, slova psaná jednou a obliba archu ne.

### 5. 10. 01:50 · Nezávislá recenze tří nočních výsledků (`docs/pozorovani/recenze_2026-10-05_a.md`; recenzoval subagent, čísla „přepočet“ jsou z jeho malých výpočtů, ne z výpisů)
- popisky, sdílení mezi stránkami 377 proti 433 ± 16: vlastnost nuly (rozdává i opakování uvnitř stránky); nula, která nechá slova stránky různá, dá 377,0 ± 0,0. Uvnitř stránky se popisek opakuje 35× proti 17,6 ± 3,8 (+4,6), uvnitř oddílu 23,2 ± 3,6 (+3,3).
- popisky, záměna části slova −1,6 až −6,1: mezi nestejnými dvojicemi −0,8 až −2,0; zasazená kontrola jen pro koncovky v zodiaku.
- popisky, obliba stránky: popisky +0,106, slova `ok-`/`ot-` z textu +0,200 ± 0,028, libovolná slova +0,310; popisků na `ok-`/`ot-` je 38 %.
- zodiak, zasazený klíč při 70 %: pět opakování +7,4 až +14,1 (permutace +8,4 až +15,8), při 60 % +2,0 až +8,2; původní „+2,1“ bylo jedno nešťastné losování.
- konec řádku: označený konec má 30,8 % posledních slov a 8,6 % předposledních; „opravitelné“ poslední / předposlední / uvnitř: `m` 48 / 56 / 42 %, `ly` 80 / 72 / 59 %, `ry` 78 / 90 / 54 %; plané zásahy se společnou referencí 4,4 % místo 3,5 %; kontrola konce se znovu neučí a měří vratnost, ne nalezení.
- druhé slovo řádku: okraj proti zvyku ruky −6,2 / −7,3 / −5,6 bodu u rukou 1 / 2 / 3; závislost u ruky 2 přežije míchání uvnitř stránky (−3,8; bez slitých −5,1).
- vnitřek řádku na místech 4 až n−3: 30 čísel, největší +2,9.
- klíč po arších po řezu proti 200 náhodným půlkám z celých stránek: volný řez ruka 2 drží (0 z 200), ruka 3 2 % (asi +3,4 místo +7,9), stránky bez kreseb ruka 3 1 % (asi +3,8 místo +10,7 a +4,9 místo +8,5).
- obstálo: zarovnání v zodiaku a jeho nula; opačná kontrola; vnitřek řádku prázdný; sejmuté `y` stojí ve všech 198 případech za `l` (113) nebo `r` (85); přebytek slov psaných jednou; čtení mřížky −1,2 až +1,0; že se rozdělený text opravdu četl.
- → žádný ze tří hlavních závěrů nepadá; opraveny dvě věty (sdílení popisků, co měří pravidlo konce řádku) a čtyři zeslabeny.

### 5. 10. 02:13 · Nezávislá recenze systému měření a výsledků ze 4. 10. (`docs/pozorovani/recenze_2026-10-05_b.md`; recenzoval subagent)
- projde rukopis vlastními rozsahy: B a půlky 36 z 36 z definice; jazyk A proti rozsahu B 24 / 23 / 18 / 17 (psaný / očištěný / opatrně / volně), ruka 1 24 / 23 / 19 / 17; mimo vzorek B1 → B2 23 / 25 / 27 / 25, B2 → B1 26 / 28 / 21 / 21, ruka 2 ↔ ruka 3 26 až 29.
- po opravě a přidání čtvrtin B (`metrics.held_out`): B2 proti rozsahu z B1 23 / 25 / 26 / 25; B1 proti rozsahu z B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- chyba: text stroje se neslučoval (`t`, `sh`, `ii`, `cth`), korpus ano; po sloučení na 13 textech sedmi strojů S1 17 → 14, 18 → 14, 17 → 12; S4 19 → 15; kontrola 11 → 9; Naibbe s opisem 19 → 19; „slov známých z B“ u S1 0,82 místo 0,48.
- `summary`: medián dostával NaN u osmi strojů (míra „jednou: začátek řádku“); „různých slov v 10 000“ nemělo pevnou délku (B2 má 9 504 slov).
- A20: rozptyl po stránkách uvnitř jedné ruky 2,0 až 3,1 (texty medián 3,5), ne 4,6; v textu ze zasazených překlepů spadne do třídy „dvě slova vzorce“ 68 % (rukopis 45 %).
- A25: `q`/`o` na začátku řádku 30 % proti 39 % uvnitř; `d`/`y`/`s` 45 % proti 12 %.
- C10: proud slabik s 3 až 10 % náhodně slitých sousedů: 48 až 64 % jednotek jednou, růst 1,41 až 1,60krát; opakované dvojice 1,7 až 2,1 proti 1,13.
- A21: u `t` a `p` pravidlo zasáhne uvnitř řádku v 53 a 77 %, na začátku v 72 a 84 %; u odstavce 53 % proti 40 %.
- A23: náhodný znak dá 0,03 až 0,08 bitu vazby na začátek slova, rukopis 0,447 (obstálo).
- opraveno v kódu: sloučení variant u strojů po vrstvách, medián bez NaN, slovník na prvních 9 000 slovech, čtvrtiny B v tabulkách; stroje se měří znovu.
- → počet měr v rozsahu se má číst proti stropu 21 až 28, ne 36; návod pro písaře je počtem k nerozeznání od druhé půlky rukopisu.

### 5. 10. 03:29 · Stroj se samosrovnáním, druhé kolo (`scripts/machines_selfsync.py`, `data/machines_selfsync_run2.txt`, `docs/pozorovani/stroj_samosrovnani.md`; spočítal subagent)
- první pokus o běh spadl, protože se pod ním změnil `scripts/metrics.py` (oprava po recenzi); puštěno znovu proti novým tabulkám. Výpis je ze dvou volání (P4 až P11, pak P12 až P14). Srovnávací řádky jiných strojů jsou ze starého běhu.
- měr z 36 (psaný / očištěný / opatrně / volně): P4 19 / 16 / 21 / 23; P5 19 / 15 / 21 / 23; P6 19 / 15 / 21 / 23; P7 10 / 9 / 16 / 16; P8 13 / 12 / 17 / 15; P9 10 / 10 / 15 / 15; P10 12 / 10 / 18 / 17; P11 13 / 10 / 15 / 17; P12 12 / 9 / 16 / 12; P13 14 / 12 / 16 / 18; P14 12 / 9 / 16 / 13.
- první / druhé slovo řádku / uvnitř se začátkem: rukopis 88 / 48 / 59 %; P4 54 / 62 / 63 %; P5 70 / 63 / 62 %; P6 100 / 63 / 62 %.
- jednou: začátek řádku proti vnitřku: rukopis 2,43; P4 1,23; P5 0,82; P6 1,22.
- obliba koncovek (mbit): rukopis 169 (76 až 224); P4 36; P7 176; P8 78; P10 30; P12 69. Arch → zadní kus: rukopis 0,123; P7 0,168; P8 0,062. Slovo ob jedno u P7 2,53 proti 2,47.
- z různých slov jednou: rukopis 65,8 %; P4 52,5 %; P7 56,9 %; P8 50,3 %; P10 54,5 %; P12 53,5 %.
- čtyři jádra: rukopis 54 %; P4 až P6 40 %; P7 až P11 25 až 26 %; P12 až P14 26 až 30 %. Různých slov v 9 000: rukopis 1 732; P4 1 833; P7 2 927.
- téma: vlastní opakovaná slova P4 0,097, P7 0,259; vázaná na úsek 1,25 a 1,38; rukopis 0,016 a 1,10.
- konec řádku u stroje: `m` na konci posledního slova 2,5 % (rukopis 18,6 % proti 0,6 % uvnitř); jednou 7,1 % proti 6,9 % (rukopis 20 % proti 8 %).
- čtení zpět 96,6 až 98,9 % písmen; poškozený znak 1,23 až 1,31 jednotky.
- předpovědi: šest nevyšlo (mj. zisk slov jednou u listu na arch 4,4 bodu místo 8 až 12; P6 nedá slova jednou na začátku řádku).
- → obliba archu z listu na arch padá sama a přesně, ale za cenu četností slov; slova psaná jednou a okraje řádku z postupu nepadají.

### 5. 10. 03:32 · Přidává se na konci řádku znak, nebo tam stojí jiná slova? (`scripts/line_end_shift.py`, `data/line_end_shift_run.txt`; FAKTA A30; test, který chyběl podle recenze)
- očištěný korpus, 2 513 řádků aspoň šesti slov bez prvních řádků odstavců, 23 504 slov; nula = slova zamíchaná uvnitř řádku, 100×.
- `m` za `r` nebo `l`, 88 rodin, na 1000 slov, poslední / předposlední / uvnitř: rodina 270,2 (+0,1) / 278,6 / 274,9; tvar na `-m` 114,2 (+38,3) / 15,1 / 5,6; tvary na `-r`, `-l` 156,0 (−11,0) / 263,4 / 269,3; podíl `-m` v rodině 0,423 / 0,054 / 0,020.
- `y` za `l` nebo `r`, 139 rodin: rodina 205,7 (−7,7) / 280,1 / 281,6; s `y` 55,3 (+25,1) / 9,2 / 5,8; bez 150,4 (−13,0) / 271,0 / 275,8.
- obě změny, 227 rodin: rodina 328,3 (+4,8) / 297,7 / 291,7; pozměněné 169,5 / 24,3 / 11,4; obyčejné 158,8 / 273,4 / 280,3.
- po rukách, rodina `m` poslední / uvnitř: ruka 1 232 / 320 (−4,4), ruka 2 252 / 249 (+0,6), ruka 3 229 / 222 (+0,5).
- → `m` na konci řádku je záměna (přibude, kolik ubude); slova na `-ly`, `-ry` stojí na konci řádku z větší části navíc.

### 5. 10. 05:37 · Stroje proti čtyřem tabulkám, druhý běh po opravě (`scripts/metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/summary_run.txt`; první běh v `data/metrics/machines_unmerged*`)
- 822 běhů, 68 strojů a 5 kontrol; text stroje se po vrstvách slučuje ve volných variantách jako korpus; slovník na prvních 9 000 slovech; běh přerušen jednou dvouhodinovým limitem a navázán.
- kus rukopisu proti rozsahu z jiného kusu (psaný / očištěný / opatrně / volně): B2 proti B1 23 / 25 / 26 / 25; B1 proti B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- návod pro písaře 25 / 25 / 29 / 30 (dřív stejně); Naibbe 19 / 18 / 16 / 17 (stejně); Naibbe s opisem 20 / 18 / 17 / 16 (stejně).
- S1 15 / 15 / 15 / 14 (dřív 18 / 18 / 17 / 15); S5a 17 / 19 / 14 / 15 (18 / 19 / 13 / 15); S7 16 / 15 / 12 / 13 (20 / 20 / 15 / 15); S4 14 / 16 / 13 / 13; S8 16 / 16 / 13 / 15.
- M7 A 10 / 9 / 8 / 6, M7 B 10 / 10 / 8 / 8; M6 A 12 / 10 / 10 / 15, M6 B 15 / 16 / 9 / 12, M6 C 14 / 15 / 11 / 13; O2 10 / 11 / 7 / 9, O10 10 / 10 / 8 / 11; G1 9 / 8 / 12 / 11.
- zamíchaná písmena 9 / 11 / 16 / 17 (dřív 11 / 12 / 18 / 17); S1 se zamíchaným vstupem 13 / 17 / 15 / 13.
- všech 68 strojů, nejméně / medián / nejvíc: 3 / 10 / 20, 3 / 10 / 19, 3 / 10 / 17, 3 / 11 / 17.
- padá nejčastěji (jak je psán, z 68): slova jednou 67, `qok` po `-y` 67, `ok` po `-n` 67, `ch` s předponou 67, jednou na začátku řádku 67, koncovka → další jádro 65, vazba přes mezeru 63.
- → typický stroj má polovinu měr proti kusu rukopisu; nejlepší šifry jsou o 3 až 9 měr níž; návod pro písaře se počtem od kusu rukopisu nepozná.

### 5. 10. 05:48 · Jaký strop má škála měr: stejnorodý vzorek proti jiné části rukopisu (`scripts/metrics.py tables`, `summary`; `data/metrics/summary_run.txt`)
- širší rozsahy z víc kusů (B, půlky, čtvrtiny; nejmenší až největší hodnota ± 5 %) nepomohly: půlka a její čtvrtiny proti druhé půlce 14 až 24 měr z 36.
- B po stránkách střídavě (83 stránek; sudé 11 354 slov, liché 11 730): liché proti rozsahu ze sudých / sudé proti rozsahu z lichých 35 / 35 (psaný), 34 / 32 (očištěný), 34 / 33 (opatrně), 30 / 34 (volně).
- liché stránky proti rozsahu B z tabulky (B, B1, B2): 36 / 36 / 36 / 36.
- pro srovnání: B2 proti rozsahu z B1 23 / 25 / 26 / 25; B1 proti B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- do tabulek přibyly vzorky sudé, liché a čtvrtiny po stránkách; stroje se znovu neměřily (rozsahy pro ně se nezměnily).
- → strop 36 platí pro vzorek téhož textu; 21 až 28 je vzdálenost dvou částí rukopisu (jiná ruka a oddíl), ne šum škály.

### 5. 10. 11:42 · Galerie: stránka pro každý obrázek, zpětné odkazy a původ (`scripts/build_site.py`, `scripts/label_pages.py`; napsal subagent, ověřeno v hlavní relaci)

Není to měření, je to úprava stavby webu. Důvod: čtenář narazí na obrázek a neví, co to je a kde se vzal.

- každý z 2 262 obrázků má stránku `site/g/i/<cesta>.html`; odkazy z textu, cesty v backtickách, automatické odkazy z názvů listů, náhledy v galerii i vložené obrázky vedou na ni. Odkaz na soubor obrázku je jen na ní („původní soubor“): 0 jinde, 2 262 tam.
- stránka obrázku: „Co to je“ (popisky z dokumentů), „Čím vznikl“ (skript podle tabulky `IMAGE_ORIGINS`, zápis v `EXPERIMENTY.md`, přehledová stránka složky), vazba na sken, „Použit v“ a „Zmíněn v“.
- vazba na sken podle listu v názvu souboru: 1 632 obrázků, po doplnění šesti listů ze skládaček do `SCANS` (f102v2 ověřen očima proti `c_102v_part_2`; f90v1, f90v2, f94v, f95r1, f95r2 podle jména jediného skenu) 1 658. Bez skenu 5: f85r1 (2), f85r2, f86v3, f86v4; skládačka 85/86 má čtyři skeny a který panel je který, nebylo ověřeno.
- `data/scans/gothic` je jiný rukopis (Lipsko, UB Ms 758), nepřiřazuje se. `data/scans/hires` má stejná jména jako skeny a je označen „jiná kopie skenu“.
- pod každým vloženým obrázkem v dokumentu je řádek popisku (1 446 míst).
- původ není zapsán u: `images/znacky` 42, `images/sanskrt` 38, `images/paralely` 28, `images/opravy` 27, `images/cisla` 20 z 22, `images/ocima` 12, `images/glyphs` 11 ze 120, `images/` 4.
- stavba 17,3 s před, 18,0 s po (3 021 stránek místo 759); kontrola rozbitých odkazů dostala mezipaměť, ověřena třemi nastrčenými rozbitými odkazy (našla všechny tři).
- → hotovo; zbývá doplnit původ osmi složek a skeny skládačky 85/86.
- dodatek téhož dne: stránka skenu má pod obrázkem přepis svých listů (`data/ZL3b-n.txt`, řádky s označením). 227 listů přepisu, 220 má sken, 197 skenů z 215 má text; bez skenu f69v, f85r1, f85r2, f86v3 až f86v6.
- polohy textu na skenech uložené nejsou: `data/scans/lines.pkl` má 3 782 narovnaných řádků ze 76 listů bez souřadnic na skenu; polohy mají jen popisky (`data/labels/*.json`).

### 5. 10. 13:21 · Polohy řádků písma na skenech a vrstva s přepisem (`scripts/line_boxes.py`, `data/line_boxes/`, `data/line_boxes_run.txt`, `data/line_boxes_control_run.txt`; `scripts/build_site.py`; napsal subagent, ověřeno v hlavní relaci)

Není to měření rukopisu, je to pomůcka pro čtení skenů: po najetí na řádek nebo popisek se ukáže přepis.

- popisky: polohy z `data/labels/*.json` (48 listů, 878 popisků); číslo popisku je n-tý lokus druhu `L` s aspoň jedním čitelným slovem. Proti `docs/popisky/<list>.md` strojově ověřeno na f78r, f99v, f72r2, f89r1 a fRos, 0 neshod.
- řádky: detekce pásů inkoustu na skenu zmenšeném na 1500 px, míry ve výškách řádku; počet řádků z přepisu do detekce nevstupuje. Párování shora dolů s lokusy `P`.
- kontroly, jedno pravidlo pro všechny skeny: (1) počet pásů = počet lokusů `P` listu; (2) délky pásů sedí na počty znaků (žádný řádek mimo o víc než 0,3 nejdelšího, r ≥ 0,6); (3) mezi sousedními řádky odstavce není místo na další řádek.
- výtěžek z 220 listů: 68 prošlo (1 550 lokusů), 99 ne (88 počtem, 11 délkou), 53 nezkoušeno (26 víc listů na snímku, 19 bez odstavcového textu, 6 sloupce, 2 kruhový text). Ruka 1 35/98, ruka 2 14/35, ruka 3 13/26, ruka 5 5/7.
- zasazená chyba (řádek ubraný a jiný dvakrát, počet sedí): chyceno 1 234 z 1 360 (91 %); u jediného posunutého řádku 85 %.
- očima: subagent 9 prošlých listů (f76r, f108r, f105r, f78v, f3r, f35v, f33r, f66r, f80r), hlavní relace f79r a f20v. Párování sedí u všech; vady jen na koncích pásů (chybí první nebo poslední slovo, pás zasahuje do kresby). f78r neprošel délkou, ačkoli řádky sedí (planý poplach).
- neověřeno: chování vrstvy v prohlížeči (poloha rámečku, dotyk, úzká obrazovka); čteno jen z HTML.
- vedlejší: kde detekce našla míň řádků než přepis (f103r 53/54, f112v 46/47, f116r 49/50, f25r 6/7, f27r 12/13, f28v 8/9, f37v 22/23, f42r 22/23, f9v 11/12; f32r 17/19, f58v 37/39, f8r 19/21, f75r 50/53), nikdo ručně neprohlédl. Přebytky jsou chyby detekce (kresby, hvězdy), ne údaj o rukopisu.
- → hotovo pro 68 listů; zbytek v `TODO.md`.

### 5. 10. 13:39 · Šest čtenářů z roku 1450 nad lázněmi (`scripts/readers_1450.py`, `data/readers_1450_run.txt`, `data/readers_1450/`; `docs/pozorovani/lazne_ctenari_1450.md`; FAKTA I30; šest subagentů)

Námět RemoteFox: subagent bez informací, jen obrázky, a otázka „žiješ v roce 1450, co tohle pro tebe znamená?“. Zkouška formy na lázních.

- šest řemesel a krajů; 20 listů f75r až f84v zamíchaných, náhodná jména, zakryté číslo listu.
- počet postav: šest čtenářů se shodne na jednu postavu u 16 listů z 20 (liší se f75v, f84r, f82r, f78r); barva vody stejně u 18 z 20.
- pořadí: 11 / 14 / 16 / 16 / 16 / 17 sousedství z 19 jako ve vazbě, ale složeno z proužku protější strany na okraji snímku a z prosáklé barvy; všichni to sami napsali. → pořadí tenhle pokus neměří; příště oříznout snímky.
- čtení: lázně pro ženy, nebo podobenství těla (lékař, bába) či destilace (apatykář, alchymista); stejné námitky u všech (žádný muž, oheň, nářadí, bylina).
- předpověď „slovo podle barvy vody“ (čtyři čtenáři, stejné listy): `chckhy` 19,7 proti 6,5 na tisíc, `dy` 13,2 proti 4,3, `okar` 11,3 proti 2,9; náhodné rozdělení 7 ku 4 dá aspoň tři slova v 7,5 % z 2000; zelené listy na arších M.1 a M.4, modré M.2, M.2, M.3, M.1.
- předpověď „nápisy f75v jsou různé“: neplatí, 6 z 36 slov dvakrát. „Vrátí se na f84r“: `okedy`, `okoly`.
- → jako zdroj hypotéz slabé, jako zdroj spočitatelného popisu kreseb použitelné.

### 5. 10. 13:46 · Třetí nezávislá recenze: dávky z 3. 10. (`docs/pozorovani/recenze_2026-10-06.md`; subagent, jeden proces, malé přepočty ve scratchpadu)

- stojí: žádný stroj rukopis nevyrobí; S1 schová pořadí řeči mřížkou (bez ní návaznost 0,13 až 0,14).
- S1 a šev: 0,105 bitu (0,084 až 0,125 přes 50 textů), ruce 2 a 3 0,26 a 0,24; v jednotném měření 0,094 proti rozsahu B 0,221 až 0,277, mimo ve všech čtyřech korpusech. → věta „S1 splní šev“ byla špatně.
- kruh u S1 (dva texty, jeden tah): čtyři jádra 43 / 53 %, se zamíchaným pořadím políček 30 / 32 %, s náhodně otevřenými 20 / 21 %; šev 0,09, bez ohledu na předchozí slovo 0,001; různých slov 2 108, bez začátku 1 046 (rukopis 3 290 a 2 363). S1 nad zamíchanými slovy vstupu 13 / 17 / 15 / 13 měr, S1 sám 15 / 15 / 15 / 14.
- test periody: `period_run` skládá přes celý text jednou velikostí, zkouší jen N = 8, 12, 16…; archy S1 mají 300 slov. Skládáno od začátku archu: 10,5 až 33 při 16 arších na velikost (práh 12 projde 8 z 12 hodnot), zamíchané nejvýš 2,6; jedno ztracené slovo na arch 5,6 až 18,3; tři 2,2 až 10,9; 4 archy na velikost −3,6 až 13,2. Na rukopisu neběželo.
- míra „koncovka → další jádro“: nula míchá slova bloku přes všechna místa; s nulou držící první, vnitřní a poslední slovo A 0,030 → 0,054, B 0,082 → 0,112 (pět zamíchání).
- „splní čtyři míry na 50 textech“: medián; po textech 14 z 50, čtyři jádra 41,1 % proti hraně 40 %.
- neprověřeno: vnitřky strojů O, P, W (asi 4 100 řádků), `owed_tests.py` a T1 až T7, měření pořadí po arších.
- → opraveno 14 vět v `KARTA.md`, `SIFRA.md`, `HYPOTHESES.md`, `mechanismus.md`; do TODO: přepočítat míru s novou nulou, pustit test periody po arších na rukopisu.

### 5. 10. 14:00 · Konec řádku po kmenech: `m`, `ly`, `ry`, ruka 1, vrstva `ends` (`scripts/line_end_m.py`, `line_end_y.py`, `line_end_hand1.py`, `corpus.py`, `line_unit.py end`; výstupy `data/line_end_*_run.txt`, `data/line_unit_end_run.txt`; `docs/pozorovani/konec_radku_m.md`; FAKTA A28, A30 až A33; subagent)

- A30 nedrží, jak bylo psáno. Součet 270 / 275 reprodukován, ale po koncích (poslední / uvnitř, na tisíc): `-am` 135 / 5, `-ar` 52 / 68, `-al` 65 / 52, `-om` 25 / 2, `-or` 31 / 62, `-ol` 45 / 105.
- chí kvadrát vah přes 39 kmenů: rukopis 401; zamíchaný 48 ± 12; zasazená záměna 47 ± 11 (rukopis +32,8 odchylky); zasazená jiná slova 157 ± 33. Po rukou proti záměně +34,3 / +3,7 / +9,3, proti jiným slovům +14,1 / −0,7 / +2,0.
- bez prahu na běžné kmeny 382 / 327 (+6,3).
- `y`: rukopis 224, zasazené `y` 50 ± 10, jiná slova 83 ± 18; ruka 2 součty 282 / 279.
- uhodnout `r`/`l` (8 389 slov, bez jednoho): vždy častější 51,2 %, váženo kmeny posledních `m` „vždy r“ 55,7 %; rodina kmene 61,9 (váženo 58,4); kmen + stránka + znak před 63,8 (60,2). Jednostranné rodiny 10:1 rozhodnou 3,9 % slov na 93,1 %.
- vrstva `ends`: 3 915 posledních slov, 621 na `-m`, 381 označeno, 15 rozhodnuto; předposlední slovo 72 na `-m`, 55 označeno. 22 starých sloupců `tokens.tsv` beze změny; testů 14.
- slovník B s vrstvou: psaný 3 290 → 3 287, očištěný 3 058 → 3 055, opatrný 1 708 → 1 706, volný 1 317 → 1 316; podíl jednou se nemění.
- `-ly`, `-ry`: na tisíc okraj / konec odstavce / před kresbou / jinde 71 / 63 / 52 / 8; `-m` 172 / 89 / 27 / 8,5. Slovo před: +0,1 odchylky (zasazeno +11,2).
- ruka 1: `o`-kmeny konec / vnitřek 0,33 (83 % rodiny), `a`-kmeny 3,10; ruce 2 a 3 0,74 a 1,30, 0,43 a 1,50. Přepočet se složením jiné ruky: 0,82 a 0,58 (skutečnost 0,73).
- `line_unit.py end` po opravě: vše 17,7 / 4,7 % (dřív 15,7 / 3,5), záměna 10,8 / 2,5, A29 po pravidle 16,3 %.
- → záměna ani jiná slova z počtů nerozhodnuto; opraveny KARTA, VLASTNOSTI, FAKTA, EXPERIMENTY, TODO.

### 5. 10. 14:06 · Koncovky měnící strany obliby po řezu: obliba, nebo malý klíč? (`scripts/ending_swap.py`, `data/ending_swap_run.txt`; `docs/pozorovani/koncovky_strany_obliby.md`; FAKTA H17, A34; subagent)

- proč až po řezu: ruka 3, podíl koncovky stojící sama, psaný → opatrný: `al` 17 → 39 %, `am` 12 → 41 %, `ar` 16 → 37 %, `aiin` 16 → 34 %; shoda profilů `al`~`am` 0,962 (se sebou 0,972) → 0,993 (0,994).
- starý zisk, ruka 3 bez kreseb, opatrný: rukopis 0,062; zasazená obliba kusů (40 rozdání) 0,055 ± 0,018, nejvíc 0,104, `al` ↔ `am` „přesunuto“ ve 34 ze 40; zasazený klíč bez obliby 0,005 ± 0,008; stará nula (rozdané řádky) 0,005 ± 0,005 (+11,2), rozdané celé stránky 0,016 ± 0,022 (+2,1).
- společnost (místo v řádku, znak před, znak za), ruka 3 bez kreseb, opatrný, rukopis / zasazená obliba / odchylka / plný klíč: `al`/`am` −1,99 / −2,00 ± 0,06 / +0,2 / +72; `ar`/`am` −2,68 / −2,70 ± 0,06 / +0,4 / +94; `al`/`ar` −0,52 / −0,53 ± 0,02 / +0,7 / +67; `ol`/`or` −0,63 / −0,69 ± 0,04 / +1,3 / +33; `aiin`/`al` −0,46 / −0,49 ± 0,01 / +2,9 / +77; `aiin`/`ain` −0,09 / −0,10 ± 0,01 / +0,5 / +16.
- síla: ruka 3 od jedné stránky z dvanácti; ruka 2 od 10 až 20 % stránek; ruka 1 od 10 až 50 % podle dvojice.
- zbytky: 22 z 219 políček ≥ 3 odchylky nad zasazenou oblibou, 20 u ruky 2 (`ain`/`am` +6); `am` jinde než na konci řádku stojí na `dam` 9, `okam` 9, `chdam` 4, ne na `qokam` (2). Arch H2 ruky 3: `am` poslední 17 z 34.
- délka řádku: ruka 3 12,54 proti 12,44 slova na řádek; shoda podílu `am` s podílem posledních slov +0,39 / −0,31 / −0,53; ruka 3 bez posledních slov `al` ↔ `ar` zůstává (+5,3 / +7,1); ruka 2 bez posledních slov mizí, ale na `am` končí 6,0 % řádků v lázních (48 / 796) a 21,7 % jinde (86 / 396).
- → obliba slov; podezření z délky řádku vyvráceno; recenze neproběhla.

### 5. 10. 14:10 · Začíná písař za kresbou znovu jako na začátku řádku? (`scripts/drawing_restart.py`, `data/drawing_restart_run.txt`; FAKTA A35)

Otázka RemoteFox k fragmentovaným stránkám. Text odstavců, jak je psán; 3 957 řádků, 616 přerušených kresbou (`<->`).

- co do měření vstupuje: slov odstavců 35 075, popisky 1 199, kruhové 2 398, paprskové 354 (ty v měření nejsou). Po oddílech stránek / slov na stránku / přerušených řádků: recepty 25 / 465 / 0 %, text 6 / 379 / 0 %, lázně 19 / 323 / 8 %, farmacie 16 / 144 / 10 %, byliny 128 / 85 / 34 %.
- začíná na `d` `y` `s`: první v řádku 47,4 %, první za kresbou 50,3 % (744), uvnitř přerušených řádků 26,8 %, uvnitř všech 22,4 %, poslední před kresbou 37,2 %, poslední v řádku 28,1 %.
- po rukou, za kresbou / první v řádku / uvnitř týchž řádků: 51,9 / 46,5 / 28,9 (ruka 1, 520 slov); 45,3 / 45,2 / 22,4 (ruka 2, 161); 47,8 / 49,0 / 20,2 (ruka 3, 23).
- proti zamíchání uvnitř kusu řádku (200×): +6,5; +3,0; +5,5; +2,7.
- psané jednou: 22,2 / 18,7 / 10,5 %. Končí na `m`: před kresbou 2,9 %, konec řádku 15,6 %; na `ly`, `ry` 5,2 a 6,8 %.
- → začátek patří každému začátku psaní; do TODO: příznak přerušeného řádku v korpusu a vzorky souvislého textu.

### 5. 10. 14:48 · Co jsou slova psaná jednou? (`scripts/words_once.py`, `data/words_once_run.txt`, `data/words_once.tsv`; `docs/pozorovani/slova_jednou.md`, `images/jednou/`; FAKTA A36 až A44; dva subagenti, první zastaven omylem, druhý převzal skript)

- rychlý počet hlavní relace reprodukován (394 běžných slov, 91 % textu; 329 / 613 / 141 / 27 / 105), ale nerozlišuje: ze dvou nebo tří běžných slov jde složit 78 % slov jednou, 77 % slov vzorce, 90 % slov psaných 2 až 4krát, 94 % běžných slov; zamíchané znaky 25 %. Vrchol délky 6 znaků (20,4 %), ne 7; průměr 5,92 proti 3,48.
- řez do konce (slova mimo `slot_rings.PATTERN` na slova vzorce): text odstavců 627 / 619 / 626 / 628 slov jednou místo 3 590 / 3 262 / 2 002 / 1 215; 37 až 39 % různých. B 20 000: 1 038 / 989 / 970 / 1 021 různých, 424 / 409 / 400 / 427 jednou. Opatrnější mez: 1 027 / 897 / 764 / 524 (58 / 57 / 56 / 45 %); rozdíl dělá 711 slov typu `chekedar`, `polor`, `chypchey`. Po rukou na 10 000 do konce: 408 / 289 / 344, 45 / 46 / 43 %.
- zásoby: 574 kusů v pořadí rukopisu se slepováním 3 229 z 4 585 = 70 % (očištěný, rukopis 66 %), 847 z 1 521 = 56 % (volný, 53 %), 83 z 670 = 12 % (do konce); losovaná 22 až 23 %; přední × zadní díl 36 až 37 % (rukopis 38,1 %).
- A: dvojice kusů i s mezerou 57,8 % (obyčejný následník 58,6 %, náhodné slovo 41,9 %); šev uvnitř proti šev přes mezeru 0,29 / 0,38 / 0,57 (kontrola 0,08 / 0,09 / 0,16); 662 slov ze tří kusů proti 1 103 při nezávislém vynechání.
- B: rozptyl délky ku délce 0,36; texty 0,52; dělené po 4,7 znaku 0,17. Za dlouhým slovem 4,63 proti 4,50 (zasazeno 4,05). Návrat 1,31 proti 1,38 (zasazeno 1,57). Místo: začátek odstavce 10,0 %, popisky 9,3 %, uvnitř 1,1 %.
- C: záměny tvarů nejvýš 325 z 619 při 40 % chybných slov; 2 až 5 % chyb přidá 65 až 200 slov.
- D: znak navíc asi 30 slov ze 618; `-s` 12,5 % a `-d` 8,3 % slov jednou vzorce (všechna slova 2,8 a 2,5 %), s jiným koncem známé v 83 a 75 %.
- krátké kusy: 133 slitých slov ze tří a víc kusů do dvou znaků, poslední v řádku 39,8 %.
- skeny naslepo 30 + 30: slova jednou 23 / 6 / 1 (bez mezery / úzká / zřetelná), dvojice 1 / 4 / 24 a 1 neurčeno.
- → podíl slov jednou dělá hlavně psaní mezer; důvod proti konečné zásobě neplatí, dokud stroje neprojdou stejným slepováním a řezem. Horní mez (jeden vzorec). Recenze neproběhla.

### 5. 10. 15:21 · Čtvrtá nezávislá recenze: čtyři rozbory z 5. 10. (`docs/pozorovani/recenze_2026-10-06_b.md`; subagent, jeden proces, čtyři malé běhy ve scratchpadu)

- řez do konce nerozliší rukopis od zamíchaných znaků (prvních 20 000 slov očištěného B, týž `PatternCut.text_to_the_end`): rukopis 990 různých / 406 jednou / 41,0 %; znaky zamíchané uvnitř slov 41,3 a 38,0 %; znaky rozdané přes text 43,1 a 45,3 %; řetěz znaků řádu 1 41,7 a 42,2 %, řádu 2 39,5 a 40,6 %. Slova vzorce sama bez řezu 42,8 % (B). Ze 619 slov jednou po řezu bylo 456 už psanými slovy vzorce. 83 % slov jednou (2 696 z 3 262) je mimo vzorec. Očištěný i volný korpus dají po řezu týchž 43 806 kusů.
- obdobný řez na 14 textech jazyků (hrubý vzorec jedné slabiky): podíl jednou z 52 až 64 % na 37 až 49 %.
- zásoba 574 kusů: 70,1 % v pořadí rukopisu, 74 % losovaná, 79,5 % s jednou plochou mírou slepování, 71 až 76 % se zásobou 583 kusů z opatrného čtení; rukopis 65,9 %. `che` slité v 97 % z 995 výskytů, `ch` 96 %, `l` 89 %. Zásoba 716 celých psaných slov: 0 %.
- `drawing_restart.py`: míra `word[0] in "dys"` brala `sh` jako `s`; začátky odstavců jen podle `@` (264 řádků ze 740). Opraveno v hlavní relaci a přeměřeno: první v řádku 47,9 %, za kresbou 41,7 % (750), uvnitř týchž řádků 15,9 %, uvnitř všech 12,1 %; ruce 42,1 / 42,9 / 17,4, 46,0 / 37,1 / 12,4, 56,7 / 39,1 / 8,5; proti zamíchání +5,5 (+1,4, +5,6, +2,2). Recenze: znak navíc podle pravidla 18,4 % / 10,4 % / 1,0 % (začátek řádku / za kresbou / druhé slovo); 718 ze 751 slov za kresbou má přerušený sousední řádek.
- `ending_swap.py`, síla: klíč `al`/`am` u ruky 3 na 1 / 2 / 4 / 12 stránkách z 12: jak měřil skript +8,6 / +16,3 / +27,0 / +69,0; proti nule rozdané z textu s klíčem +0,3 / +0,9 / +6,2 / +31,8. Ruka 2: 7 z 22 stránek +2,4, 11 z 22 +8,4.
- konec řádku: zasazená záměna = zamíchání z konstrukce; rodiny bez `m` 7,3 až 8,9 na kmen proti 10,3 u `r`/`l`/`m`.
- neprověřeno: `line_end_y.py`, `line_end_hand1.py`, oddíly A, B, D ve `words_once.py`, test po arších v `ending_swap.py`, co `<->` značí na skenech.
- → opraveno FAKTA A30, A35, A36, A37, A42, A44, H17, zápisy v EXPERIMENTY, ZMENY, TODO; přehledové dokumenty opravuje subagent; krajní korpusy dostaly podmínku kontroly se zamíchanými znaky.

### 5. 10. 17:24 · Gramatika po rozdělení slitých slov (`scripts/cut_texts.py`, `cut_grammar_tests.py`, `cut_classes.py`, `cut_endings.py`, `cut_parallels.py`; `data/cut_*_run.txt`; `docs/gramatika/po_rezu.md`; FAKTA P44 až P49; subagent, jeden proces)

- reprodukce: psaný text přes nový obal shodný se starými výpisy `grammar_tests.py` a `grammar_tests2.py` (5 352 lokusů, 0 rozdílů); `class_search` 0,046.
- třída P v B 11,4 → 26,5 → 25,2 %; mimo pět tříd 17,6 → 5,3 → 5,0 %.
- pořadí tříd nad šev, tisíciny bitu: B 58 → 93 → 112, A 39 → 52 → 55; osm jazyků psané 334–759, slité 179–759, slité a rozříznuté (85 % správně, 1,8 % vedle) 380–703; pořadí celých psaných slov 58 → 49 → 50 (jazyky 277–648); dvojice přes psanou mezeru 40 → 46 → 43. T4b +54 → +116 → +129, po zpřeházení psaných slov s ponechaným řezem 89 a 102.
- kusy: o třídě dalšího slova nad šev +0,093 (před řezem +0,085); jazyky +0,16 až +0,53, poškozené +0,17 až +0,47, jen rozříznuté +0,17 až +0,40; třída D −0,024. Shoda tříd podle okolí s třídami tvaru 0,54 → 0,73, text jen se švem 0,50 → 0,67.
- koncovka B vlevo 1,07 (zamíchané 1,00); začátek vpravo 1,01 / 1,02 / 1,00 (jazyky 1,24–1,94); A vlevo 1,13 → 1,20 → 1,22.
- test mince: 268 dvojic, 3 605 míst; rozptyl 2,05 (volně 2,35; A 0,90 a 1,98), s podílem podle prvního znaku 1,08; jednou cestou 25 % (mince 20 %); jazyky slité mincí 0,81–2,90, zvykem 1,71–5,62, jen rozříznuté 5,63–32,5 a 75–97 % jednou cestou.
- paralely ≥ 24: 73/23, 52/27, 60/19; `XY` ↔ `X Y` 1 z 332 (náhodně 0,5 ± 0,7), síla nulová (0 ze 131 zasazených).
- nálezy: `grammar_tests.py` `spread` nevypíše třídu bez jádra; FAKTA P12 „asi 35 tisícin“ proti 54 ze skriptu; `class_seam.py` na rozděleném textu řez vrací.
- → verdikt drží; slévání pořadí neschová.

### 5. 10. 18:39 · Položky „značky a slovo“ na f57v (`scripts/f57v_items.py`, `data/f57v_items_run.txt`; `docs/pozorovani/f57v_polozky_cteni.md`; FAKTA I31; subagent, jeden proces, běh 10 s)

- 20 položek podle skenu, 15 podle přepisu; kontroly: značky rozdané znovu mezi položky, slova nahrazená náhodnými stejné délky; 32 pravidel, přes sto porovnání.
- padlo: začíná / končí / obsahuje značku 2 z 20 (kontrola stejně; „obsahuje aspoň jednu“ 5 proti 6,4–8,4); značky + slovo = známé slovo 2 z 20 (1,55–1,83); souřadnice 0 z 18 dvojic (2,16); stejná skupina → podobné slovo 0,33 proti 0,20 (15 %, 3 dvojice); slovo za značkami jako kopie slova před 0,233 proti 0,192 (28 %).
- délka slova za značkami 4,85 proti 3,73 (0,10 %); s dělením podle přepisu 5,20 proti 4,35 (0,32 %); v běžném textu 3,80 proti 4,43, v jiných kruzích 4,23 proti 4,66.
- skupina končí znakem slova před ní: f57v 3 ze 14 (kontrola 0,86–1,09; 4,1 a 6,9 %), sken 3 z 19 (18 a 16 %); f66r 4 z 15 (3,3 %); dohromady 7 z 29 (0,32 %), sken 7 z 34 (1,8 %); běžný volný znak 5,2 % proti 13,1 %.
- běžný volný znak + slovo = známé slovo 58,3 % (rozdané 44,8 %; 772 znaků); f57v 3 z 20, f66r 1–2 z 15.
- skupina značek je sama malé slovo 9 z 11 (kontrola 5,89; 1,8 %). 1. a 3. prstenec na stejném úhlu: slova 0,338 proti 0,265 (7 %), značky 3 proti 0,67 (6,6 %).
- značky u slov: 75 % z řady, z nich 83 % z míst 1–7; `@169`–`@171` u slov nikdy. 4. prstenec: krok 4× z 22 (3,67); podposloupnost se 3. prstencem 7 z 11 (5,45).
- týž den z hlavní relace do `remotefox_analyza_kola_pokusy.md` (pozorování, neměřeno): střed f57v, průchody řady f f p p, cyklus sloupce f49v přes hranice odstavců (řádky 1–13, 14–17, 18–26).
- → souřadnice ne; „značky = stav po slově před“ jako slabá stopa předáno do stavby kol.

### 5. 10. 19:12 · Krajní podoby textu, jazyky stejnou cestou, srovnání dvou zdrojů (`scripts/corpus.py`, `metrics.py`, `extreme_corpora.py`, `found_spaces.py`, `recheck_exclusions.py`, `system_diagram.py`; `data/extreme/`, `data/found_spaces/`, `data/metrics/`; `docs/pozorovani/krajni_korpusy.md`, `SYSTEM.md`, `docs/system/`; FAKTA A45 až A48, C12 až C15; subagent, asi 4 hodiny)

- korpus: nové sloupce `broken`, `part`, `part_place`, `part_length`, `pieces`, `standing`, `pieces_stem`, `standing_stem`; starých 26 sloupců bajt po bajtu stejných. `<->` 746, `<~>` 6; 616 z 4 130 řádků odstavců přerušených. Za kresbou 41,6 %, začátek řádku 48,3 %, uvnitř 15,6 %. Slitá dvojice vrácena správně: `pieces` 93,7 %, `standing` 74,0 %. Testů 21.
- kontrola podob (čtyři texty beze slov, dvě semínka): podíl slov jednou v `pieces` 44,8 % rukopis, 43,6 / 45,5 / 44,8 / 42,5 % kontroly. Měr oddělujících B od všech kontrol 11 / 11 / 14 / 16 / 14 / 10. Řetěz řádu 2: 19 až 23 z 36.
- reference po podobách (psaný / očištěný / opatrný / volný / samostatná / do konce): liché proti tabulce B 36 / 36 / 36 / 36 / 34 / 35; půlky B 23, 26 / 25, 28 / 26, 21 / 25, 21 / 21, 23 / 26, 22; A proti B 24 / 23 / 18 / 17 / 20 / 19.
- nalezené mezery (model slov po Goldwaterové, α 20): jazyky 0,48 / 0,83; B 0,68 / 0,85; A 0,61 / 0,86; sekaný jazyk 0,30 / 0,55; řetěz řádu 2 0,64 / 0,98. Předpověď před během (přesnost 0,8–0,95) byla špatně.
- stroje, 822 běhů proti `standing`, 89 min: návod 24, Naibbe 18, S5a 20, S1 16, P4 18, M7 A 8, typický 11. Slova jednou: B 65,8 / 65,3 / 61,3 / 54,0 / 53,6; v rozsahu 1 / 2 / 1 / 0 / 4 ze 73. Slepené zvykem rukopisu: všech 73 nad rukopisem (zamíchaná písmena 3,0 → 76,6; M7 A 10,6 → 69,5; S1 38,7 → 68,0).
- ověření uložených běhů: první text každého ze 73 strojů vyšel přesně; `similar` shodně v 814 z 822.
- jazyky, 83 textů: 7 / 4 / 2 měr; návaznost 0,302 / 0,206 / 0,288; různá slova v 9 000 2 303 / 3 304 / 2 336; jednou 63,0 / 71,6 / 67,1 %; délka 4,54 / 5,34 / 4,59; šev 0,077 / 0,067 / 0,079 (B 0,245). V rozsahu B: šev 6 z 83, rozpětí délky 6, návaznost 0. Nejnižší návaznost 0,012.
- srovnání oběma směry: A–B 24 / 25; latina 25 / 23; italština 18 / 20; příbuzné 13 / 14 a 21 / 20; nepříbuzné 11 / 10 a 12 / 8; návod 26 / 20.
- rozvržení: A s kresbou proti A bez kresby víc než A bez kresby proti souvislému B jen v 5 mírách z 38.
- vyloučení na `standing`: pořadí 275 / pod 30 tisícin bitu; výplň 9,6 %; klíče z nad +400, rukopis 0 až 2 koncovky. Hesla nepřepočítána.
- neuděláno: jazyky jen jeden text na skupinu (asi 590 neměřeno), jazyky na společné půdě (nalezené mezery neprošly), hesla.
- → opravit v přehledech: šev „nemá žádný jazyk“, „nejméně 0,020“, „bohatý slovník jako jazyk“ opřené o podíl slov jednou; domněnka o rozsekaném textu u A a B neplatí.

### 5. 10. 19:15 · Kolo podle f57v a rodina výkladů, zkušební běh (`scripts/f57v_wheel.py`, `scripts/f57v_wheels.py`; `data/f57v_wheels_run.txt`, `data/f57v_wheels.tsv`; `images/znacky/f57v_kolo.svg`; `docs/pozorovani/f57v_kola.md`; FAKTA I32; subagent, jeden proces)

- kolo: prstence 54 / 68 / 31 / 35 položek; čtvrtiny 97,7° / 88,9° / 84,7° / 88,7°; místo 9 `f f p p`, místo 16 `I c c c`; tolerance čtení 0,95° / 1,48° / 1,55°. Pravidlo skupin najde 19 z 20 změřených položek.
- rodina: 66 306 240 výkladů (jednotka, 22 způsobů výběru, ukazatel, krok, pohyb, klid, 24 pořadí čtvrtin, 7 programů čtvrtiny, 5 přepínačů půlky, 10 rozvrhů f49v); vzorkovaná, ne vyčíslená.
- místo na listu: různých věcí pod 17 značkami čtvrtiny: 10–13 / 7–9 / 6–11; tři části dohromady 11–16; řada sama 16.
- čtení zpět, 240 výkladů (≥ 0,3 / ≥ 0,5 / ≥ 0,8 / ≥ 0,95): list 32 / 5 / 1 / 0; přeházená 22–28 / 3–6 / 1 / 0; nahrazená 25–34 / 5–11 / 1–2 / 0; běžná řada 31–33 / 5 / 1 / 1. Medián 0,05.
- síto, vzdálenost od B: výklady s čtením ≥ 0,3: list 3,64 / 4,14 / 4,98 (nejlepší / pět / medián), kontroly 2,29–4,44; bez podmínky čtení list 2,64, kontroly 2,44–4,02.
- pořadí 0321 mezi 24: 1, 13, 22, 5, 23, 12, 7, 6.
- položky: souřadnice 496 výkladů najde aspoň slovo, nejvýš 3 z 20 (kontroly 125–673); zásahy částí 2,35 (1 kontrola z 12 víc); stav po slově 2,02 z 20 (0,57–2,44).
- f49v: 113 z 1 970 pod 5 % (98,5); „další čtvrtina“ 23 a 23 (10–12); zasazený vliv na polovinu slov 60 z 60.
- plné hledání: 136 ms na běh, 26 běhů na výklad, asi hodina na tisíc; nepuštěno.
- → přímé čtení prstenců proti sobě na list nemá dost různého obsahu.

### 5. 10. 21:23 · Střed f57v očima pěti čtenářů naslepo (`scripts/readers_f57v.py`, `data/readers_f57v_run.txt`, `data/readers_f57v/`; FAKTA I33; pět subagentů)

- výřez středu do poloměru 500 bodů, okolí zakryté; otočení 0 / 90 / 180 / 270 / 90 stupňů; jen popis.
- pohledy po poloze na stránce: nahoře zezadu 4, nejde 1; vpravo zepředu 2, profil po směru 2, nejde 1; dole zezadu 4, profil po směru 1 (čtenář s neotočeným obrázkem); vlevo zepředu 5.
- ruce (jisté nebo dost jisté / nejisté): dole → vpravo 3 / 2, vpravo → dole 2 / 2, nahoře → vlevo 3 / 1, vlevo → dole 0 / 3, dole → vlevo 0 / 2.
- všichni: růžice s 8 laloky, kroužek s tečkou, 4 postavy hlavami ke středu, 8 nápisů (4 paprsky; jeden čtenář 5).
- → čtení hlavní relace (zezadu, profil, zepředu, profil; ukazování dokola) se nepotvrdilo; pořadí čtvrtin 0321 v rodině kol nemá oporu.

### 5. 10. 21:25 · Stroje podle měr, které rukopis odliší od textu beze slov (`scripts/machines_rerank.py`, `data/machines_rerank_run.txt`)

- rozlišující míry (žádná z osmi kontrol v rozsahu B): psaný 9, očištěný 10, opatrný 12, volný 14, samostatná slova 12. V psaném: vazba přes hranici slova, vazba uvnitř řádku, `qok` po `-y`, `ok` po `-n`, obliba koncovek, zisk jádra, koncovka → další jádro, jednou: začátek řádku / vnitřek, šev.
- rukopis cestou stroje 9/9, 10/10, 12/12, 14/14, 9/12; kontroly 0 všude (z konstrukce); řetěz řádu 2 má všech měr 18,5 až 22.
- návod 4/9, 6/10, 11/12, 13/14, 7/12 (69 %); M6 C 29 %; klíč 1/2 29 %; zamíchaná písmena 28 % (1, 2, 6, 6, 2); M1 26 %; Naibbe opsaná 19 %, Naibbe 12 %; S5a 14 %; M7 A 11 %; G1 10 %; S1 8 %; O2, O10, M7 B, W8 4 %; M8 1 %.
- jazyky psané (83): 0/9, nejvýš 3.
- → pořadí strojů podle „N z 36“ neplatí; do TODO: šifru se samosrovnáním přidat do téže tabulky, kontroly na víc semínkách.

### 12. 10. 02:46 · Úklid: zápisy o kole přestěhovány do `remotefox_analyza_kola_pokusy.md`

- 14 zápisů z `EXPERIMENTY.md` (oddíly 5, 11, 14, 15) do `remotefox_analyza_kola_pokusy.md`, oddíl Pokusy; v experimentech seznam s odkazy a výsledkem jednou větou. Kotvy stejné, odkazy přepsány v `KARTA.md`, `CHANGELOG.md`, `docs/pozorovani/rada_znacek.md`, `docs/gramatika/lazne_ruka2.md`; 0 odkazů na chybějící nadpis (ověřeno zvlášť, build kotvy uvnitř stránek nekontroluje).
- `EXPERIMENTY.md` 39 395 slov, `remotefox_analyza_kola_pokusy.md` 7 728.

### 12. 10. 02:46 · Úklid: `remotefox_analyza_kola_pokusy.md` přepsán podle témat (subagent)

- nový nadpis „Kolo na f57v a sloupce značek“; oddíly Krátce, Co na listech je, Co je změřeno, Co se nepotvrdilo a co jsme stáhly, Co dál, Pokusy (tři skupiny, zápisy na úrovni `####`), Deník (15 krátkých řádků), Podklady. 7 827 → 10 423 slov; deník 1 697 → asi 590.
- vypuštěno: čísla po rukou u začátku za kresbou a podíl znaku navíc 18,4 / 10,4 / 1,0 % (stojí ve FAKTA A35 a v `EXPERIMENTY.md`), zodpovězené kroky.
- rozpory ve starém spisu a co zvoleno: číslice na f49v „jinou rukou“ proti „otevřené“ → otevřené; síla testu kola po řádku → podle třetí recenze; „vpichy“ na f57v čteno jako dvě různé věci (neověřeno na skenu); znak navíc 24,1 % (A21) proti 18,4 % (A35) zůstává nevysvětlený rozdíl dvou měření stejným pravidlem.
- 0 odkazů na chybějící nadpis (ověřeno zvlášť v hlavní relaci).

### 5. 10. 22:04 · Pátá nezávislá recenze: přepočet a gramatika po řezu (`docs/pozorovani/recenze_2026-10-05_e.md`; subagent, šest krátkých běhů)

- slévání, šest textů (latina, italština, raná nová horní němčina, stará čeština, střední angličtina, kastilština), návaznost slov v bitech, přirozený / pravidlo systému / pomocná slova vždy slitá (16–18 % mezer) / totéž 30 % / dvojice s největší návazností (22 %): latina 0,437 / 0,318 / 0,370 / 0,285 / 0,098; italština 0,170 / 0,098 / 0,148 / 0,083 / 0,021; němčina 0,107 / 0,081 / 0,106 / 0,070 / 0,018; čeština 0,228 / 0,161 / 0,226 / 0,186 / 0,056; angličtina 0,238 / 0,164 / 0,224 / 0,169 / 0,095; kastilština 0,302 / 0,230 / 0,274 / 0,207 / 0,068. Horní mez B 0,007. Zamíchaná slova slitá stejně 0,000. Hebrejština, arabština, syrština (klitika slitá pravopisem) 0,274 / 0,163 / 0,575.
- „71 %“ dělá los: pevné slévání nechá 85–100 % návaznosti, los 57–76 %. Řez u vždy slitých slov vrátí 0,1–1,1 % hranic.
- P48 na zamíchaném rukopisu (tři semínka): rozptyl 2,24–2,63, jednou cestou 28–31 %, s podílem podle dalšího znaku 1,26–1,32; skutečný B 2,05 / 25 % / 1,08. Z asi 1 370 míst „zvlášť“ jich po zamíchání zůstane asi 1 090.
- P46 přes všechna slova: B 75 (opatrně), 92 (volně); jazyky slité a rozříznuté 93–333; obdobným pravidlem hebrejština 41, arabština 72.
- návaznost po řezu u znaků zamíchaných ve slovech: opatrný 0,022–0,027 (B 0,031, rozsah 0,006–0,044), volný 0,083–0,091 (B 0,045); samostatná slova B 0,022 proti nejvýš 0,008.
- C14: amharština a ge'ez po rozepsání slabik 0,255 a 0,258 → 0,022 a 0,045; maltština, sardština, tagalog, velština: poměr poslední znak / celé slovo 0,43–0,62 (rukopis 1,38).
- C15 na 19 dalších dvojicích: týž jazyk 14–31, příbuzné 13–25, vzdálené 8–20; hebrejština–arabština 23 a 25; ruka 1 proti ruce 2 18 a 21.
- A48 na bylinných stránkách (po 3 406 slovech): šev 0,147 / 0,217; délka 3,76 / 4,21; `qok` po `-y` 29 / 35 %; koncovka → další jádro 0,028 / 0,013.
- řetěz řádu 2: 84 % slov jsou skutečná slova B; měr v rozsahu 17–23 přes šest semínek. Rozlišující míry 12 / 13 / 15 / 17 / 14 mediánem, 9 / 10 / 12 / 14 / 12 přísně.
- ověřeno: 10 náhodných uložených běhů, 1 900 čísel shodně; 8 z 822 je zaokrouhlení tabulky na čtyři místa.
- neprověřeno: `found_spaces.py`, vyloučení, I31, vnitřky `cut_*`.

### 5. 10. 22:07 · Šest jazyků se švem jako rukopis (`scripts/seam_languages.py`, `data/seam_languages_run.txt`, `data/seam_languages/`; `docs/pozorovani/sev_v_jazycich.md`; FAKTA C16 až C18, D6, D18; subagent)

- měřené texty a šev: amharic_bible_nt 0,255; geez_bible_psalms 0,258; maltese_leipzig_news_2020 0,229; sardinian_carta_de_logu_1392 0,245; tagalog_bible_nt_1905 0,232; welsh_mabinogion_red_book 0,267. Druhá díla: ge'ez 0,315 a 0,332, velština 0,192 a 0,274, maltština 0,209. Zamíchaná slova nejvýš 0,006.
- hloubka (druhý znak / první): B 11 %, velština 102–144, maltština 52–71, sardština 78, tagalog 69, amharština 92, ge'ez 57–72. Bez 50 nejčastějších slov: B 69 %, velština 33–45, sardština 41, tagalog 49, amharština 67, ge'ez 65–96, maltština 101.
- velština: spouštěče mutace a člen 68 % hranic, 87 % švu; maltština: spojovník 16 % hranic, šev 1,349 proti 0,108, 60 % švu; tagalog bez `na`, `ng`, `nang` 0,233 (beze změny), `-g m-` 23 %.
- přepis etiopského písma (38 souhlásek, 7 řádů; šestý řád dvojím čtením): amharština 0,255 → 0,054 / 0,022, rozpětí 1,51 → 2,52 / 3,03, délka 3,90 → 6,21 / 7,81; ge'ez 0,258 → 0,058 / 0,045.
- obrácený pokus, 70 textů se slabikou jako znakem: šev 0,074 → 0,567; nad rozsahem B 66, v něm 2; rozpětí pod rozsahem 65; slabiky zamíchané ve slovech nechají 66 %.
- měr z 36: tagalog 12 / 8, sardština 11 / 9, maltština 10 / 6, velština 10 / 7, amharština 8 / 11, ge'ez 5 / 7. Návaznost slov 0,139–0,445.
- směr obecným testem u rukopisu nerozhodnut (+6,3 / +2,8 %).
- → šev rukopisu je mělký a rozprostřený; v jazycích hluboký a nesený pár slovy nebo písmem.

### 5. 10. 23:31 · Jsou popisky běžná slova se znakem navíc vpředu? (`scripts/label_first_glyph.py`, `data/label_first_glyph_run.txt`; FAKTA I34)

- pravidlo A21 (zbytek uvnitř řádků ≥ 5× a ≥ 10× celé slovo), jeden znak / dva znaky: popisky 7,9 / 19,1 % (1 038); popisky vzácné v textu 9,7 / 23,0 (473); první slovo řádku 33,1 / 10,6; druhé 7,0 / 10,7; uvnitř 7,3 / 10,9; uvnitř stejné délky 6,7 / 10,8; uvnitř psaná jednou 15,5 / 24,4.
- sejmuté znaky u popisků: o 22, d 19, ch 7, r 6, l 6, s 5. Stejný zbytek pod různým znakem na stránce 0 z 82.
- → ne.

## 6. 10. 2026

### 6. 10. 00:32 · Test periody skládaný od začátku archu (`scripts/sheet_period.py`; `data/sheet_period_power_run.txt`, `sheet_period_run.txt`, `sheet_period_look_run.txt`, `data/sheet_period/`; `docs/pozorovani/perioda_po_arsich.md`; FAKTA E24, E25; subagent, dva procesy, asi tři hodiny)

- míra z `grille_test.py`, N 4..40, posuny 1..24; statistiky: společné N pro ruku, po arších, sdílená velikost; nula drží místo v řádku.
- síla, rozložení rukou (27 archů, medián 344 slov / 11, 1 048 / 8, 1 576), 6 textů, 20 zamíchání, „nalezeno“ ze 6: slova jazyka přesně 1 / 4 / 6 (trefa velikosti 13 / 27 / 31 %; ruka 3 z +6,8, 4,4..21,0); ztráta 1 / 2 / 3 slov: 1, 2, 1 / 2, 3, 3 / 5, 6, 3; bez mřížky 1 / 2 / 3; S1 přesně 2 / 2 / 3 (trefa 4 / 5 / 8 %); S1 bez mřížky 2 / 4 / 3; S1 slepeno psaný / opatrný / volný 0, 0, 0 / 2, 2, 1 / 1, 2, 1; zamíchaná slova 0 ze 4.
- rukopis, 36 testů (arch, dopředu): společné N +0,1 (−1,8..+4,1), po arších +0,5 (−1,5..+3,4), sdílená 0,0 (−1,5..+3,6); p ≤ 0,05: 2 / 3 / 1; jen 9/16/25/36 max +2,8 / +1,2 / +1,7.
- jiné jednotky (max společné N / po arších): arch pozpátku 2,9 / 3,8; strana archu 4,6 / 4,1; stránka 3,7 / 2,9; odstavec 9,0 / 5,2 (po opravě nuly 2,3 a 0,7); blok od začátku řádku 2,7 / 2,8, od konce 4,6 / 3,9. Proti volnější nule bloky od konce řádku 17 z 36 pod 5 %.
- úhrnem proti nule místa pod 5 %: společné N 66 z 1 152, po arších 34 ze 432, sdílená 18 ze 432.
- číslo třetí recenze (10,5 až 33 při 16 arších na velikost) nezopakováno přesně: 2,1 až 17,0.
- → nerozhodnuto; slabě vyloučena jen mřížka nad slovy 1:1 s přesným počtem u ruky 3.

### 6. 10. 00:32 · Popisky jako slova se znakem navíc: oprava zkoušky (5. 10. před půlnocí)

- „0 z 82 na jedné stránce“ nemělo sílu: žádný zbytek se na své stránce neopakuje. Přes celý rukopis 9 z 65 zbytků pod víc prvními znaky, bez srovnání.

### 6. 10. 01:02 · Jeden průchod přehledových dokumentů (subagent; 6. 10. po půlnoci)

- zapracováno: pátá recenze, C16 až C18, E24 a E25, I34, přeřazení strojů; 396 odkazů s kotvou v upravených souborech ověřeno, 0 chybných.
- `KARTA.md` 2 997 → 2 970 slov; nový úvodní odstavec pod „Pět vět“.
- FAKTA: D6 z ✔ na ⚠ (obecný test směr švu nerozhodne), poznámka u A47.
- zůstává: nadpis „Čtyři podoby téhož textu“ v `MANUSCRIPT.md` (podob je pět; přejmenování by změnilo kotvu), tělo rozboru v `krajni_korpusy.md` a jeden bod v `po_rezu.md` v původním znění pod výstrahou.

### 6. 10. 05:10 · Zadání z noci na 6. 10.: brát text jako šifru; čtení všech analýz a hledání děr ve vyloučeních (hlavní relace, od 2:00)

RemoteFox: předchozí práce si podle něj moc snadno vyvodila, že to šifra být nemůže, protože slova na sebe nenavazují; chybějící návaznost má naopak číst jako vlastnost šifry, která ji schovává z konstrukce. Zadání: přečíst všechno, co je změřeno (tabulkám věřit, ale hlídat, na které podobě korpusu číslo vzniklo), a zkusit postavit mechanismus, který sedí na vlastnosti a jde dekódovat. Stopy: kolo na f57v a sloupce značek, znak navíc na začátku řádku a slova (kde chybí, zdvojil by začátek), popisky (šifra znovu používá výstup). Hlavní relace přečetla přehledové kapitoly a celou tabulku faktů; 31 čtenářů ve třech dávkách četlo pokusy, rozbory, stroje, gramatiku a deník a psalo výtahy mimo projekt. Při čtení návrhů kodéra vyšla díra: všechna vyloučení klíčů a stavů počítají se stavem, který je vidět na stránce (poslední znak slova, značka řádku, místo). Stav, který drží pomůcka a na stránce není, nikdo nezkoušel.

### 6. 10. 05:10 · Skryté kolo: je třída slova krok, když poloha na stránce není? (`scripts/hidden_wheel.py`, `data/hidden_wheel_run.txt`; FAKTA F22; hlavní relace)

- míra: informace druhého řádu H(třída | jedna před) − H(třída | dvě před) uvnitř řádků bez krajních slov, proti řetězům prvního řádu (200 běhů) a proti týmž řádkům se slovy v náhodném pořadí (20 běhů); šest proudů tříd, pět podob textu, ruce 1 / 2 / 3.
- rukopis, 90 měření: přebytek nad řetězy +0,003 až +0,052 bitu; řádky se slovy v náhodném pořadí +0,003 až +0,040. Rozdíl největší / průměrný: jak je psán +0,008 / +0,002, očištěný +0,015 / +0,002, opatrný řez +0,020 / +0,008, volný řez +0,026 / +0,010, na samostatná slova +0,011 / +0,005.
- jak je psán, koncovka: +0,047 / +0,033 / +0,022 proti +0,040 / +0,033 / +0,025; jádro +0,028 / +0,023 / +0,015 proti +0,029 / +0,020 / +0,021.
- zasazené kolo (latina, Platearius; očištěný text): koncovka +0,359 / +0,393 / +0,405 (34,0 / 45,5 / 53,7 odchylky), sloučené koncovky +0,190 / +0,214 / +0,198, jádro +0,327 / +0,326 / +0,355, začátek +0,033 / +0,042 / +0,034, poslední znak +0,092 / +0,100 / +0,105, první znak +0,215 / +0,207 / +0,192.
- zasazené kolo se 30 % náhodných míst: koncovka +0,072 / +0,064 / +0,068 (6,0 až 8,1 odchylky), jádro +0,058 / +0,055 / +0,064; se 60 %: −0,006 až +0,017.
- první verze (průzkum mimo projekt) měla jen nulu z řetězů a četla přebytek +0,02 (4 až 10 odchylek) jako možný zbytek; nula se slovy v náhodném pořadí ukázala, že je to složení řádku.
- → čisté kolo nad jedním rysem slova v textu není; nad polovinu náhodných míst a nad libovolné třídy celých slov test nevidí.

### 6. 10. 05:10 · Kód písmen v bitech ve volných tvarech, čtený bez zarovnání (`scripts/variant_code.py`, `data/variant_code_run.txt`; FAKTA B9; hlavní relace)

- míra: zisk(k) = H(bit | 1 před) − H(bit | k před), k do 9; čtyři volby × ruce 1 až 3, syrový přepis; nuly: řetězy prvního řádu s přechody stránky (200 běhů) a bity každého řádku v náhodném pořadí (100 běhů).
- rukopis nad řetězy při šesti předchozích bitech: `k`/`t` +0,0293 / +0,0120 / +0,0077 (9,0 / 4,9 / 3,6 odchylky), `ain`/`aiin` ruky 2 +0,0590 (6,6), `ch`/`sh` nejvýš +0,0087, `e`/`ee` nejvýš +0,0077.
- rukopis proti řádkům s přeházenými bity, 48 srovnání: −2,4 až +1,8 odchylky; v osmi dlouhých proudech (3 896 až 5 633 bitů) −0,006 až +0,006 bitu.
- zasazený kód proti téže nule, osm dlouhých proudů: pět bitů na písmeno +0,073 až +0,085 (27,3 až 45,5 odchylky), s 5 % ztracených bitů +0,037 až +0,046 (12,8 až 30,0); úsporný kód při devíti předchozích +0,103 až +0,122 (14,4 až 23,4), s 5 % ztracených +0,037 až +0,065 (6,9 až 10,6).
- čtyři kratší proudy (`ain`/`aiin` 1 532 / 1 601 / 2 394 bitů, `e`/`ee` ruky 1 2 353; 1,6 až 2,5 bitu na řádek): pět bitů bez ztrát 5,1 až 19,8 odchylky, s 5 % ztrát 1,8 / 2,1 / 11,6 / 7,6; úsporný kód 1,7 až 6,8, se ztrátami 2,3 až 4,3.
- první běh měřil zasazený kód jen proti řetězům, ne proti nule řádků, na které závěr stojí; doplněno, čísla jsou z druhého běhu.
- → kód písmen v bitech v dlouhých proudech není; co má rukopis nad setrvačnost ruky, dělá složení řádku. Slabé pro `ain`/`aiin` a `e`/`ee` ruky 1.

### 6. 10. 05:10 · Kostry slov podle kola f57v (`scripts/wheel_skeleton.py`, `data/wheel_skeleton_run.txt`; FAKTA I35; hlavní relace)

- míra: vazba 150 nejčastějších zredukovaných tvarů na další, tisíciny bitu na výskyt, nula prohazuje celá slova se zachovaným švem uvnitř odstavce a teprve pak redukuje.
- ruce 2 a 3, jak je psán: celá slova 37,3 (9,1 odchylky); znaky kola 23,5 (10,1); bez `o` a `y` 15,8 (11,2); jen vysoký znak 5,6 (40,7); znaky mimo kolo 11,4 (6,3); jejich počty 5,6 (8,9).
- zasazená šifra, kde kostra nese písmeno, po redukci: 148,0 / 125,4 / 27,7 / 168,4 / 165,0 (62,8 až 198,8 odchylky).
- ruka 1: 19,4 → 14,6 / 3,1 / 3,1 / 9,7 / 6,4 (kontrola 77,7 / 62,0 / 15,9 / 105,4 / 111,9); opatrný řez, ruce 2 a 3: 40,7 → 23,7 / 13,5 / 3,9 / 13,5 / 5,2 (kontrola 188,5 / 100,4 / 27,7 / 153,9 / 137,7).
- výhrady z téže noci: nula nedrží místo v řádku (vysoký znak má proto 40,7 odchylky) a kontroly jsou bez nulových slov.
- → „kostra je písmeno, zbytek výplň“ neplatí ani jedním směrem, pokud kostra není schovaná pod těžkými nulami.

### 6. 10. 05:10 · Vazba častých tvarů nad šev a její dvě opravy (`scripts/type_neighbours.py`, `data/type_neighbours_run.txt`; FAKTA F23; hlavní relace)

- míra: G = 2 · Σ N · ln(N / E) pro 150 nejčastějších tvarů a slovo o 1 / 2 / 3 místa dál, E průměr nuly (200 běhů), přebytek nad nulou s vynecháním jednoho běhu, tisíciny bitu na výskyt.
- rukopis nad nulou švu v odstavci, pět podob × ruce 1, 2, 3 a 2 s 3: 21,2 až 47,2 / −3,6 až 25,5 / 1,3 až 14,8; plná slova 12,7 až 28,0. Zasazená tabulka bez nul 84,0 / 10,8 / 7,2, s polovinou nul 20,5 / 3,2 / 6,6.
- nuly uvnitř stránky, ruce 2 a 3 (šev / a koncovka / rám / a počet `e`): 67,1 / 14,3 / 6,8 / 6,6; podíl míst s jiným slovem 52 / 27 / 17 / 11 %.
- patnáct rozdání tabulky slepé k tvaru, nula švu | rám a počet `e`: bez nul 124,1 až 145,1 | 21,0 až 28,6; čtvrtina nul 61,7 až 79,6 | 4,3 až 11,7; polovina 30,6 až 45,4 | 1,0 až 7,0.
- oprava 1: první verze jemných nul nedržela poslední znak u slov bez koncovky; přepočteno.
- oprava 2: „vazbu ze tří čtvrtin až devíti desetin dělá tvar“ neplyne, tabulka slepá k tvaru se pod jemnou nulou zmenší stejně. Staženo ještě před commitem.
- oprava 3: nula nedrží místo v řádku; vyšlo najevo u vysokého znaku (11,5 tisíciny bitu se 193,6 odchylky) a u prvního běhu vazby podle vzdálenosti.
- → číslo „21 až 47“ není pořadí; kolik pořadí je, říká F25.

### 6. 10. 05:10 · Nese vazbu některý kus slova? (`scripts/shape_or_word.py`, `data/shape_or_word_run.txt`; FAKTA F24; hlavní relace)

- míra: vazba po nahrazení slova kusem, nula stejná (šev uvnitř stránky); podíl na vazbě celých slov.
- tvary, ruce 2 a 3: 66,5 → 46,8 / 44,5 / 33,9 (rám s `e` / rám / koncovka s krajními znaky); ruka 1 32,5 → 27,4 / 21,6 / 14,3; opatrný řez 71,6 → 59,4 / 54,9 / 47,1; na samostatná slova 70,2 → 62,5 / 56,8 / 45,5.
- tabulka slepá k tvaru (6 rozdání): podíly 0,66 až 0,80 / 0,44 až 0,59 / 0,23 až 0,33.
- tabulka přes rám: 124,0 a 122,9 → 204,1 a 199,8 na rámu; čtvrtina nul 90,5 a 62,7 → 133,0 a 95,3; polovina 53,4 a 27,2 → 69,1 a 55,4. Tabulka přes koncovku: 124,6 a 126,6 → 242,9 a 238,9; 75,6 a 76,2 → 129,8 a 154,2; 22,4 a 15,6 → 65,2 a 53,3.
- kusy, podíl (ruce 2 a 3 / ruka 1 / opatrný řez | nosič se čtvrtinou nul): začátek 0,00 / 0,01 / 0,00 | 0,84; jádro 0,43 / 0,55 / 0,32 | 2,71; koncovka 0,23 / 0,17 / 0,22 | 3,82; začátek s jádrem 0,65 / 0,66 / 0,50 | 1,31; jádro s koncovkou 0,72 / 0,93 / 0,79 | 1,45; začátek s koncovkou 0,43 / 0,27 / 0,56 | 2,14; jádro bez `e` 0,44 / 0,77 / 0,36 | 4,17; počet `e` 0,04 / 0,05 / 0,02 | kontrola nevyšla; vysoký znak 0,17 / 0,14 / 0,11 | kontrola nevyšla; vysoký znak s `e` 0,33 / 0,27 / 0,23 | 2,28; délka 0,09 / 0,06 / 0,08 | 7,57; druhý znak 0,21 / 0,24 / 0,29 | 1,93.
- → žádný kus není nosič s volným zbytkem; tři kusy pokus nerozhodne.

### 6. 10. 05:10 · Pořadí slov v řádku se švem odečteným; střed kola jako návod k přeskládání (`scripts/tie_by_distance.py`, `data/tie_by_distance_run.txt`, `data/tie_by_distance_run_first.txt`; FAKTA F25, F26; hlavní relace)

- námět RemoteFox nad ránem: střed f57v je nákres přeskládání („postavy na sebe ukazují, kolem nich řetězce: prohazuj řetězce“); list by nikdo nekreslil zbytečně, pomůcka se dá snadno vyrobit a nejspíš něco míchá.
- první běh (všechna slova řádku, jen proti nule): ruka 1 13,4 / 13,1 / 26,3 / 43,2 / 47,1 / 48,2 / 70,1 na vzdálenost 2 až 8, tedy růst; páry z prvního a posledního slova řádku. Přepsáno na vnitřní slova a srovnání s týmiž řádky přeházenými (10 přeházení, 100 běhů nuly na každé).
- vnitřní slova, vzdálenost 1 / 2 / 3, tisíciny bitu na pár (rozdíl proti přeházeným v odchylkách): ruce 2 a 3 20,8 / 15,7 / 4,1 (5,3 / 1,9 / −0,4); ruka 2 29,8 / 33,8 / 5,5 (3,1 / 2,7 / −1,0); ruka 3 7,6 / 10,2 / 2,9 (0,7 / 0,9 / −0,2); ruka 1 18,1 / 2,6 / −0,9 (2,0 / −0,8 / −0,2).
- ostatní podoby, vzdálenost 1: očištěný 20,7 (3,4) a 20,0 (3,4) pro ruce 2 s 3 a ruku 1; opatrný řez 32,2 (6,2) a 23,4 (2,4); volný řez 37,4 (9,1) a 19,9 (2,9); na samostatná slova 25,8 (8,6) a 22,6 (3,6).
- kontroly: latina slovo za slovo 37,9 / 14,0 / 6,1 (10,9 / 3,4 / 1,0); italština 80,3 / 18,2 / 8,3 (31,4 / 2,7 / 2,8); tabulka bez nul 75,6 / 16,1 / −0,4 (11,7 / 2,4 / 0,1); 30 % nul 47,6 (8,6); 50 % 18,7 (2,1); 70 % 10,1 (3,1, přeházené řádky daly −7,0); po dvou 11,6 / 19,1 / 27,7 (0,9 / 3,5 / 2,5); po čtyřech 19,8 / 7,3 / −1,8 (3,8 / 1,2 / −0,5).
- tabulka v řádcích jedné ruky, vzdálenost 1: ruka 1 27,7 (5,6) / 7,2 (−0,1) / −5,5 (−0,6) pro 0 / 30 / 50 % nul; ruka 3 38,8 (6,9) / 20,6 (3,1) / 17,3 (2,8).
- nad tvar slova (nula drží rám a počet `e`, stránka), vzdálenost 1 / 2: ruce 2 a 3 4,8 / 3,6 (1,5 / 0,6); ruka 1 5,9 / 4,2 (1,1 / 1,1); opatrný řez 7,7 (3,0) a 5,8 (1,6); tabulka bez nul 17,3 / 6,1 (12,0 / 1,8), 30 % nul 11,5 (4,7), 50 % 7,2 (1,8).
- proud podél odstavce do vzdálenosti 24 (všechna slova): rukopis u souseda 16,6 až 37,9, dál nejvýš 16,4 (ruka 1, vzdálenost 7); trasa 4 × 17 vrchol 72,8 na vzdálenosti 4 (30 % nul 42,6); trasa 17 × 4 vrchol 45,8 na vzdálenosti 17 (24,2).
- → E7 stálo na švu. Ruka 3: pořadí vnitřních slov k nerozeznání od přeházeného. Ruka 2: opakování u souseda a o slovo dál. Ruka 1: asi 20 tisícin bitu jen u souseda, test tam nemá sílu. Trasy přes mřížku nejsou. Volné přeházení od losování bez paměti neodlišeno.

### 6. 10. 05:10 · Kterou podobu textu čtou řádky tabulek (audit, tři čtenáři; `docs/pozorovani/audit_verzi_korpusu.md`)

- 268 řádků s kódem: 92 na vrstveném korpusu nebo přeměřených po 4. 10., 145 jen jak je psán, 15 kvalitativních.
- rizikových 16: A13 až A15, D14, D15, D18, F4, G5, G6, G8, G12, I10, P39 až P41, P43.
- namátková kontrola hlavní relace: deset skriptů, žádný nečte `corpus`.
- noc začala čtením přes 31 čtecích agentů; RemoteFox k tomu dvakrát: stačilo přečíst `.md`. Hlavní relace pak četla `remotefox_analyza_kola_pokusy.md`, `SIFRA.md` a `HYPOTHESES.md` sama.

### 6. 10. 05:36 · Skryté kolo, druhý běh: zasazené kolo proti přeházeným řádkům (`scripts/hidden_wheel.py`, `data/hidden_wheel_run.txt`, první běh `data/hidden_wheel_run_first.txt`; FAKTA F22; hlavní relace)

- první běh měřil zasazené kolo jen proti řetězům; závěr o rukopisu ale stojí na srovnání s řádky se slovy v náhodném pořadí. Stejná díra jako u kódu ve variantách, nalezená při přípravě recenze.
- zasazené kolo, přebytek nad řetězy / totéž s přeházenými řádky: koncovka +0,359 / +0,028, +0,388 / +0,020, +0,401 / +0,015 (ruce 1 / 2 / 3); přes šest proudů a tři ruce přebytek +0,028 až +0,401, s přeházenými řádky −0,000 až +0,028.
- rozdíl „přebytek minus přeházené řádky“: kolo +0,176 až +0,386 (12 až 16 tříd) a +0,025 až +0,089 (7 a 9 tříd); kolo se 30 % náhodných míst +0,021 až +0,062 a +0,006 až +0,019; rukopis nejvýš +0,008 (jak je psán), +0,015 (očištěný), +0,019 (opatrný řez), +0,023 (volný řez), +0,015 (na samostatná slova).
- čísla rukopisu se proti prvnímu běhu pohnula jen ve třetím desetinném místě (jiná losování): volný řez nejvýš +0,023 místo +0,026, na samostatná slova +0,015 místo +0,011.
- → nula řádků kolo neschová; závěr F22 stojí.

### 6. 10. 09:32 · Lamač tabulky „písmeno na slovo“, první běh (`scripts/table_solver.py`, `data/table_solver_bench_first.txt`, `data/table_solver_run_first.txt`; FAKTA F27; hlavní relace, první verze agent)

- skóre klíče: log P(písmena | trojice z jiných textů jazyka) + Σ n · ln(n / počet slov jeho písmene) + cena podílu nul; žíhané Gibbsovo vzorkování po tvarech, teplota 1,5 → 0,2, 300 s na běh; první dvě pětiny času písmeno nebo nerozhodnuto, pak i nula.
- cesta k hledání, které funguje: (1) agentova měkká verze (EM-HMM s kanálem nul): se žíháním spadnou všechny starty do stejného bodu (věrohodnost −138 672, klíč z 10 % správně), bez žíhání vystoupá věrohodnost na −133 262, nad pravý klíč (−133 346), s 24 % klíče správně; (2) tatáž verze našla tabulku bez nul z 96 % jen proto, že tvrdé hledání po EM startovalo ze tří častých písmen (`t`, `i`, `e`); (3) tvrdé hledání z náhodného klíče nebo z jednoho písmene: 2 až 3 % klíče, 69 až 71 % nul; (4) nuly zakázané v první půlce: bez nul 96 %, s 15 % nul 16 %; (5) nerozhodnuté tvary: bez nul 96 %, s 15 % nul 96 %.
- zasazená tabulka (podíl klíče; zisk nalezený / pravý), řádky rukou 2 a 3: 0,958 (7 324 / 7 224), 0,962 (6 520 / 6 314), 0,469 (902 / 4 802) pro 0 / 15 / 30 % nul; ruka 1: 0,918 (2 705 / 2 451), 0,479 (1 263 / 2 090), 0,421 (744 / 1 601); ruka 3: 0,918 (3 009 / 2 703), 0,824 (2 228 / 2 092), 0,881 (1 944 / 1 545).
- rukopis, zisk skutečný / zamíchaný se švem (2×) / s rámem: ruka 1 latina 262 / 57, −28 / 171; italština −47 / 168, 37 / 91; němčina 106 / 100, −85 / 62. Ruka 2: −87 / −147, −331 / −223; −393 / −390, −221 / 62; 28 / −289, −239 / −591. Ruka 3: −44 / 151, 261 / 140; 96 / 258, −63 / 195; 218 / 55, 89 / 339.
- průzkum se starší verzí na ruce 1 (mimo projekt): skutečný 656 a 578, zamíchaný se švem 532, 639, 674, s rámem 656 a 589; zasazená tabulka v řádcích ruky 1 bez nul 0,929 (zisk 2 756), s 15 % nul 0,928 (2 337).
- → tabulka bez nul nebo s málo nulami v pořadí řeči v rukopisu není; těžké nuly lamač nevidí.

### 6. 10. 09:32 · Šestá recenze nočních měření (`docs/pozorovani/recenze_2026-10-06_c.md`; pět čtenářek a pět druhých čtenářek, zapsala hlavní relace)

- sedm středních nálezů: 2 potvrzené (velikost vazby „čtvrtina až polovina nul“ platí pod nulou švu jen pro čtvrtinu; čísla 7,6 a 29,8 v odrážce o F23 jsou z jiného skriptu), 3 nejasné (nosič jádro s koncovkou u ruky 1; odchylky z deseti přeházení; kolik vazby zbude pod jemnou nulou), 2 vyvrácené. Čtrnáct drobných.
- opraveno v zápisech, FAKTA, Značkách, Šifře, Hypotézách, kartě a změnách; dva dopočty (nosiče v řádcích ruky 1; padesát přeházení) běží.
- → žádný závěr se neobrátil.

### 6. 10. 09:32 · Dopočty po šesté recenzi (`data/shape_or_word_run.txt`, `data/tie_by_distance_run.txt`; FAKTA F24, F25; hlavní relace)

- nosiče kusů slova v řádcích ruky 1 a s polovinou nul: v řádcích rukou 2 a 3 se čtvrtinou nul je podíl nosiče 1,15 až 4,3 u devíti rozhodnutelných kusů, rukopis 0,09 až 0,74; s polovinou nul a v řádcích ruky 1 se podíl rozsype (0,6 až desítky, i záporně). Jádro s koncovkou u ruky 1: rukopis 0,95, nosič 1,07 a 1,21. → F24 zúženo na ruce 2 a 3 a nejvýš čtvrtinu nul.
- pořadí slov v řádku s padesáti přeházeními (vazba u souseda, odchylky proti přeházeným): ruce 2 a 3 21,8 (3,7), ruka 2 29,4 (3,6), ruka 3 8,7 (0,9), ruka 1 20,7 (2,2); tabulka v řádcích ruky 3 bez nul 41,8 (5,1), se 30 % nul 20,2 (2,1), v řádcích ruky 1 bez nul 23,8 (3,9). → závěry F25 drží; tabulku se třetinou nul test u ruky 3 nevidí.
- `wheel_skeleton.py` a `type_neighbours.py` po úpravách dávají výpis shodný se zapsaným (zasazování přes kus slova přesunuto do `table_cipher_bench.planted_over`).

### 6. 10. 09:32 · Tabulka otáčená švem: stav = poslední znak předchozího slova (`scripts/state_from_seam.py`, `data/state_from_seam_run.txt`, `data/table_solver_state_bench.txt`, `data/table_solver_state_run.txt`; FAKTA I36; hlavní relace)

- námět: položky „značky a slovo“ na f57v končí znakem slova před sebou (7 z 29, I31) → příklady k tabulce se stavem; šev jako otáčení kola. Šifra schovává pořadí z konstrukce a jde číst.
- míra: trojice vnitřních slov a b c; G tabulky (třída posledního znaku a) × (slovo c) uvnitř vrstev slova b; nula = stavy prohozené mezi trojicemi téhož b; srovnání s řádky přeházenými; zrcadlově s prvním znakem c.
- první verze míry (trojná interakce po vyrovnání dvojných tabulek, nula švu) byla špatně: jedna tabulka pro všechny stavy vyšla −57,5 tisíciny bitu (−4,8 odchylky), ruka 3 −26,8 (−2,7). Zamíchání mění dvojné tabulky a tím vychýlení řídké G.
- zasazená tabulka se stavem (tisíciny bitu na trojici, odchylky), řádky rukou 2 a 3: 66,1 (10,1), se čtvrtinou nul 41,8 (7,5), s polovinou 21,8 (3,5), s osmi stavy 73,9 (13,1); jedna tabulka 3,6 (0,6); vazba sousedních tvarů 30,9 proti 90,1 u jedné tabulky.
- rukopis, jak je psán: ruce 2 a 3 8,7 (1,4), ruka 2 13,1 (1,5), ruka 3 4,7 (0,6), ruka 1 16,3 (1,7); zasazená v řádcích ruky 1 13,4 až 40,4.
- po řezu: ruce 2 a 3 19,9 až 22,7 (3,8 až 4,9), zrcadlově 14,7 až 22,6; tabulka zrcadlově −2,3 až 8,2, latina 42,7 a 46,7.
- lamač nad slovy se stavem: stolice v řádcích rukou 2 a 3 bez nul 0,883 (5 396 / 5 152), s nulami 0,089 až 0,225 (zisk 3 053 až 3 217 = klíč, který čte jen řetěz stavů); rukopis latina 3 403 proti 3 475, 3 396, 3 387; italština 3 355 proti 3 195, 3 215, 3 340; němčina 3 705 proti 3 471, 3 388, 3 805.
- → u rukou 2 a 3 tabulka otáčená švem s nejvýš čtvrtinou nul není; ruka 1 nerozhodnuto.

### 6. 10. 09:32 · Skladba řádku: co nechá text přeházený uvnitř řádku (`scripts/line_composition.py`, `data/line_composition_run.txt`; FAKTA F28; hlavní relace)

- míra: počty tříd na řádek (vnitřní slova), kovariance přes řádky minus kovariance pod nulou (slova prohozená mezi vnitřními místy stránky; druhá nula jen mezi stejně dlouhými slovy), škála průměrných počtů; nejmenší vlastní číslo = nejvyváženější směs, největší = barva řádku.
- kontroly, řádky rukou 2 a 3 (nejmenší vlastní číslo, odchylky): tabulka přes slova −0,512 (−13,3), se čtvrtinou nul −0,500 (−12,4), s polovinou −0,506 (−13,1); přečtená klíčem −0,755 (−38,8); přes koncovku −0,688 (−34,9), začátek −0,424 (−17,3), druhý znak −0,686 (−38,6), jádro −0,613 (−26,5), jádro s koncovkou −0,580 (−24,8), vysoký znak −0,119 (−4,3); latina slovo za slovo −0,541 (−18,3).
- obarvená tabulka (tvar písmene podle koncovky rukopisu na místě): −0,459 (−3,7), se čtvrtinou nul −0,456 (−3,9); ruka 1 −3,3 / 0,2; ruka 2 −1,4 / −2,3; ruka 3 −1,2 / −3,7. → obyčejná kontrola sílu přeceňovala.
- rukopis, jak je psán, ruce 2 a 3: slova −0,432 (−2,8), pod nulou hlídající délku −0,466 (−6,0; `qokain` proti `chckhy`, `chey`, `y`, `chedy`); koncovka −0,172 (−2,0), začátek −0,095 (−0,7), druhý znak −0,199 (−4,6), jádro −0,314 (−1,5), délka −0,172 (−5,3). Ruka 1: slova 0,0, kusy −2,1 až +1,4.
- po opatrném řezu ruce 2 a 3 slova −0,681 (−27,0; v prvním běhu −0,684 a −31): kusy jednoho slova v jednom řádku; podoby po řezu vyřazeny, řádek je na konci výpisu. Pokus po odstavcích bez síly (přečtená klíčem −1,3), vyřazen.
- → koncovka, začátek a druhý znak písmeno nenesou při žádném pořadí slov v řádku; tabulka přes celá slova s volným přeházením v řádku zůstává otevřená.

### 6. 10. 11:59 · Lamač tabulky „písmeno na slovo“, druhý běh (`scripts/table_solver.py`, `data/table_solver_bench.txt`, `data/table_solver_run.txt`, `data/table_solver_tail_bench.txt`, `data/table_solver_tail_run.txt`; FAKTA F27, F29; hlavní relace)

- proč znovu: při přípravě běhu nad slovy bez začátku vyšla táž zasazená úloha jednou na 98 % a jednou na 0 % klíče. Hledání od teploty 1,5 je kalení, ne žíhání: časté tvary jsou od prvního průchodu zamrzlé. Průzkum (mimo projekt): teplota 1,5 / 8 / 40 najde tabulku se 30 % nul v řádcích rukou 2 a 3 v 1 / 3 / 3 startech ze tří; teplota 150 škrtá přes míru (62 až 77 % nul).
- nové hledání: teplota 40 → 0,2, start 60 s, pět startů na zkoušce a tři na rukopisu, nejlepší podle skóre; k tomu shoda startů s nejlepším.
- stolice, celá slova (podíl klíče): ruce 2 a 3 0,960 / 0,964 / 0,962 / 0,955 / 0,660 pro 0 / 15 / 30 / 45 / 60 % nul; ruka 1 0,916 / 0,924 / 0,921 / 0,888 / 0,643; ruka 3 0,917 / 0,915 / 0,887 / 0,580 / 0,485.
- rukopis, celá slova (skutečný / zamíchaný se švem 2× / s rámem): ruka 1 latina 589 / 637, 636 / 640; italština 653 / 647, 678 / 639; němčina 637 / 653, 631 / 679. Ruka 2: 398 / 194, 137 / 532; 220 / 288, 236 / 129; 306 / 528, 573 / 529. Ruka 3: 675 / 714, 689 / 695; 641 / 780, 606 / 749; 747 / 762, 788 / 747.
- stolice, slova bez začátku: ruce 2 a 3 0,980 / 0,983 / 0,981 / 0,976 / 0,962; ruka 1 0,963 / 0,967 / 0,968 / 0,950 / 0,930; ruka 3 0,964 / 0,966 / 0,954 / 0,933 / 0,773.
- rukopis, slova bez začátku: ruka 1 445 / 433, 468 / 441; 436 / 437, 468 / 477; 457 / 467, 444 / 447. Ruka 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Ruka 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540.
- → tabulka písmeno na slovo (i na slovo bez začátku) v pořadí řeči do 45 % nul v rukopisu není, u žádné ruky; rozhodnutá je tím i ruka 1.

### 6. 10. 11:59 · Sedmá recenze ranních výsledků (`docs/pozorovani/recenze_2026-10-06_d.md`; čtyři čtenářky a sedm druhých čtení, zapsala hlavní relace)

- sedm středních nálezů: 5 potvrzených (věta „uvnitř rozsahu“ u lamače; malá síla „ani jednou z devíti“; počet startů v mezích; stará věta v kartě; čísla z deseti přeházení v oddílu L), 2 vyvrácené (druhý znak v nadpisu skladby; kontroly kusů bez nul). Deset drobných.
- → žádný závěr se neobrátil; opraveno v zápisech, FAKTA, kartě, Značkách, změnách.

### 6. 10. 11:59 · Lamač po vrácení prohození slov v řádku (`scripts/table_solver.py --order`, `data/table_solver_twos_run.txt`, `data/table_solver_fours_run.txt`, `data/table_solver_backwards_run.txt`; FAKTA F30; hlavní relace)

- stolice, tabulka v řádcích rukou 2 a 3 s nevráceným prohozením (podíl klíče bez nul / se 30 % nul; zisk): po dvou 0,012 / 0,230 (1 088 / 1 150), po čtyřech 0,054 / 0,329 (885 / 1 038), pozpátku 0,117 / 0,321 (965 / 821).
- rukopis, skutečný / zamíchaný (ruka 1 latina; italština, ruka 2, ruka 3): po dvou 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. Po čtyřech 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Pozpátku 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647.
- → tabulka „písmeno na slovo“ psaná s prohozením slov po dvou, po čtyřech nebo pozpátku v rukopisu není (do 45 % nul).

### 6. 10. 12:27 · Lamač, doplňky: ruka 2 a ruce 2 a 3 dohromady (`data/table_solver_bench.txt`, `data/table_solver_run_23.txt`, `data/table_solver_tail_run_23.txt`; FAKTA F27, F29; hlavní relace)

- stolice v řádcích ruky 2, celá slova: 0,955 / 0,961 / 0,958 / 0,948 / 0,627 pro 0 / 15 / 30 / 45 / 60 % nul.
- ruce 2 a 3 dohromady, celá slova (skutečný / zamíchaný se švem 2× / s rámem): latina 184 / 557, 867 / 948; italština 415 / 353, 324 / 137; němčina 1 011 / 1 012, 992 / 744. Slova bez začátku: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699.
- → nic; zisky v řádcích dvou rukou kolísají o stovky natů běh od běhu, tabulka by dala tisíce.

### 6. 10. 17:49 · Prohlídka skenu f57v v plném rozlišení (`data/scans/f57v.jpg`, `data/f57v_prstence.tsv`; hlavní relace, 6. 10. 2026 večer)

- začátky prstenců 1 až 4: 308,2° / 308,6° / 305,6° / 298,9°; mezera před začátkem 2,1° / 8,6° / 10,1° / 10,5° (u prstenců 2 až 4 největší mezera prstence).
- začátky řady: 308,6° / 46,2° / 135,2° / 219,8°; šířky čtvrtin 97,7° / 88,9° / 84,7° / 88,7°. Deváté místo: `f` 348,0° a 82,2°, `p` 172,7° a 251,8°.
- střed, odhad okem z výřezu (±5°): slova z růžice 57° / 142° / 226° / 327°; hlavy 11° / 95° / 178° / 271°.
- kusů / různých: prstenec 1 54 / 44, prstenec 2 68 / 18, prstenec 3 31 / 29, prstenec 4 35 / 23.
- prstenec 1: 11 skupin jednotlivých znaků, rozestupy 11 až 62°; konec skupiny = konec slova před ní u 3 z 11; slovo hned za skupinou na `s`/`sh` 6 z 11, ostatní slova 2 z 23 (hypergeometricky stejně nebo víc 0,69 %; pravidlo po prohlédnutí).
- → hypotézy, ne výsledek; zapsáno ve `remotefox_analyza_kola_pokusy.md`, oddíl Prohlídka skenu f57v a pět hypotéz z ní.

### 6. 10. 17:56 · Dvojice značek na f57v jako záměna (`scripts/f57v_mark_pairs.py`, `data/f57v_mark_pairs_run.txt`; FAKTA I37; hlavní relace)

- kde znak stojí ve slovech, text jak je psán (začátek / konec): `o` 31,4 / 4,5 %; `d` 27,3 / 4,4; `f` 30,3 / 4,8; `s` 38,9 / 36,1; `a` 14,0 / 0,4; `l` 13,1 / 55,5; `y` 9,2 / 86,6; `r` 5,3 / 77,0; `g` 1,7 / 84,3; `k` 13,0 / 0,8; `v` jednou v celém textu.
- jako slovo: `ar` 331 / 353 / 815 / 663 / 528 (psaný / očištěný / opatrný řez / volný řez / samostatná slova); `ol` 531 / 611 / 1 760 / 1 695 / 946; `sy` 35 až 53.
- dvojčata po záměně, místo mezi všemi dvojicemi běžných znaků (pět podob): začátek `l` → `o` 31. z 513 / 30. z 360 / 32. z 323 / 250. z 324 / 19. z 360; konec `s` → `y` 12. z 324 / 8. z 200 / 8. z 200 / 15. z 190 / 8. z 200; konec `o` → `d` 30. / 20. / 15. / 18. / 14.
- → žádná dvojice nevyčnívá jinak než záměnou za nejběžnější začátek (`o-`) nebo konec (`-y`). Bez zasazené kontroly.

### 6. 10. 18:47 · Položky „značky, potom slovo“ na f57v proti švu textu (`scripts/f57v_marks_seam.py`, `data/f57v_marks_seam_run.txt`; FAKTA I38; hlavní relace)

- poslední značka → první znak slova, log2 poměru k běžnému, text jak je psán: `y`>`s` +0,46; `d`>`s` −0,07; `o`>`r` +2,19; `y`>`d` +0,17; `r`>`o` +0,27 (dvakrát); `l`>`ch` +0,33; `k`>`ch` +1,01; `s`>`a` +2,33; `d`>`o` −0,22; `o`>`l` +1,75; `y`>`ch` −0,56; `k`>`e` +3,08.
- průměr / po směru švu / náhodou (5 000 rozdání), po podobách (psaný / očištěný / opatrný / volný / samostatná slova): +0,847 / 10 / 0,00 %; +0,854 / 10 / 0,00 %; +0,533 / 10 / 0,00 %; +0,608 / 9 / 0,24 %; +0,614 / 10 / 0,00 %. Jen po slovech o třech a víc znacích: +0,850 / +0,867 / +0,486 / +0,590 / +0,712 (0,00 až 0,98 %).
- první značka (8 položek): −0,41 až −0,78 (74 až 88 %). Poslední znak slova před skupinou (16): +0,01 až +0,21 (2,4 až 12,5 %). Poslední značka jen tam, kde se od toho znaku liší (8 až 10): +0,43 až +0,84 (0,00 až 4,72 %).
- → značka se k dalšímu slovu chová jako konec slova; bez značky to nevyjde.

### 6. 10. 19:07 · Pomůcka podle teorie kola na krátkém textu (`scripts/wheel_device_trial.py`, `data/wheel_device_trial_run.txt`; FAKTA I39; hlavní relace)

- latina 12 000 slov, jak je psán (návaznost / šev / konec → jádro / deset nejčastějších / měr z 36): kus B 0,002 / 0,247 / 0,069 / 0,234 / 34; slabika vlastní políčko 0,038 / 0,001 / −0,050 / 0,146 / 13; slabika 68 políček 0,012 / 0,004 / −0,010 / 0,347 / 5; slabika málo 0,031 / 0,001 / −0,041 / 0,212 / 11; slabika stojí 0,496 / 0,011 / 0,016 / 0,219 / 9; slovo vlastní 0,004 / 0,001 / −0,071 / 0,093 / 16; slovo stojí 0,100 / 0,003 / −0,047 / 0,157 / 15; slovo 68 políček 0,001 / 0,002 / −0,013 / 0,347 / 7.
- italština 12 000 slov, jak je psán: slabika vlastní 0,017 / 0,003 / −0,051 / 0,159 / 13; slabika stojí 0,395 / 0,009 / 0,008 / 0,250 / 10; slovo vlastní 0,011 / 0,006 / −0,068 / 0,111 / 17; slovo stojí 0,049 / 0,001 / −0,031 / 0,205 / 16.
- na samostatná slova, 12 000 slov, měr z 36: kus B 35; slabika vlastní 18 (latina) a 21 (italština); málo 15 a 17; stojí 12 a 15; slovo vlastní 15 a 15; 68 políček 7 až 8.
- čtení zpět: vlastní políčko 100 %; 68 políček slabika 53 až 64 %, slovo 34 až 51 %.
- → otáčení schová pořadí řeči; šev a vazbu na jádro nedělá.

### 6. 10. 19:29 · Bucket korpus (`scripts/corpus.py` vrstva `bucket`, `scripts/word_bits.py`, `extreme_corpora.py earn`; `data/corpus/build_run.txt`, `data/word_bits_run.txt`, `data/extreme/earn_run.txt`; FAKTA A49; návrh RemoteFox, stavěl agent)

- kus = slovo bez jádra slité s dalším slovem ve víc než 50 % z aspoň 20 míst: `d` 98 %, `o` 95 %, `l` 89 %, `qo` 87 %, `r` 71 %, `s` 70 %, `ol` 68 %, `sol` 64 %, `sal` 55 %, `al` 55 %, `y` 52 %, `sor` 52 %; zůstávají `dal` 49 %, `qol` 47 %, `dy` 35 %, `or` 32 %, `ar` 29 %, `dar` 20 %, `dain` 2 %.
- text odstavců: psaný 34 390 jednotek, na samostatná slova 38 717, bucket 34 730; slepeno 3 999 kusů do 3 496 jednotek, z toho 2 194 přes mezeru, 536 dozadu.
- známé hranice: jednotky celé 96,8 %; slité hranice nalezeny 78,1 %; zvlášť psané kusy přilepeny 77,7 %; řez uvnitř slova 0,33 %.
- plané zásahy: 652 z 1 794 slepení přes mezeru na dvojicích, které rukopis slitě nepíše nikdy; kusy 63,7 % jinde jako jedno slovo, kontrolní slova bez jádra 23,3 %; `al` 39,7 %, `sal` 23,3 %, `sol` 20,0 %, `sor` 16,7 %.
- zkouška podoby: 12 měr z 36, z jedenácti měr očištěného textu drží 9; slova jednou 62,7 % proti 64,9 % u řetězu řádu 2.
- bity, B, prvních 20 000 (jednotka / začátek / jádro / koncovka; voleb jádra; bez jádra): psaný 8,91 / 2,05 / 4,64 / 2,22; 25; 16,3 %. Očištěný 8,72 / 2,01 / 4,48 / 2,23; 22; 16,8 %. Opatrný 7,50 / 1,92 / 3,41 / 2,16; 11; 31,2 %. Volný 7,38 / 2,00 / 3,15 / 2,24; 9; 29,8 %. Na samostatná slova 7,94 / 1,97 / 3,68 / 2,29; 13; 23,0 %. Bucket 8,57 / 2,06 / 4,26 / 2,25; 19; 14,8 %.
- ruce 1 / 2 / 3, voleb jádra: psaný 35 / 17 / 34; na samostatná slova 17 / 10 / 17; bucket 22 / 14 / 25. Hutný text B: 27 / 13 / 20.
- práh 60 %: 8 kusů, jádro B 4,06 bitu (17 voleb); bez podmínky „bez jádra“ 63 kusů.
- → šest desetin poklesu jádra po řezu dělaly kusy bez jádra; pomůcka se chová jako 19 × 4 × 5, ne 13 × 4 × 5.

### 6. 10. 19:32 · Lamač tabulkové šifry nad pěti podobami textu (`scripts/table_solver.py --form`; `data/table_solver_{cleaned,careful,loose,standing}_{bench,run,run_23}.txt`; FAKTA F27; fronta odpojená od relace, 15:00 až 19:28)

- zasazená tabulka, podíl klíče bez nul a se 60 % nul, řádky rukou 2 a 3 / ruka 1 / ruka 3: očištěný 96,7 a 77,8 % / 94,4 a 47,8 % / 94,3 a 65,1 % (do 45 % nul 89,6 až 97,1 %); opatrný 98,6 a 98,8 / 97,7 a 96,0 / 97,6 a 97,9; volný 98,9 a 99,2 / 97,9 a 97,4 / 98,1 a 98,0; samostatná slova 98,6 a 99,1 / 97,5 a 97,4 / 98,2 a 98,5.
- rukopis, skutečný text / zamíchaný (rozsah): očištěný −84 až 739 / 75 až 900; opatrný −1 998 až 553 / −2 598 až 572; volný −2 402 až 248 / −3 347 až 584; samostatná slova −605 až 533 / −1 338 až 600.
- skutečný text nad všemi třemi zamíchanými: očištěný 2 z 12, opatrný 2, volný 4, samostatná slova 3; dohromady 11 ze 48 (náhodou 12); pod všemi 16.
- starty se shodnou na 31 až 79 % skutečného textu; v klíči 46 až 86 % nul.
- → v žádné podobě nic; řez výsledek neobrátil a nula po celých psaných slovech potřeba není.

### 6. 10. 19:43 · Pomůcka s krokem 2 (`scripts/wheel_device_step2.py`, `data/wheel_device_step2_run.txt`; FAKTA I40; hlavní relace)

- latina, jak je psán (návaznost / šev / konec → jádro / bitů na slovo / deset nejčastějších): bez kroku 2 0,038 / 0,001 / −0,050 / 8,22 / 0,146; pravidlo 0,061 / 0,426 / −0,033 / 8,85 / 0,120; volně 0,014 / 0,137 / −0,034 / 9,20 / 0,112; málo volně 0,018 / 0,145 / −0,033 / 8,90 / 0,141; stojí volně 0,291 / 0,155 / 0,075 / 8,89 / 0,147; slovo pravidlo 0,011 / 0,407 / −0,052 / 10,55 / 0,080; slovo volně 0,001 / 0,143 / −0,054 / 10,82 / 0,072.
- měr v rozsahu B (psaný / očištěný / opatrný / volný / samostatná slova), latina: bez kroku 2 13/11/14/14/18; pravidlo 15/13/14/15/18; volně 16/16/21/21/17; málo volně 18/16/24/25/21; stojí 17/19/21/25/19; kus B 34/36/35/35/35. Italština: 13/15/17/15/21; 16/16/17/15/16; 18/17/24/25/17; 16/18/20/23/20; 18/20/21/22/23.
- čtení zpět 98 až 99 %, bez kroku 2 95 až 96 %.
- → krok 2 dá šev a nic nerozbije; vazbu konce na jádro a nerovné četnosti nedá.

### 6. 10. 19:43 · První lamač na vlastní pomůcce (`scripts/wheel_device_solver.py`, `data/wheel_device_solver_run.txt`; FAKTA I41; hlavní relace)

- návaznost v tisícinách bitu (otevřený / napsaná slova / zbytky / po lamači / lamač na zamíchaném) a správně přečteno: latina slabika naplno 1 067,2 / 87,0 / 208,5 / 190,4 / 9,6; 6 %. Čtvrtina neznámá 202,0 / 4,0; 2 %. Řada pozpátku 204,0 / 2,3; 3 %. Kola málo 1 067,2 / 109,1 / 276,6 / 280,2 / 7,9; 13 %. Slovo 207,1 / 12,8 / 31,4 / 23,2 / 1,9; 7 %. Italština 849,6 / 70,9 / 175,0 / 134,8 / −1,8; 6 %.
- entropie přečtených jednotek: lamač 7,91, pravé kolo 8,005 (počítáno zvlášť), zamíchaný text 8,25.
- → lamač maximalizuje věc, ve které pravda nevyhrává; hledat podle návaznosti.

### 6. 10. 20:23 · Stroje proti bucket korpusu (`metrics.py machines workers=3`, `summary`, `markdown`; `data/metrics/machines_bucket_run.txt`, `data/metrics/machines_bucket.tsv`; 19:31 až 20:22)

- 822 běhů, 50,7 minuty, žádná chyba; staré podoby se nepočítaly znovu.
- měr z 36 v rozsahu B: návod 29; S8 nad zamíchanými slovy 20; S1 nad zamíchanými 19; S1, S4, S7 18; S5a nad zamíchanými 17; S5a, S8 16; Naibbe s opisem 15; Naibbe 14; M1 12; kontrola se zamíchanými písmeny 11; M7 B 10; M7 A 9; medián 73 řádků 10, nejméně 3 (W5, W7).
- reference: liché stránky B proti sudým 33, sudé proti lichým 34, proti tabulce 36; půlky B 25 a 25; jazyk A 22; ruka 1 20.
- → v bucket podobě stejný obraz jako v ostatních: kromě návodu nikdo nad polovinou toho, co má jiná část rukopisu.

### 6. 10. 21:07 · Osmá recenze (`docs/pozorovani/recenze_2026-10-06_e.md`; nezávislá čtenářka, zapsala hlavní relace)

- 15 nálezů: 1 vážný, 9 středních, 5 drobných. I38 proti sousedství znaků uvnitř slova +0,797 / +0,767 / +0,408 / +0,588 / +0,453; bez čtyř největších položek +0,184 až −0,122 (2,6 až 9,0 %); jen přes jisté mezery +0,654 (0,06 %).
- I41: pravé kolo čtené lamačem 8,005 / 8,254 / 8,176 / 7,924 / 8,843 / 7,823 proti nalezeným 7,914 / 8,207 / 8,057 / 7,831 / 8,449 / 7,821; teď i ve výpisu.
- → výklad I38 zúžen; šestnáct vět opraveno.

### 6. 10. 21:07 · Vrstvy teorie kola jednotlivě a uvnitř archu (`scripts/state_kinds.py`, `data/state_kinds_run.txt`; FAKTA I42; hlavní relace)

- zasazené, ruce 2 a 3 (bez nul / čtvrtina nul), z rozdílu proti přeházeným řádkům: šev 12,9 / 4,2; začátek řádku 9,9 / 7,6; místo 13,9 / 7,9; arch 5,8 / 4,7; arch a šev: šev −1,2 / −0,4, šev uvnitř archu 2,2 / 3,7.
- rukopis ruce 2 a 3, pět podob: šev 0,3 / 0,7 / 2,2 / 3,3 / 2,9; šev uvnitř archu 0,3 / 0,1 / 1,3 / 2,1 / 1,4; začátek řádku −1,4 / −0,6 / −0,7 / 0,8 / −1,2; začátek řádku uvnitř archu 0,2 / 0,6 / 3,3 / 2,1 / 2,0; místo 4,7 / 3,8 / 1,4 / 1,6 / 2,8; arch 1,3 / 2,1 / 3,0 / 5,8 / 2,6.
- síla testu uvnitř archu při jiném počtu nejčastějších slov (20 / 40 / 80 / 150 / 400 / 1 000), bez nul: 2,5 / 1,0 / 2,5 / 3,9 / 2,9 / 5,1; čtvrtina nul: −0,9 / 0,1 / 1,1 / 2,0 / 2,1 / 1,6 (mimo výpis).
- → vrstvy jednotlivě nejsou; obě kola naráz otevřená.

### 6. 10. 21:07 · Šev jako pootočení kola (`scripts/seam_as_shift.py`, `data/seam_as_shift_run.txt`; FAKTA I43; hlavní relace)

- entropie začátků po koncích, ruce 2 a 3, jak je psán: 2,21 až 3,19; zasazený posun 2,83 až 2,97.
- `-y` a `-l`: vzdálenost seřazených podílů 0,066 (psaný), 0,032 (samostatná slova; 1,5 %), 0,040 (bucket; 2,8 %).
- → čistý posun jednoho rozdělení šev není.

### 6. 10. 22:25 · Kolo jako abeceda nastavení (`scripts/wheel_alphabet.py`, `data/wheel_alphabet_run.txt`; FAKTA I44; subagent, zapsala hlavní relace)

- G 23 druhů, W 12, S 12, společných 11, T 21; p přesné 0,00984 %, podle četnosti 0,00350 %; dvanáct nejčastějších znaků T 15 (15,0 %).
- sady: před řádkem `y d t s p`; před odstavcem `k t p f`; popisek `o y`; konec slova `o y d l r n s m`. Bez před odstavcem T 19 (0,217 %), bez konce slova T 19 (0,101 %), bez ostatních T 21.
- mřížka prahů: pod 1 % ve 432 z 432; nejhorší 0,1718 % (T 18 z 21).
- jiné seznamy: f49v T 18 (0,693 %), f66r T 19 (0,217 %), kruhové texty mimo f57v T 15 (14,0 %), popisky T 18 (1,01 %), popisky bez f49v, f66r, f57v T 16 (6,02 %).
- → shoda sad platí; výklad otevřený (plná písmena proti tahům T 22).

## 7. 10. 2026

Noc po dni nad kolem f57v. RemoteFox: přes noc držet frontu pokusů, nepushovat, zapisovat a commitovat.

### 7. 10. 00:05 · Mezery kolem osamělých znaků na skenech (`scripts/glyph_gaps.py`, `data/glyph_gaps_run.txt`; FAKTA I45; hlavní relace)

- 1 256 řádků, 9 810 mezer. Medián v roztečích řádku: jistá mezi slovy 0,411; jistá vedle osamělého znaku 0,340; nejistá mezi slovy 0,127; nejistá vedle osamělého znaku 0,109; nejširší uvnitř slova 0,111.
- osamělý znak uvnitř řádku (263): zvlášť z obou stran 9 %, jen od slova před 24 %, jen od slova za 18 %, z žádné 49 %; slova (7 556): 25 / 27 / 27 / 21 %.
- → osamělé znaky textu jsou kusy sousedních slov, ne značky.

### 7. 10. 00:08 · Začátek řádku proti řádku nad sebou (`scripts/line_start_under.py`, `data/line_start_under_run.txt`; FAKTA I46; hlavní relace)

- všechny ruce, o řádek níž (stejných / čekáno / z): celý první znak 230 / 434,3 / −11,4; po sejmutí znaku navíc 309 / 445,1 / −7,7; bez znaku navíc 125 / 263,9 / −10,5; znak navíc 38 / 49,9 / −2,1; má znak navíc 1 921 / 1 916,7 / +0,2.
- po rukou, celý první znak: ruka 1 61 / 149,6 / −8,2; ruka 2 92 / 165,4 / −6,8; ruka 3 77 / 119,6 / −4,5.
- o dva řádky níž, celý první znak: 393 / 344,5 / +3,1.
- kontroly: rozdání +0,7; zasazené vyhýbání 31 / 456,4 / −23,0.
- → vyhýbání patří prvnímu znaku řádku jako takovému.

### 7. 10. 00:20 · Zdvojený začátek slova (`scripts/doubled_start.py`, `data/doubled_start_run.txt`; FAKTA I47; hlavní relace)

- ruce 2 a 3, jak je psán, poměr šancí (rozptyl): `o` po `-o` 0,10 (0,05 až 0,14); `y` po `-y` 0,70 (0,55 až 0,89); `d` po `-d` 0,34 (0,06 až 0,67); `s` po `-s` 0,03 (0,00 až 0,07). Ruka 1: 0,09 / 0,27 / 0,73 / 0,00.
- po podobách (psaný / očištěný / opatrný / volný / samostatná slova / bucket), `o` po `-o`, ruce 2 a 3: 0,10 / 0,10 / 0,09 / 0,14 / 0,11 / 0,11; `y` po `-y`: 0,70 / 0,70 / 1,43 / 1,62 / 1,02 / 0,67.
- kontroly: rozdané začátky 1,21 / 0,85 / 1,42 / 1,02; zasazené pravidlo 0,26 / 0,46 / 0,38 / 0,80.
- → platí pro `o` a `s`; celý šev to nevysvětlí.

### 7. 10. 00:32 · Krátké řádky a zbytky popisků (`scripts/label_first_glyph_key.py`, `data/label_first_glyph_key_run.txt`; FAKTA I48; hlavní relace)

- znak navíc podle počtu slov řádku uvnitř odstavce: 1 slovo 3,4 % (29 řádků); 2 slova 27,1 % (59); 3 slova 23,6 % (140); 4 až 6 22,7 % (831); 7 a víc 24,1 % (2 330).
- popisky, podobnost zbytků: rukopis +0,0774 (z +7,8); obyčejná slova +0,1361 (z +24,3); zasazené +0,1097 (z +12,7). Shoda posledních dvou znaků: rukopis +0,0097 (z +0,1); zasazené +0,0425 (z +6,0); obyčejná slova +0,0138 (z +1,9).
- → znak navíc patří začátku kusu textu; první znak popisku klíč ke konci není.

### 7. 10. 00:35 · První lamač na delším textu (`scripts/wheel_device_solver_scale.py`, `data/wheel_device_solver_scale_run.txt`; FAKTA I49; hlavní relace)

- kola naplno, 12 / 24 / 48 / 96 tisíc slov: správně 6 / 5 / 5 / 4 %; entropie lamače 7,821 / 7,954 / 8,249 / 8,559, pravého kola 7,823 / 7,952 / 8,120 / 8,266; návaznost po lamači 134,8 / 210,1 / 307,1 / 442,6, zbytků 175,0 / 261,6 / 373,0 / 474,9, otevřeného textu 849,6 / 1 058,0 / 1 350,8 / 1 587,8.
- kola málo: správně 11 / 11 / 20 / 21 %; návaznost po lamači 184,1 / 280,9 / 389,8 / 516,8, zbytků 181,1 / 259,8 / 366,0 / 474,1.
- → víc textu nepomůže; u dlouhých textů selhává i hledání.

### 7. 10. 01:08 · Kolo stránky jako dělení stránek do skupin (`scripts/state_groups.py`, `data/state_groups_run.txt`; FAKTA I50; hlavní relace)

- zasazené kolo, řádky rukou 2 a 3, šev uvnitř skupiny, pravým dělením: stránka po čtyřech +5,0 / +4,9 (0 / 25 % nul), náhodné rozdělení archů do čtyř +4,1 / +2,9; špatným dělením nejvýš +3,9 (stránka po dvou) a +3,7 (ruka). Řádky ruky 1: +1,2 / −0,5 a +2,5 / −0,3.
- rukopis, ruce 2 a 3, šev uvnitř skupiny, jak je psán: stránka po dvou −0,2, po čtyřech +0,3, líc a rub +0,9, arch po dvou +0,3, po čtyřech +1,7, složka +0,4, druh stránky +0,3, ruka +1,0, arch +0,3; 16 náhodných −1,6 až +1,9, střed +0,6.
- volný řez: +2,0 až +4,6 u všech dělení; samostatná slova +1,2 až +2,7, náhodná +0,9 až +6,3, střed +2,7.
- skupina sama jako stav: arch +1,9 / +1,7 / +4,0 / +5,7 / +2,3, složka +2,3 / +2,7 / +2,5 / +3,5 / +2,2; náhodná −1,2 až +2,5 a −0,1 až +2,8.
- → žádné jednoduché dělení nevyčnívá; padá slabě; ruka 1 nerozhodnuta.
- kontrola síly (`scripts/state_groups_power.py`, `data/state_groups_power_run.txt`), pravé dělení / nejvyšší ze 16 náhodných / kolik náhodných stejně vysoko, tři rozdání: stránka po čtyřech bez nul +5,5 / +2,7 / 0, +7,3 / +4,6 / 0, +5,4 / +1,8 / 0; se čtvrtinou nul +2,4 / +3,1 / 3, +2,6 / +1,5 / 0, +3,0 / +1,8 / 0; náhodné rozdělení bez nul +6,6 / +4,4 / 0, +8,1 / +4,4 / 0, +7,5 / +7,1 / 0; se čtvrtinou nul +2,0 / +3,9 / 7, +5,5 / +4,7 / 0, +3,4 / +3,0 / 0.

### 7. 10. 01:08 · Rozvrh nastavení po řádcích (`scripts/state_line_cycle.py`, `data/state_line_cycle_run.txt`; FAKTA I51; hlavní relace)

- zasazený cyklus šesti, řádky rukou 2 a 3, cyklus jako stav, délkou 2 / 3 / 4 / 5 / 6 / 7: bez nul +4,0 / +5,3 / +1,5 / +2,3 / +13,4 / +1,4; čtvrtina nul +1,8 / +5,1 / +0,9 / +3,8 / +4,1 / 0,0. S cyklem i švem: délkou 6 +5,1 / +3,0, šev uvnitř cyklu +5,5 / +1,3. Řádky ruky 1, délkou 6: +1,8 / +2,1; s cyklem i švem +1,2 / +1,2.
- rukopis, ruce 2 a 3, jak je psán, délky 2 až 7: +0,3 / −0,6 / +1,6 / +1,5 / +1,2 / +0,7; náhodná číslování −1,6 až +1,9.
- rukopis, ruka 1, délka 3 po podobách: +2,5 / +2,9 / +3,3 / +2,5 / +3,8; náhodná číslování nejvýš +2,1 / +1,3 / +1,6 / +2,4 / +1,4.
- → ruce 2 a 3: není; ruka 1: stopa cyklu tří, test bez síly.
- došetření ruky 1 (`scripts/state_line_cycle_hand1.py`, `data/state_line_cycle_hand1_run.txt`), cyklus tří po podobách: +2,3 / +3,3 / +2,6 / +3,3 / +3,4, znova +2,4 / +3,1 / +3,0 / +1,5 / +3,2; 60 náhodných číslování nejvýš +3,0 / +3,1 / +2,4 / +2,4 / +2,8, stejně vysoko 2 / 1 / 0 / 6 / 0; od odstavce +1,3 / +1,7 / +2,4 / +1,9 / +1,6; půlky stránek +0,7 +0,1 / +0,8 +0,4 / +0,8 +1,4 / +0,5 +0,2 / +0,9 +1,6; třetina stránky +2,2 / +1,9 / +1,0 / +0,5 / +0,7; bloky po třech +0,3 / +0,3 / −0,2 / +1,3 / +1,2. → nepotvrzeno.

### 7. 10. 01:31 · Hledání dělení archů bez hádání (`scripts/state_groups_search.py`, `data/state_groups_search_run.txt`; FAKTA I52; hlavní relace)

- zasazené kolo o čtyřech, řádky rukou 2 a 3, 4 skupiny, bez nul: vlastní půlka 36,4 a 36,9, druhá 10,4 a 6,2 (z 0,0 a −0,6), shoda půlek −0,04, s pravdou +0,22 (celý text), +0,09 a −0,08 (půlky). Čtvrtina nul: z +1,7 a +2,3, shoda půlek +0,27, s pravdou −0,11, +0,47 a +0,23. Bez kola: z −0,4 a +0,4, shoda −0,06.
- rukopis, 4 skupiny, z druhé půlky po podobách (dvě půlky): ruce 2 a 3 +1,1 +0,5 / 0,0 +0,1 / +0,1 +0,8 / +1,6 +0,7 / +1,0 −0,1; ruka 1 +0,1 +1,1 / +1,6 +0,5 / +0,1 +1,2 / −0,9 +2,2 / +0,4 +1,3.
- → hledání nemá sílu; kolo z textu samého najít nejde.

### 7. 10. 02:22 · Devátá recenze a opravy (`docs/pozorovani/recenze_2026-10-07.md`; hlavní relace)

- I48: sloupec `letter` korpusu se plní jen v lokusech o víc než jednom slově; pravidlo korpusu použité ručně: řádky o dvou a víc slovech 801 z 3 319, jednoslovné 10 z 29 (`data/label_first_glyph_key_run.txt`, dva nové řádky). „1 z 29“ staženo (N18).
- I47 v četnostech (vlastní přepočet): `o` po `-o` 28 z 227, čekáno 117 (ruce 2 a 3) a 28 z 227, čekáno 126 (ruka 1); `s` po `-s` 1 ze 157, čekáno 17; `y` po `-y` 166 z 1 184, čekáno 217, a 73 z 583, čekáno 182; `d` po `-d` 6 z 62, čekáno 16, a 11 ze 46, čekáno 13.
- I45: obě mezery jisté má 311 z 934 osamělých znaků uvnitř řádku (33 %) a 21 528 z 25 907 delších slov (83 %).
- I52, druhý běh s tiskem pravého dělení (jiné rozdání u textů s nulovými slovy): pravé dělení celý text 33,5 proti 17,9 ± 4,4 (+3,6) a 20,4 proti 9,7 ± 4,1 (+2,6); půlky +1,8 +1,2 a +1,7 +1,0; ruka 1 +0,1 a +0,1. Rukopis 4 skupiny: ruce 2 a 3 −1,9 až +0,7, ruka 1 −1,2 až +0,7.
- `state_kinds.planted`: nulová slova se brala z množiny v pořadí hashů, texty s nulami nebyly mezi běhy opakovatelné; seřazeno.

### 7. 10. 02:22 · Kolik textu potřebuje zkouška obou kol (`scripts/state_kinds_size.py`, `data/state_kinds_size_run.txt`; FAKTA I53; hlavní relace)

- 19 archů, šev uvnitř archu, 1× / 2× / 4× / 8×, dvě rozdání: bez nul +2,6 +0,7 / +7,1 +6,7 / +12,6 +14,1 / +18,6 +28,7; čtvrtina nul +1,1 +0,1 / +1,6 +2,1 / +5,4 +4,3 / +10,6 +14,5.
- 4 polohy: bez nul +5,1 +2,8 / +11,7 +11,4 / +27,4 +20,3 / +51,4 +45,8; čtvrtina nul +1,3 +3,1 / +6,7 +4,4 / +8,8 +17,7 / +19,0 +31,4.
- → krátké dvakrát až čtyřikrát.

### 7. 10. 02:22 · Druhý lamač (`scripts/wheel_device_solver2.py`, `data/wheel_device_solver2_run.txt`, `docs/pozorovani/lamac_kola_2.md`; FAKTA I54; agent)

- čtvrtina známá, správně při 12 / 24 / 48 tisících: latina málo 16,8 / 26,9 / 64,8 %, naplno 0,0 / 2,3 / 90,4 %; italština málo 7,9 / 47,5 / 35,4 %, naplno 0,0 / 1,2 / 80,1 %. Čtvrtina neznámá 0,0 až 5,5 %.
- kontroly: zamíchané zbytky −11,1 až +12,1; řada pozpátku 2,3 až 3,4 %.
- → zčásti; křehké; na rukopis nepuštěn.
- I45 doměřeno (`data/glyph_gaps_run.txt`, poslední blok): jen obě mezery jisté: osamělé znaky 107, zvlášť z obou stran 21 %, užší mezera medián 0,75 (dolní čtvrtina 0,62, pod polovinou 6 %), širší 1,16; slova 7 171, 29 %, 0,82 (0,65, 9 %), 1,22.
- I51 kontrola síly (`data/state_line_cycle_power_run.txt`), pravé číslování / nejvyšší ze 16 náhodných / stejně vysoko: cyklus sám bez nul +13,3 / +1,7 / 0, +11,3 / +1,3 / 0, +13,4 / +3,0 / 0; čtvrtina nul +7,7 / +3,1 / 0, +5,3 / +1,4 / 0, +3,0 / +2,0 / 0; cyklus a šev bez nul +4,5 / +2,0 / 0, +3,2 / +1,4 / 0, +2,8 / +1,3 / 0; čtvrtina nul +0,4 / +2,0 / 7, +5,7 / +1,3 / 0, +2,0 / +2,4 / 2.
- I50 druhá kontrola síly (`data/state_groups_power2_run.txt`), pravé dělení / rozsah 16 náhodných / stejně vysoko: líc a rub bez nul +9,1 / +2,8 až +6,6 / 0 a +7,6 / +2,1 až +6,2 / 0; čtvrtina nul +6,8 / +2,6 až +6,6 / 0 a +1,6 / +0,5 až +3,8 / 9; druh stránky +5,3 / −0,2 až +3,7 / 0 a +3,6 / −0,6 až +1,9 / 0; čtvrtina +2,5 / −0,6 až +2,2 / 0 a +1,6 / −0,4 až +2,0 / 2; složka +7,8 / +0,5 až +4,1 / 0 a +7,4 / +1,3 až +3,7 / 0; čtvrtina +0,9 / −0,6 až +2,5 / 11 a +1,2 / −0,9 až +1,9 / 2. Rukopis proti náhodným dělením stránek, jak je psán: stránka po dvou −0,1 (13 stejně vysoko), líc a rub +1,0 (2), stránka po čtyřech +0,2 (9), druh stránky +0,4 (12).

### 7. 10. 03:49 · Začátek slova podle zbytku a konce předchozího slova (`scripts/start_given_state.py`, `data/start_given_state_run.txt`; FAKTA I55; hlavní relace)

- ruce 2 a 3, jak je psán (19 548 dvojic): (a) 47,5 %, (c) 62,7 %, (d) 68,7 %, viděno 83,3 %; rozdané znovu (c) 62,7, (d) 61,2; pravidlo ve všech 78,0 / 94,0; v polovině 66,7 / 72,7.
- ruka 1 (8 574 dvojic): 53,5 / 68,5 / 68,8, viděno 73,7 %; rozdané znovu 68,3 / 67,3; pravidlo ve všech 75,7 / 90,5; v polovině 72,0 / 75,5.
- samostatná slova, ruce 2 a 3: 49,7 / 63,1 / 70,3; pravidlo 75,8 / 96,6; polovina 68,3 / 76,2.
- → začátek není plně daný; ruka 1 skoro vůbec.

### 7. 10. 03:51 · Koncovka podle slova bez koncovky a konce předchozího slova (`scripts/ending_given_state.py`, `data/ending_given_state_run.txt`; FAKTA I56; hlavní relace)

- ruce 2 a 3, jak je psán (18 335 dvojic): (a) 14,4 %, (b) 14,9 %, (c) 35,3 %, (d) 33,7 %; rozdané znovu 34,9 / 33,5; pravidlo ve všech 57,7 / 90,4; v polovině 42,5 / 55,5.
- ruka 1 (8 347 dvojic): 18,4 / 19,7 / 40,3 / 38,3; rozdané znovu 41,1 / 38,5; pravidlo 50,9 / 83,8.
- → předchozí slovo nepřidá nic; zbytek slova určuje třetinu.

### 7. 10. 03:55 · Který stav říká něco o začátku a koncovce (`scripts/parts_given_states.py`, `data/parts_given_states_run.txt`; FAKTA I57; hlavní relace)

- ruce 2 a 3, jak je psán, začátek (16 000 slov), se stavem / rozdané znovu / rozdíl: poslední znak 69,4 / 62,2 / +7,2; koncovka před 68,4 / 61,3 / +7,1; začátek před 63,3 / 62,3 / +1,1; místo 62,9 / 62,6 / +0,3; první znak řádku 62,1 / 61,5 / +0,6; líc a rub 63,1 / 62,9 / +0,2; stránka 63,7 / 60,3 / +3,5; arch 64,4 / 61,2 / +3,2; složka 65,6 / 62,3 / +3,3.
- koncovka (14 877 slov): poslední znak −0,3; první znak řádku +0,2; stránka 33,9 / 30,0 / +3,9; arch +1,7; složka +1,2.
- ruka 1: začátek poslední znak +2,9, stránka +1,1; koncovka stránka +3,1.
- → předchozí slovo a stránka; znak řádku nic.
- zasazená kontrola (ruce 2 a 3, začátek / koncovka, pravidlo v 10 / 25 / 50 % slov): první znak řádku +0,1 +2,2 +9,1 / 0,0 +4,2 +18,7; místo +0,5 +0,7 +5,6 / −0,1 +2,7 +13,2; poslední znak +0,2 +1,5 +4,8 / +0,3 +3,7 +16,0; stránka +0,3 +2,3 +8,3 / +0,5 +3,5 +18,8. Ruka 1, znak řádku: −0,4 +0,9 +5,3 / +0,4 +2,8 +16,1.

### 7. 10. 04:29 · Desátá recenze a opravy (`docs/pozorovani/recenze_2026-10-07_b.md`; hlavní relace)

- I57 doměřeno (`data/parts_given_states_run.txt`, nové sloupce): ruka jako stav, ruce 2 a 3, začátek +2,2 / +2,0 / +2,0 / +2,1 / +2,3. Části rozdané jen uvnitř stránky, začátek: poslední znak +5,3 / +5,4 / +10,6 / +13,7 / +7,6 (ruka 1 +1,8 / +1,6 / +4,1 / +4,2 / +2,4); první znak řádku −0,1 / −0,2 / +0,1 / −0,5 / +0,1 (ruka 1 +0,8 / +0,5 / +0,7 / +0,7 / +1,1). Koncovka, první znak řádku: 0,0 / +0,1 / −0,2 / −0,2 / +0,3 (ruka 1 +0,4 / −0,1 / −0,1 / −0,2 / −0,2).
- opraveno: I55 ruka 1 (slabší, ne nic), I45 (odstup v rozmezí kola), I53 (slova na arch), I54 (dva jednotlivé běhy), I50 a I51 (síla), I47 počty (29 z 229; 167 z 1 192; 74 z 585), řádky stránky teorie.

### 7. 10. 04:29 · Třetí lamač (`scripts/wheel_device_solver3.py`, `data/wheel_device_solver3_run.txt`, `docs/pozorovani/lamac_kola_3.md`; FAKTA I58; agent)

- čtvrtina neznámá, správně (stránky) při 12 / 24 / 48 tisících: latina málo 0,5 (26,7) / 26,9 (100) / 64,8 (100); naplno 0,0 (51,1) / 1,1 (50,6) / 5,6 (25,4); italština málo 1,2 (26,7) / 3,9 (50,6) / 35,4 (100); naplno 0,0 (26,7) / 0,4 (25,8) / 80,1 (100).
- rozptyl přes tři rozdělení řádků: 64,8 / 8,1 / 2,4; 80,1 / 83,6 / 53,1; 35,4 / 27,9 / 65,9; vážená míra na ladicím případu 44,0 / 23,3 / 27,3.
- → zčásti a nespolehlivě; na rukopis nepuštěn.

### 7. 10. 04:42 · Dosah prvního znaku řádku (`scripts/line_glyph_reach.py`, `data/line_glyph_reach_run.txt`; FAKTA I59; hlavní relace)

- ruka 1, jak je psán: všechna +0,65 (rozptyl 0,26; +2,5; 0 ze 40), druhé slovo +1,55 (0,83; +1,9; 1), třetí −0,34, čtvrté a další +0,31 (0,29; +1,1; 4). Samostatná slova: +1,02 (+3,9; 0), +1,53, +0,25, +0,12.
- zasazené pravidlo ve čtvrtině slov, ruka 1, jak je psán: všechna +0,79, čtvrté a další +1,31 (+3,4); samostatná slova +1,10 a +1,82 (+4,1).
- ruce 2 a 3, jak je psán: všechna −0,15, druhé +0,23, čtvrté a další −0,80 (−2,7; 40 ze 40).
- → řetěz přes první slovo.

### 7. 10. 04:45 · Odstup značek na kole f57v (`scripts/f57v_mark_gaps.py`, `data/f57v_mark_gaps_run.txt`; FAKTA I60; hlavní relace)

- prstenec 1 (šířka znaku 1,63°): slovo a slovo 2,00° (21), značka a slovo 2,07° (24), značka a značka 1,40° (9); užší mezera značky 0,68 (dolní čtvrtina 0,53), slova 0,90.
- prstenec 3 (2,63°): 2,83° (14), 3,37° (14), 2,25° (3); značky 0,89, slova 0,88.
- prstenec 4 (3,62°): 4,85° (4), 3,68° (6), 2,95° (25). Prstenec 2 (2,37°): značka a značka 2,15° (60).
- → značky stojí jako slova; odstup neodliší.

### 7. 10. 05:14 · Jedenáctá recenze a opravy (`docs/pozorovani/recenze_2026-10-07_c.md`; hlavní relace)

- I59 druhý běh (`data/line_glyph_reach_run.txt`; první `_run_first.txt`), ruka 1, všechna slova, drží se stránka: +0,65 (0,26; +2,5; 0) / +0,51 (+2,4; 0) / +0,68 (+2,6; 0) / +0,72 (+2,8; 0) / +0,94 (+3,2; 0); drží se stránka a šev: +0,42 (+2,9; 0) / +0,37 (+2,5; 0) / +0,43 (+1,9; 3) / +0,15 (+1,0; 10) / +0,54 (+3,3; 0); druhé slovo, drží se stránka a místo: +0,08 / +0,29 / +0,06 / +0,09 / −0,41. Zasazené pravidlo ve čtvrtině slov, všechna slova: ruka 1 +0,27 (+0,9) a +0,89 (+3,4); ruce 2 a 3 +2,12 (+7,6) a +3,23 (+11,1). Ruce 2 a 3 rukopis: −0,06 / −0,11 / −0,42 / −0,53 / +0,09.
- I60 druhý běh (`data/f57v_mark_gaps_run.txt`; první `_run_first.txt`): prstenec 2 má 68 značek, mezera 2,10° (0,65 šířky); prstenec 3 má 11 značek a 20 slov, slovo a slovo 2,83° (12), značka a slovo 3,37° (16). Užší mezera, prstenec 1: značky 0,68, slova o 2 a 3 znacích 0,70 (12), o 4 a víc 0,95 (21); prstenec 3: 0,90 / 0,88 (5) / 0,88 (15).
- → I59 otevřené u ruky 1; I60 zúženo; I58 zúženo.

### 7. 10. 19:13 · Kolo a přepis prstenců na stránce teorie (`scripts/theory_page_figures.py`, `data/theory_page_figures_run.txt`; hlavní relace)

- `images/teorie/f57v_kolo_sken.jpg` (výřez skenu kolem středu, 1 100 bodů), `images/teorie/f57v_kolo_prepis.svg` (vrstvy otočného kola v jednom nákresu).
- prstenec 4 pod prstencem 2: položka jde pod znak, jehož střed je jejímu středu nejblíž; prstence 1 a 3 po čtvrtinách řady, položka začínající do 4° před čtvrtinou patří k ní.
- čtení RemoteFox: prstence 1 a 3 jsou sada pravidel přepisu, `dairal` je začátek; neměřeno.
- oprava `data/f57v_prstence.tsv`, prstenec 1, položky 10 až 12 (našel RemoteFox na obrázku s latinkou): koncový háček slova `soefchees` (6,0° až 8,25°) byl veden jako značka `l` a obě značky `l` a `g` dohromady jako `g`. Nově `soefchees` 357,75 až 8,40; `l` 9,45 až 11,10; `g` 11,60 až 13,90. I60 se pohnulo o setinu (šířky 1,26 a 0,85 znaku místo 1,27 a 0,86), mediány mezer stejné. Kontrola všech 188 položek proti inkoustu: u 184 padá hranice do mezery.

