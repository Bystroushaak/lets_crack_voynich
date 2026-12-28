## ČTVRTÁ RECENZE (nad síty písem a testy ke gramatice) a opravy
Chybu v kódu, která by měnila čísla, recenzent nenašel. Našel, že čtyři závěry byly silnější než měření.
1. **„Hesla se švem nepřekonají 11 z 18“ je dané parametry, ne hypotézou.** Štíhlejší šev (dva tvary místo tří, jen u slov začínajících jedním nebo dvěma nejčastějšími znaky, bloky po 100) dá na 68 textech medián 10–11, nejvýš 14 z 18; entropie slov v rozsahu u 27–30 textů (u mě 4), typů/tokenů 25–33 (8), shluky 36–44 (2), šev 55–65. Slovník i šev tedy vyjdou najednou. Zbývá: bity na znak (1–4 z 68), rozptyl délky slova, Zipfův poměr, ABA. Parametry zvolil recenzent po zkoušce na třech textech, je to důkaz, že strop není 11, ne odhad stropu.
2. **„Zamíchaný seznam nemá shluky častých slov“ je artefakt.** Míra počítá v blocích po 200, já míchala po 300: prostý seznam zamíchaný po 300 má shluky v rozsahu u 4 z 68 textů, po 100 u 43. A tři tvary začátku drobily častá slova.
3. **„X z 18“ přeceňuje shodu.** Počasí koncovek je u přepsaných textů vždy 0 (dělí slovo Voynichovými koncovkami), takže jmenovatel je 17. Rozptyl délky slova žádné z písem nemění. Pevnost pozic 1,000 u pozičního písma je tautologie. Vazbu uvnitř řádku a přes konec řádku nemůže souvislý text s umělými řádky splnit zároveň. U nejlepšího písma se švem je 7 splněných faktů dáno konstrukcí; medián 8 = 7 z konstrukce + 1 z deseti zbylých.
4. **Zisk slova u volných tvarů padá, protože míra oslepne.** Zasazená dvojice slov (po slově s 50 % jeho pevný partner): prosté písmo 0,70–0,92, volné tvary 80:20 0,03–0,09, 50:50 0,005–0,018, tedy pod prahem 0,025 i pro signál třikrát silnější než řeč. Zisk roste s délkou textu (0,016 při 23 tisících slov, 0,051 při 368 tisících). „Co skryje pořadí slov, rozbije slovník“ je tedy jedna věc viděná dvakrát: míra oslepne právě tehdy, když se slovník rozdrobí. Drží jen: v žádném z 18 písem (10 mých, 8 recenzentových) nevyšel u souvislého textu zisk slova a entropie slov zároveň; nejvýš 10 z 18.
5. **P10, „popisek má jiná jádra“ je délka slova.** Popisky jsou delší (5,30 znaku proti 4,44). Při stejném rozložení délek: vysoký znak 66,7 % popisky, 70,2 % vnitřní slova. Začátek `ch`/`sh` 1 % proti 21,5 % u vnitřních slov stejné délky, ale 4,4 % u prvních slov řádků: popisek se chová jako první slovo řádku (nic před ním).
6. **P11, test rozložení po stránkách vidí jen silný signál:** poznal by, kdyby se stránek držela aspoň třetina typů třídy; desetinu jmen na dvou stránkách ne.
7. **P9 drží, ale čísla byla slabá.** „Všechna slova na `-l`“ 90 / 47 jsou skoro jen slova na `-ol`; základ není 0,50, ale 0,55 (`daiin` táhne ke konci řádku). Lepší číslo: slovo na `-l` před / za slovem na `d-` jiným než `daiin` 165 / 91 (0,64 proti 0,55). `chol` se od ostatních slov na `-l` průkazně neliší.
- důsledek pro moje pokusy se zkratkou nad „seznamem“ (bloky po 300): padání na shlucích častých slov tam může být zčásti týž artefakt; pokusy v původním pořadí (`ordered`) se to netýká.

## Čtení textu s vyznačenými popiskovými slovy: lázně (dva čtenáři, 2. 10. večer)
Nápad RemoteFox: u každého slova textu, které někde stojí jako popisek, připsat, u čeho stojí, a číst po stránkách. Podklady: `data/cteni_popisky/`, mapy a výřezy popisků v `images/popisky/`, seznam `docs/popisky/SLOVA.md` (801 slov ve 1 037 popiscích; označené je každé čtvrté slovo textu). Čtenář 1: f75v, f77r, f77v, f78r → `docs/pozorovani/popisky_lazne_1.md`; čtenář 2: f80r, f82r, f82v, f84r → `docs/pozorovani/popisky_lazne_2.md`. Jen čtení, počty ruční.
- oba nezávisle: smysl nevzniká. Po dosazení věcí vycházejí řetězy „trubka, žena, trubka, hvězda“ bez čehokoli, co by neslo děj.
- proč: (1) mezi popisková slova patří nejběžnější slova lázní (`shedy`, `qokal`, `dar`, `daiin`), takže označený je skoro každý řádek; (2) slovo neukazuje na jeden druh věci (`okain` je žena i trubka, `dar` voda i kus rostliny, `shedy` trubka i žena); (3) označená slova stojící vedle sebe mají společnou koncovku nebo jádro, tedy módu stránky; (4) text u kresby o kresbě nemluví (`okedy` na f84r stojí nejdál od bazénu, kde je popiskem).
- popisky jedné kresby jsou řada tvarů jednoho jádra v módě stránky: f80r `okaly okary okar okan okolo`, f82v `otechdy otedy otedal otedol oteedy`, f75v `ytedy otedy oteey qotedy` pod sebou. To vysvětluje přebytek popiskových slov na vlastní stránce (I13) bez toho, že by text mluvil o postavách.
- část „věcí“ je poloha v řádku: `dshedy` (popisek postavy f84r) je v textu 18× z 19 první slovo řádku, tedy `shedy` s řádkovým `d-`; `lol` (popisek bazénu f75v) stojí 17× z 22 na okraji řádku.
- dvě místa, kde nápad drží: `olkeedy` na f82v leží třikrát ve výšce postavy, u které je popiskem (f82v.18, .23, .29), a `olkol` (v celém textu dvakrát) je jednou v řádku nad svou kresbou (f82v.37); f75v.7 má čtyři popisky téže stránky v jednom řádku. Čtenář sám: řádek 18 je řada tvarů `k` + `eedy`, písař mohl popisek opsat z konce řádku.
- popisky f75v.18–37 („u postavy“) jsou napsané po dvou ve sloupcích nad ženami; stejně dobře to jsou popisky rour.
- chyba v podkladech, opravená: souřadnice popisků pro f75v, f77r, f77v, f78r byly v měřítku zmenšeniny (1800 px), takže mapy a výřezy těch čtyř stránek mířily jinam. Čtenář 1 si polohy určil sám ze skenu. Přepočítáno, překresleno.

## Čtení popisků farmacie proti herbáři (jeden čtenář, 2. 10. večer)
`docs/pozorovani/popisky_farmacie.md`. 13 vzácných slov u 16 kusů rostlin ve farmacii; u každého všechny herbářové stránky, kde slovo stojí v textu, s pohledem na výřez kusu a na sken rostliny. Jen čtení, jedny oči.
- z 25 dvojic slovo → herbářová stránka: podoba kresby zřetelná 0, slabá až zřetelná 1 (`sary`, tmavý hvězdicový kořen f99v.17 → f47v, kde slovo stojí dvakrát), slabá 2, žádná 22.
- dvakrát vzorec „slovo na líci listu, podobná rostlina na rubu“: `otoldy` (f99v.2) stojí na f44v.1 a podobný kořen je na f44r; `opchor` (f100v.3) na f13r.1 a rostlina na f13v. Oba obrazové páry jsou v rešerši už dřív, nezávisle na slově. Hledáno dodatečně.
- proti „popisek = jméno rostliny“: `otoldy` stojí u tří kusů, které si nejsou podobné; táž slova jsou popisky i u hvězd a v diagramech (`otoldy` v rozetách, `sary` f67v2, `okos` f68r3); kde obrázek zřetelně sedí, slovo chybí; `sary` a `okary` stojí skoro vždy na konci řádku, `opchor` v prvním řádku stránky.
- → nápad na vzácných slovech nesedí. K ověření počtem: líc a rub listu u obrazových párů z rešerše.

## Popisek kusu rostliny a druhá strana herbářového listu (`scripts/plants/leaf_test.py`)
Domněnka čtenáře farmacie: slovo popisku stojí na jedné straně listu, podobná rostlina na druhé. Tytéž páry a táž míra jako `label_test.py` (nejmenší vzdálenost popisku ke slovu, pořadí mezi všemi stránkami nebo listy, 0,5 = žádný vztah).
- druhá strana listu, všech 28 párů: 0,415 (p 0,039) jak psáno, 0,386 (p 0,008) bez začátku slova; celý list 0,447 (p 0,12) a 0,422 (p 0,043); spárovaná stránka sama 0,461 (p 0,21).
- bez dvou párů, ze kterých domněnka vznikla (`otoldy` f44r, `opchor` f13v): druhá strana 0,446 (p 0,14) a 0,411 (p 0,035); celý list 0,477 a 0,443.
- osmnáct testů (tři jednotky × dvě podoby slova × tři skupiny párů), nejlepší nezávislý výsledek p 0,035 → spolehlivý vztah k druhé straně listu není. Silné páry (5) zůstávají jako dřív: stránka sama 0,206, p 0,006.

## Slova jako indexy do stromového slovníku (`scripts/tree_index.py`; hypotéza od kralyka)
Slovo = cesta předpona → jádro → koncovka do slovníku; strom je redundantní a platí pravidlo „cestu už použitou na řádku nepoužiješ“. Kontrola: text rukopisu s předponami rozdanými podle pravidla. Ruce 1 / 2 / 3.
- stejný tvar podruhé na řádku, na 1000 slov: 35,9 / 46,2 / 30,5; slova zamíchaná uvnitř stránky 29,2 ± 1,3 / 36,5 ± 1,6 / 22,8 ± 1,2; kontrola podle pravidla 31,1 / 31,9 / 18,8 → víc než náhoda, ne míň.
- totéž heslo (jádro + koncovka) dvakrát na řádku, stejná předpona: 66 / 62 / 51 % (na různých řádcích stránky 55 / 62 / 52 %; kontrola 0 / 3 / 4 %); stejný vysoký znak 68 / 63 / 64 % (68 / 63 / 60 %).
- hádání předpony: vždy nejčastější 59,7 / 57,6 / 51,0 %; z posledního znaku předchozího slova 58,7 / 69,7 / 69,0 %; navíc s předponami použitými dřív na řádku 63,0 / 69,3 / 68,9 %.
- zisk z předchozího hesla 0,003 / 0,000 / 0,003 bitu (celá slova 0,003 / 0,001 / 0,002).
- → pravidlo o řádku padá, index do slovníku jazyka v pořadí řeči padá; stavba slova jako cesty sedí; předpona není patro slovníku, je to šev. Sepsáno v `docs/pozorovani/strom_slovnik.md`.

## Hon na čísla (`scripts/numerals_hunt.py`, `docs/pozorovani/cisla.md`; spočítal agent)
- vzácné znaky: z 85 kódů `@NNN;` se 51 vyskytuje jednou; recepty a lázně mají vzácných znaků nejméně (1,1 a 0,7 na 1000 znaků; kosmologie 8,7, herbář 3,6) → žádná sada číslic vedle textu.
- f57v: řada 17 znaků čtyřikrát dokola, shoda 49 z 51 pozic; `r` a `v` v řadě dvakrát; čtvrtý prstenec má tytéž znaky v jiném pořadí → spíš abeceda nebo klíč než čísla.
- f49v: sloupec 26 znaků, jeden u každého řádku; šestice `p o r y e ɔ` třikrát (při zamíchání týchž znaků úsek délky 6 ani jednou z 2000); u první pětice stojí arabské `1 2 3 4 5` bledším inkoustem a jinou rukou.
- f66r: sloupec 34 znaků a 15 slov vedle 32 řádků, žádné pořadí ani cyklus.
- tahy `i`, `ii`, `iii` nejsou čísla: tři čárky mají 2 % slov na `-a(i)n`; ve skutečných textech má římské `iii` 83 % četnosti `ii`.
- `daiin` nestojí na místě dávky: konec odstavce receptu 1,4 % (celkově 1,11 %).
- číslovky jako slova: kalibrace na 272 textech (číslovky 2–12 medián 0,29 % slov, receptáře 0,5–2,7 %); slepé hledání na textech se zamaskovanými slovy je najde ve 2 z 35 textů, zasazené ve Voynichu v 5 z 39 → síla 6–13 %, tedy „nenašel jsem“ nic neříká.
- k prověření: ruka 2 píše jednu čárku (`dain`) v lázních v 53 %, v herbáři v 19 %; to nesedí s B4 „počet čárek je zvyk písaře“.

## Názvy hrubou silou na popisky zodiaku a astronomie (`scripts/label_crib.py`; nápad RemoteFox, spočítal agent)
437 popisků na 20 stránkách (zodiak, f67–f70r), 380 typů o čtyřech a více znacích; 651 názvů v 11 seznamech (`data/names/`): znamení, měsíce, planety, hvězdy z astrolábů, měsíční stanice; latina, italština, francouzština, okcitánština a katalánština, němčina, španělština, řečtina, hebrejština, arabština, perština. Za popisek se dosadí název se stejným vzorem opakování znaků, vzniklý kus klíče se rozšiřuje o další dvojice; skóre = součet délek popisků, které klíč přečte jako názvy. Tři režimy (všechna písmena; jen souhlásky; písmeno smí mít dva znaky) × dvě podoby znaků.
- **zasazený signál:** pětina popisků nahrazená názvy zapsanými náhodným klíčem → metoda najde všechny názvy a celý klíč (skóre 77–588 proti 9–42 bez zasazení); i jen 10 názvů mezi všemi 380 popisky najde skoro vždy (skóre 43–83 proti 13–42).
- **skutečné popisky proti nule** (slova běžného textu stejné délky a se stejnými prvními dvěma znaky, 40 losování): ze 66 kombinací jazyk × režim × podoba jsou 2 nad +2 sd a 7 pod −2 sd. Nejlepší klíč přečte 4–7 popisků z 380. Jediný řádek nad +3 sd (španělština, jedna podoba) je proti obyčejným slovům textu uprostřed.
- první běh ukázal arabštinu na +3,8 sd; artefakt: popisky začínají na `ot-`/`ok-` častěji než slova textu a to samo sedí na „al-“. S nulou se stejným začátkem +1,5.
- **zodiak podle znamení:** název znamení nebo jeho měsíce mezi popisky jeho stránky, společný klíč: 1–3 znamení z 10, při zamíchaném přiřazení znamení ke stránkám 1,7–3,5.
- **`doaro` / `doary` = Taurus:** `doaro` (čtení ZL3b) nesedí vzorem na žádnou variantu kromě „touro“; `doary` sedí na tauro, taurn, thawr, stier. Klíč d=t, o=a, a=u, r=r nepřečte na f68r1–3 celý ani jeden další popisek; nejlepší rozšíření má skóre 12, stejné nebo lepší dají 3 z 80 náhodných klíčů.
- → názvy zapsané prostou záměnou (ani bez samohlásek, ani se dvěma znaky na písmeno) v popiscích nejsou; deset pravých názvů jednoho jazyka by metoda viděla. Nevidí: jiné hláskování, zkratky, slabičný zápis. Vzorky pro slepé čtení v `data/crib_read/` (klíč `data/crib_read_key.txt`).

### 3. 10. 20:48 · Slepé čtení vzorků z hrubé síly přes názvy (tři čtenáři, 12 vzorků, klíč `data/crib_read_key.txt`)
Vzorky: 6 nejlepších klíčů ze skutečných popisků (02, 04, 05, 09, 11, 12), 3 zasazené seznamy názvů s polovinou klíče (01 latina, 03 astroláb, 10 arabština), 3 z náhodných slov textu (06, 07, 08). Čtenář nevěděl, co je co; jistota 0–5, že seznam obsahuje skutečné názvy.

| vzorek | co to je | čtenář 1 | čtenář 2 | čtenář 3 |
|---|---|---|---|---|
| 01 | zasazená latina | 5 | 5 | 5 |
| 10 | zasazená arabština | 5 | 5 | 5 |
| 03 | zasazený astroláb | 0 | 0 | 0 |
| 02, 04, 05, 09, 11, 12 | skutečné popisky | 1, 1, 2, 1, 1, 2 | 1, 2, 2, 1, 2, 2 | 1, 1, 1, 1, 2, 2 |
| 06, 07, 08 | náhodná slova textu | 1, 1, 2 | 1, 1, 2 | 1, 1, 2 |

- zasazené názvy s polovinou klíče čtenáři poznají a dopočítají (latina a arabština; hvězdy z astrolábů s polovinou klíče ne).
- skutečné popisky dostaly průměrně 1,3–1,7, náhodná slova 1,3: žádný rozdíl. Nejvýš ze všech „fitovaných“ vyšel u dvou čtenářů vzorek 08 (hebrejské měsíce), a to je nula z náhodných slov.
- všichni tři si sami všimli, že vzorky ze skutečných popisků jsou tentýž text pod různými klíči a „vydává“ latinu, italštinu, španělštinu, hebrejštinu i arabštinu podle klíče; trefy tedy vyrábí ladění klíče na slovník.

## Zkratka nad textem, kde se běžná slova píšou značkami (`scripts/keyword_cipher.py marks`)
Nic se nemíchá a nic nevynechává: 200 (nebo 50) nejčastějších slov podkladu se píše jednou ze 4, 8 nebo 16 krátkých značek (podle pořadí četnosti), ostatní slova zkratkou „první dvě písmena + třída konce“ s volnou koncovkou; koncovka nehledí přes konec řádku. První dost dlouhý text každé jazykové skupiny, 63 textů, 21 faktů.

| běžná slova | zisk slova: medián | zisk ≤ 0,025 | fakta: medián / nejvýš | pokrytí top 10 v rozsahu | entropie slov v rozsahu | jednorázová slova v rozsahu | shluky v rozsahu |
|---|---|---|---|---|---|---|---|
| 200 jako 4 značky | 0,013 | 52 z 63 | 16 / 20 | 27 | 20 | 3 | 3 |
| 200 jako 8 značek | 0,015 | 46 | **17** / 19 | 29 | 29 | 2 | 2 |
| 200 jako 16 značek | 0,025 | 32 | 16 / 17 | 2 | 41 | 1 | 8 |
| 50 jako 4 značky | 0,033 | 22 | 16 / 19 | 33 | 41 | 1 | 1 |
| (pro srovnání) 200 vynecháno | 0,015 | 44 z 62 | 14,5 / 18 | | | | |

- nejvíc: arabský spis o koňském lékařství (Abú Bakr al-Bajtár) 20 z 21; perská Kalíla a Dimna 19; telugský Nový zákon 19. Latinský Platearius (Practica) 18, italský Crescenzi 17.
- značky spraví tvar slovníku v hlavě (pokrytí deseti nejčastějšími slovy medián 0,18–0,27; dřív 0,14) a návaznost slov zůstane u nuly.
- skoro všude dál padá: podíl jednorázových slov (medián 0,41–0,44; Voynich 0,58–0,74) a shluky častých slov (medián 1,11–1,13; Voynich 1,25–2); u poloviny textů ABA.
- → medián 17 z 21 přes všechny jazykové skupiny, bez výběru textů a bez míchání. Výhrady: tabulky jader a koncovek jsou z Voynichu (fakta o tvaru znaků procházejí zadarmo); počet značek a počet běžných slov jsou dvě volby navíc; bez recenze.

## Paralelní místa: tři kontroly (`scripts/todo_parallels.py`; spočítal agent)
- **skutečné texty** (20 textů z 20 jazykových skupin, výřez 34 863 slov, stránky po 150 slovech), počet míst text / zamíchaný text nad vahou 20: Voynich 213 / 133 (poměr 1,6), Platearius 1002 / 25, Egerton 747 861 / 34, Dioskoridés 860 / 34, čínský herbář 220 / 34 (6,5; nejméně), sanskrt 166 / 11; medián poměru 21. Nad vahou 28: Voynich 14, Platearius 717, sanskrt 98. Doslova shodných slov mezi shodnými 85–97 % (Voynich 53 %); nejdelší doslovná řada medián 13, nejméně 6 (Voynich 4). Krátké receptáře (18 000 slov): poměr 17–44, Voynich 2,0.
- Voynich A: 32 / 25 a 2 / 8, tedy nic nad náhodu; všechno je v B (140 / 67).
- oprava: jedna řada čtyř stejných slov dvakrát existuje (`ol shedy qokedy qokeedy` f75v.47 a f84r.22); zamíchaný text vyrobí taky jednu. Trojic stojících dvakrát 170, v zamíchaném 44.
- **generátor bez obsahu** (`gen_e`, tři semínka, sloučená abeceda, stránky po 150): nad vahou 20 / 24 / 28: rukopis B 175 / 45 / 7 (zamíchaný 108 / 16 / 2), generátor 146–162 / 40–59 / 10–21 (111–137 / 21–28 / 3–7). Doslovných slov 43 % proti 39–46 %; nejdelší řada 4 u obou.
- **stejný arch:** z prvních 220 míst má obě místa na téže stránce 10 (náhodné druhé místo 1,9; zamíchané stránky 11–13), na témž archu 30 (7,3; 31–39), v témž oddílu 134 (53,6; 120–122), u téže ruky 149 z 215 (65,6; 138–144). Zasazeno 60 okopírovaných řad na jinou stránku téhož archu: nalezeno 47, všechny s vahou nad 30, dvojic na témž archu 68.
- **co se mění** (430 dvojic podobných slov; zamíchaný text; náhodná podobná slova): jen začátek 10,9 % (11,5; 10,7), jen koncovka 16,5 % (17,6; 17,2), jen jádro 29,3 % (27,8; 23,9), víc částí 43,3 % (43,2; 48,2); jen vysoký znak 6,0 % (2,9; 2,2).
- **ruce a podoby:** dvě různé ruce spojuje 66 z 215 míst (náhodně 149, zamíchaně 68–80), A s B 21 z 219 (91; 14–18).
- → paralel je řádově míň než v jakémkoli skutečném textu a nejsou doslovné; generátor bez obsahu jich má stejně; opisování uvnitř archu není; „mění se okraje, střed zůstává“ neplatí. Okopírovaných řad je v knize nejvýš kolem deseti.

### 3. 10. 20:48 · Značky + úplnější vzácná slova + silnější obliba po arších (`keyword_cipher.py combo`, 13 textů)
| zkratka | obliba koncovek po arších | fakta: medián / nejvýš | shluky v rozsahu | jednorázová slova v rozsahu | ABA v rozsahu | pokrytí top 10 | entropie slov |
|---|---|---|---|---|---|---|---|
| první dvě + poslední, 8 značek | 0,7 (jako dosud) | 16 / 19 | 1 ze 13 | 0 | 2 | 6 | 6 |
| totéž | 1,5 | 16 / 18 | 5 | 0 | 9 | 4 | 7 |
| totéž | 2,5 | 17 / 18 | 10 | 0 | 13 | 3 | 6 |
| vzácná slova úplněji, 8 značek | 0,7 | 16 / 19 | 1 | 11 | 3 | 5 | 6 |
| totéž | 2,5 | 16 / 20 | 8 | 11 | 12 | 5 | 5 |

- každá ze tří vlastností, na kterých zkratka padala, jde spravit zvlášť: shluky a ABA silnější oblibou koncovek po arších (10 a 13 ze 13), jednorázová slova úplnějším zápisem vzácných slov (11 ze 13).
- dohromady medián zůstává 16–17: co se spraví na jedné straně, ubere na pokrytí deseti nejčastějšími slovy a na entropii slov (v rozsahu u 3–7 textů ze 13). Nejvýš 20 (judeošpanělská bible).
- zisk slova v rozsahu u 9–10 ze 13 ve všech variantách.
- → strop téhle rodiny je kolem 17 z 21 jako medián, 20 jako nejlepší případ. K 21 by bylo potřeba ladit víc voleb najednou proti sítu, a to už by byl stejný kruh jako u generátoru.

## Popisky: sedm otázek od čtenářů spočítaných (`scripts/todo_labels.py`; spočítal agent)
- **řada jednoho jádra u jedné kresby:** neplatí jako pravidlo. Stejné jádro u dvojic popisků jedné skupiny / náhodně: lázně 7,0 / 7,1 %; zodiak celý prstenec 4,0 / 4,0 %, sousedé v prstenci 7,9 / 3,9 % (p < 0,001); farmacie a astronomie jednotlivá p 0,005–0,05 bez shody mezi přepisem a skenem. Koncovka v lázních 16,2 / 13,5 %. Zasazená řada u 10 % skupin se najde v 58–97 %. `okaly okary okar okan` na f80r je příklad, ne typ.
- **móda stránky:** přebytek popiskového slova na vlastní stránce 1,17, u nepopiskových slov se stejným jádrem a koncovkou 1,16. Postavy v lázních 1,38 proti 1,12 (21 slov; zasazený přebytek 1,5× se tam najde jen v 19–23 %).
- **sloučené začátky:** v lázních 1,19 proti 0,97 (p 0,015), se stejnou koncovkou p 0,04–0,07: na hraně. Odříznutí začátku z popisků běžná slova nedělá (`dshedy` → `shedy` je výjimka).
- **poloha v řádku:** přes 80 % výskytů popiskových slov uvnitř řádku; na začátku řádku 5,5–6,4 % proti 9–12 % u stejně častých slov, což dělá tvar (`o-`). `dshedy` 28× z 31 první v řádku, `lol` 16× z 36 poslední.
- **sousední popisky v textu** do dvou řádků: lázně 21,6 / 18,5 %, farmacie 6,6 / 5,4 %, zodiak 8,7 / 9,7 %; astronomie 17,3 / 7,1 %, ale zamíchaný text dá 16,7 (četnost slov).
- **dvojice:** `qokal dar` 7× (ze švu 5,6), `qokal dal` 5× (2,6), `shedy qokaiin` 17× (10,6), `daiin chey qo-` 4× (2,0): nad četnost 2–5×, většinu dělá šev.
- **stejné slovo u stejného druhu věci:** 85 slov popiskem víckrát, 55 u více druhů; stejný druh 46,5 % dvojic, při rozdání uvnitř oddílu 46,4 %.
- `olkeedy` a `olkol` na f82v ve výšce své postavy: čekaný počet takových shod náhodou na čtyřech stránkách kolem tří, viděny dvě.
- → moje tvrzení z odpoledne („popisky jedné kresby jsou obměny jednoho jádra“) bylo zobecnění z jedné stránky; opraveno v `HYPOTHESES.md`, `KARTA.md`, `docs/pozorovani/strom_slovnik.md`, FAKTA P15.

### 3. 10. 20:48 · Pravidla polohy viděná očima (`todo_rules.py`, ruce 1 / 2 / 3)
- **před `q` žádná značka:** 0 z 205 / 233 / 76 řádků začínajících na `q`; čekáno nejméně 26 / 45 / 7. Ani `gallows + q` na začátku odstavce (0 ze 227 / 169 / 294).
- **neotvírá řádek:** holé `aiin`/`ain` 1/82, 0/188, 0/274 (čekáno 10,2 / 21,2 / 27,5); `dy` 2/120, 0/93, 0/18; `ckh-` u ruky 1 1/141 (20,5).
- **`am`:** na konci řádku 11/12, 16/20, 27/35; „jen“ u rukou 2 a 3 neplatí.
- **volné `s`:** před `a`/`o` 83/165, 55/61, 28/33; před `q` 0 ve všech rukách.
- **`-ed` + konec:** po `ed` je `y` v 92 % / 80 % (ruce 2 / 3); kosinus jader proti `-edy` 0,88 / 0,84, strop 0,93 / 0,95.
- **otvíráky v receptech:** `y cheeo l` + `k`/`t` 12× proti 3,3 ± 1,5 se zachovaným švem; `daiin shey` 4× proti 2,2 ± 1,4.
- **`X s Y`:** stejná koncovka 7× proti 12,1; zasazená spojka z +7,1; skutečné spojky 12 z 15 jazyků.
- **`dain`/`daiin`:** žádná vazba na místo; korelace počtu čárek mezi kmeny po stránkách +0,76 / +0,70.
- **G1 proti T4b:** `-edy` po `-edy` 534; čekáno 331 (nic drženo), 384 (stránka), 410 (stránka a místo), 461 (i šev), 476 (řádek). Ob slovo stejný poměr 1,22.
- **čárky po arších, ruka 2:** lázně M1 68 %, M2 27 %, M3 35 %, M4 53 %, M5 69 %; herbář 5–28 %.
- → většina pravidel jsou důsledky řádku a švu; nové jsou P21, P23, P25, P29.

### 3. 10. 20:48 · Písma a síto (`todo_scripts.py`)
- **míra po sloučení tvarů:** skutečný text v písmu 50:50 při 23 000 slovech 0,108 / 0,357 / 0,794 (5 % / medián / 95 %), stará míra 0,000 / 0,002 / 0,019. Při 11 000 slovech nejméně 0,049. Voynich 0,001 / 0,001 / 0,002; zasazený partner 10 % dá 0,03–0,05, 5 % se ztratí.
- **za švem (znaky):** ruka 3 má 25,9 proti 8,2 ± 4,0 (0 z 60 zamíchání), ruce 1 a 2 se neliší. Čtu jako širší šev.
- **síto férově:** podíl splněných faktů 0,18–0,29, prostý text 0,24.
- **tvar podle souseda:** −0,03 až −0,17 bitu na znak.
- **zkratka, bloky 100 / 50:** texty se shluky 12 a 15 z 16 v rozsahu (při 300 jen 4); medián 17, nejvýš 19.
- **pokrytí top 10:** podklad 0,214 → slití 0,249 → volná koncovka 0,144 → předpona 0,113.

### 3. 10. 20:48 · Kresby lázní ze skenů (`docs/pozorovani/obrazky_lazne.md`)
- asi 231 postav na 19 stránkách, f76r jen text; počty u překrývajících se postav ±2.
- opakování: řada žen v dlouhé zelené kádi (f75v, f78v, f81r, f81v, f84r); dva bazény nad sebou s oblakem v rohu (f78r, f84v); svislý sloupec postav v kádích na levém okraji (f76v, f77r, f79r, f79v, f80v, f83r).

### 3. 10. 20:48 · Zodiak a astronomie přes popisky; začátky prstenců (`ring_start.py`)
- čtení: smysl nevychází; pozorování v `docs/pozorovani/popisky_zodiak_astro.md`.
- zodiak, 36 prstenců a paprsků: popisek vlastní stránky mezi prvními třemi slovy 22,2 % (8); jinde v prstenci 8 % (jak psáno), 17 % (bez začátku); popisky jedné cizí stránky zodiaku 11,9 % (jak psáno), 16,9 % (bez začátku).
- astronomie a kosmologie: 4 % proti 8–12 %.
- → přebytek dělá tvar slova: první slova prstenců vypadají jako popisky.

### 3. 10. 20:48 · Písařské opravy na skenech (`docs/pozorovani/opravy.md`)
- 34 míst v přepisu: 20× `<!corr?>`, 1× `<!erased?>`, 11 poznámek ke znaku, 2 poznámky o dopsaném textu na f58v.
- podle druhu: přepsaný znak 6, znak nad řádkem 3, vymazané místo 2, kaňka nebo zalitý znak 7, dotažení tmavším inkoustem 3, dopsaný text 2, skvrna 4, nic nebo neověřeno 7.
- jisté: f78r.29 (setřená plocha na dva tři znaky mezi `chy` a `ol`), f81v.13 (znak nad `dched`), f58v.3.
- f79r.21 `okaos`: předposlední znak obtažený, snad `o` přes `l` (`okal` 156×); směr změny nejde poznat.
- namátka f9r, f33v, f75r, f82v, f104r, f111v: nový kandidát jen f111v.10 v `qoksheo`.

### 3. 10. 20:48 · Dluhy v měření (`todo_debts.py`)
- **ruka 4, prstence (74, 1 985 slov):** bity na znak 2,09; koncovek na 90 % slov 21; šev 213 mbit (ruka 1 202–246, ruce 2 a 3 259–363); značka na začátku 16 %; začátek na `o` 55 ze 74; `-am` na konci 5,5 %; `aiin` místo `ain` 91 %; `t` místo `k` 52 %; jednorázových slov 74 %.
- **seriace:** cesty `D2 F3 E2 E1 G2 N1 | M5 M4 M1 M2 M3` (ruka 2), `H2 | Q2 T3 T2 T4 T5 T1 T6` (ruka 3); sousedé z jedné složky u ruky 2 5 z 10 (p 0,004).
- **rozptyl síta, B:** bity na znak 1,887 ± 0,015; shluky 1,54 ± 0,05 (půlky 1,62 / 1,35); počasí koncovek 169 ± 6 (175 / 125); zisk slova 0,005 ± 0,001.
- **A mimo rozsahy B:** Zipf 0,70, `qok` po `-y` 0,33, shoda koncovek sousedů 1,14, vazba na hranici slov 0,139.
- **A × B:** pokrytí slovy 0,55–0,60 (táž kniha 0,67, jiná kniha 0,47); společná jádra 0,82–0,86.
- **Ponzi:** I2 a I11 reprodukovány přesně (46,8 % a 59,7 %).
- **slabiky:** slova 1,30 medián, slabiky 1,17, písmena 0,92; rukopis 1,51 / 1,81 / 1,39.
- nespočitatelné z dat projektu: kalibrace začátků řádků (chybí přepisy s rukopisnými řádky), priorita „stavu archu“ v literatuře (rešerše).

### 3. 10. 20:48 · Pátá recenze (hesla ve zkratce, strom, zodiak, názvy)
- **síto nad podklady bez obsahu, 6 skupin:** skutečný text 15, 16, 17, 17, 17, 18; zamíchaná slova 17, 17, 17, 17, 17, 18; Zipfův šum 18 × 6; každé slovo nový řetězec 11–12.
- **návaznost po krocích** (podklad / jednotky zkratky / zapsaný text / jen jádra): Platearius se značkami 0,228 / 0,079 / 0,020 / 0,049; střední angličtina 0,021 / 0,025 / 0,008 / 0,028; Crescenzi 0,047 / 0,033 / 0,010 / 0,044; řečtina 0,062 / 0,053 / 0,011 / 0,060. Voynich B 0,005 celá slova, 0,003 jádra; A 0,003 / 0,000.
- **zasazená vazba** 0,06–0,22 bitu v podkladu → 0,004–0,025 po zkratce (10 z 10 případů pod prahem).
- **slova:** doloženo v B 24–32 % tokenů; nejčastější tvary `qokkdy`, `qoklkdy`, `qokchckheey`; čtyři nejčastější jádra 30–40 % slov (Voynich 53 %).
- **zodiak, tvrdší kontroly** (začátek a směr pro každý prstenec zvlášť): Voynich sousedé +1,3 sd; římské číslice 100 % +12,1, 50 % +2,3, 30 % +1,4; latinské číslovky pokaždé jinak zkrácené 100 % +5,7, 50 % +1,9, 30 % +0,5. Nejsilnější argument: jen 8,9 % typů stojí na dvou a více stránkách.
- **názvy:** zasazené přesně 10/10; každý druhý s jedním jiným písmenem 3–6/10; každý 0–3/10; s `ot-`/`ok-` vpředu 0/10. Nula mírně nadsazená (414–417 typů proti 380).
- **strom:** po rozdání podle pravidla má `qo-` 92–94 % slov s `k`/`t`; stejný tvar ve vzdálenosti 2 uvnitř řádku proti přes zlom: 11,3 / 6,4, 14,7 / 8,2, 9,1 / 1,7 na tisíc.
- **`leaf_test.py`:** slévá panely skládaných listů do jednoho listu; závěr I19 drží.

### 3. 10. 20:48 · Kontroly očima (`docs/pozorovani/ocima_kontroly.md`)
- **kusy rostlin:** opakovaná slova `okol` 4×, `otoldy` 3×, po 2× `otaldy`, `otory`, `okeody`, `oky`, `otaly`, `otoky`, `okaiin`, `chor`, `dar`, `otor`; stejný popisek 19 dvojic, podobné 3; náhodné 19, podobné 4. 9 z 12 opakovaných slov stojí i mimo farmacii.
- **f66r:** řádky 18–32 mají 17 znaků na 15 řádků; sloupec slov má vlastní krok, zhruba slovo na dva řádky.
- **paralely:** opis 0, možná 3, nic 7; f76r.17 ↔ f83r.24 četl čtenář na skenu jinak zarovnané než skript (řádky f76r.19 a f83r.25), k ověření.

### 3. 10. 20:48 · Otočná síť (`rotating_web.py`, 635 textů po 12 000 písmenech)
- rukopis (ruce 1 / 2 / 3): koncovka → další koncovka 0,034 / 0,048 / 0,048; koncovka → další jádro 0,027 / 0,064 / 0,058; rovnoměrnost koncovek 0,84 / 0,93 / 0,94.
- síť, písmena podle četnosti: věnec se posouvá 0,102 (0,015–0,621) / 0,013 / 0,987; věnec se nastaví 0,479 (0,093–1,112) / 0,000 / 1,000; bez otáčení 0,110 / 0,036 / 0,844.
- síť, písmena rovnoměrně po směrech: posouvá 0,030 (0,006–0,341) / 0,007 / 0,990; nastaví 0,032 (0,001–0,225) / 0,000 / 1,000; bez otáčení 0,158 / 0,031 / 0,989.
- → míra nerozliší; rozhoduje velikost slovníku a to, že na souseda reaguje začátek slova.

### 3. 10. 20:48 · Kotvy (`todo_anchors.py`)
- **rostliny:** výlučné tvary na 100 slov 7,54 (zamícháno 7,52; se zasazenými jmény 7,69); výlučné opakované 0,04 na stránku (0,02; zasazeno 0,12). Egerton 747: jméno výlučné a opakované u 10 % hesel, Macer 23 %. Stejný rod, 134 párů: 0,16 proti 0,18 ± 0,04; Egerton stejné první slovo nadpisu 0,40 proti 0,03.
- **shluky bez návaznosti:** jediný text se ziskem do 0,025 je `sanskrit_vagbhata_astangahrdaya` (0,020; entropie slova 13,3 bitu, zisk tam nejde změřit).
- **řady ruky 2:** šestice `ol chedy qokain ol chey qokain` (f75v.46–47, f80v.31); pětice `chedy qokedy qokedy qokedy chedy` 3×; kontroly čtveřic: celý text 2,2, stránka 5,7, řádek 8,1, stránka se švem 17,7, řádek se švem 26,9 (přesune jen 16 % slov).
- **návod na A:** nejlepší volby reuse 0,12, fresh 0,3, zásoba 150 jader; nesedí poslední znak proti slovu (2,5–2,7 proti 1,28), vazba přes hranici slova (0,10 proti 0,139), ABA (3,1–3,9 proti 1,86).

### 3. 10. 20:48 · Návaznost na jádrech po zkratce (`core_gain.py`, 63 skupin)
- Voynich A 0,000, B 0,003; ruce 1 / 2 / 3 0,000 / 0,001 / 0,001.
- značky: nejméně 0,009 (`sanskrit_pancatantra`), 5 % 0,013, medián 0,047, nejvýš 0,300; zamíchané 0,000–0,002.
- vynechaná běžná slova: nejméně 0,004, 5 % 0,006, medián 0,034, nejvýš 0,363; pod 0,005 jeden text, pod 0,010 sedm.
- první běh měl chybu (proces z poolu si nechal přepnuté čtení zamíchaného textu, většina „skutečných“ běhů byla zamíchaná); čísla výše jsou z opraveného.
- třetí pravidlo (použitá koncovka ke značce, jak je na obrázku M5): písmena podle četnosti 0,478 (0,092–1,111) / 0,000 / 1,000; rovnoměrně po směrech 0,032 (0,002–0,225) / 0,000 / 1,000. Stejné jako „věnec se nastaví“.

### 3. 10. 20:48 · Rodina úsporných šifer (`cipher_family.py`, `data/cipher_family_run1.txt`; první dávka, jeden text z každé jazykové skupiny, 20 000 slov)
Pořadí čísel u každé šifry: medián faktů z 21 / návaznost slov / návaznost na jádrech / koncovka → další jádro / podíl čtyř nejčastějších jader / znaků na písmeno vstupu. Všechno mediány.
- **Voynich:** návaznost slov 0,005 (B), jádra 0,000 (A) a 0,003 (B); koncovka → další jádro 0,030 (A), 0,082 (B); místo v řádku → koncovka 0,026 (A), 0,045 (B); čtyři jádra 45 % (A), 53 % (B).
- **dvojice písmen** (63 textů): 13 / 0,151 / 0,055 / 0,022 / 50 % / 1,81. Nejvíc faktů 16 (`oldnorse_brennu_njals_saga`); návaznost slov nejméně 0,016, do 0,025 jeden text; jádra nejméně 0,009.
- **slabiky** (50): 10 / 0,636 / 0,521 / 0,046 / 25 % / 1,79. Návaznost slov nejméně 0,220.
- **trojice písmen** (63): 7 / 0,112 / 0,014 / 0,009 / 45 % / 1,38. Návaznost slov nejméně 0,006, do 0,025 pět textů; padá na stavbě slova (bity na znak, šev, začátky před `k` a `ch` u všech 63).
- **souhlásky po dvojicích** (50): 12 / 0,065 / 0,013 / 0,013 / 54 % / 1,81. Návaznost slov nejméně 0,024, do 0,025 jeden text.
- **dvojice, oba kruhy se točí** (63): 13 / 0,011 / 0,003 / 0,255 / 34 % / 1,89. Návaznost slov do 0,025 u 56 textů; koncovka → jádro nejméně 0,074.
- **slabiky, oba kruhy se točí** (50): 11 / 0,001 / 0,000 / 0,205 / 15 % / 1,92. Návaznost do 0,025 u všech 50; koncovka → jádro nejméně 0,123.
- **slabiky, krok po řádku** (50): 10 / 0,099 / 0,040 / 0,051 / 16 % / 1,87. Místo v řádku → koncovka 0,050 (rukopis 0,026 a 0,045; u ostatních šifer 0,000).
- **slabiky, běžící klíč** (50): 12 / 0,000 / 0,000 / 0,000 / 9 % / 2,02. Čtyři jádra nejvýš 14 %.
- **slabiky, klíč ze vstupu** (50): 9 / 0,239 / 0,260 / 0,058 / 10 % / 2,02.
- **kontrola, zamíchaná písmena** (63): 14 / 0,004 / 0,000 / 0,000 / 50 % / 1,81. Nejvíc faktů 15.
- slova, která šifry napíšou a která stojí v podobě B: medián 35–53 % podle šifry.
- → v pořadí řeči návaznost 0,07–0,64; stav po slově pořadí schová u tří šifer z pěti, a ty buď nechají stopu koncovka → jádro (0,2 bitu), nebo srovnají četnosti jader (9–34 %); nerovné četnosti a nulové pořadí zároveň žádná. Slovo ze dvou písmen umí nejvýš 18 × 18 slov. Druhá dávka (indikátor, klíč u části slov, výplň, řádek na přeskáčku, první slabiky) se počítá.

### 3. 10. 20:48 · Kotouč po dvojicích písmen (`disc_cipher.py`, `data/disc_cipher_run.txt`; 574 textů po 12 000 slovech)
- Voynich: jádro → další jádro 0,000 (A), 0,003 (B).
- kotouč: nejméně 0,008, 5 % 0,027, medián 0,088, nejvýš 0,574; do 0,005 žádný text.
- tatáž písmena zamíchaná: medián 0,000, nejvýš 0,001.
- nejníž: `amharic_bible_nt` 0,008, `arabic_ibn_zuhr_taysir` 0,012, pak tři arabské a jeden perský text po 0,013 až 0,014.

### 3. 10. 20:48 · T5: sloupec znaků na f49v (`todo_mechanism.py` oddíl t5, `margin_key.py`, `column_f49v.py`)
- **sloupec** se sloučením `f` = `p`, `@192;` = `r`: `p o r y e ɔ k s p o r y e ɔ @164; p o r y e ɔ d y e k y`; řada `p o r y e ɔ` třikrát přesně; cykly nehledí na hranice odstavců; arabské 1–5 stojí u druhého až šestého znaku (`o r y e ɔ`), `p` číslo nemá.
- **stejný znak proti různému, f49v** (25 dvojic): společná jádra 0,134 / 0,120, p 0,249; profil koncovek 0,537 / 0,463, p 0,070; první slovo 0,342 / 0,358, p 0,619; stejný první znak 0,280 / 0,180, p 0,163.
- **síla:** zasazená paleta koncovek podle znaku je vidět při podílu slov 0,25 / 0,50 / 0,75 ve 43 / 93 / 100 % běhů; paleta jader v 17 / 90 / 100 %.
- **f76r** (11 dvojic): jádra p 0,987, koncovky p 0,891, první slovo p 0,081, první znak p 0,951; síla menší (koncovky 12 / 55 / 70 / 85 %). **f66r:** 34 znaků sloupce proti 20 řádkům, spárovat nejde, nepočítáno.
- **začátky řádků f49v** (proti 88 stránkám ruky 1): na `y`, `d`, `s` začíná 12 % řádků (nejméně 0 %, medián 38 %, nejvýš 69 %; stejně nebo níž 5 z 88); první slovo = písmeno + známé slovo 46 % (medián 47 %, stejně nebo níž 43 z 88); první znaky řádků `q` 8, `ch` 5, `o` 5, `sh` 2, `d` 2, `k`, `f`, `t`, `y` po 1; znak sloupce = první znak řádku v 1 případě z 20.
- **společná skupina znaků pod jedním znakem sloupce:** první slovo: `oke` ve 4 z 5 řádků pod `y`, ve 2 z ostatních 21; při zamíchání stejně silné v 600 z 5 000. Kterékoli slovo: `cha` ve 3 ze 4 řádků pod `e`; při zamíchání 1 716 z 5 000.
- **stejné místo ve třech cyklech proti různému:** společná slova −0,006 (zamíchání stejně vysoko v 3 672 z 5 000), jádra −0,002 (2 634), první znak +0,019 (2 627), podobnost počtu slov −0,207 (3 850).
- → značka o obsahu řádku neříká nic měřitelného; řada je značka `p` a pět očíslovaných znaků. Srovnání s kruhem sedmnácti znaků na f57v: vysoká priorita.

### 3. 10. 20:48 · Řada značek f49v, f57v, f66r (`column_f66r.py`, `column_ring_order.py`; `docs/pozorovani/rada_znacek.md`)
- z přepisu, se ztotožněním `e` = `c` a oblouček = `@172`: sloupec f49v proti pořadí kruhu 7 kroků zpět (zamícháno 12,1; 7 z 20 000), 11 kroků o 1 až 3 místa (3,6; 0 z 20 000).
- kontrola tvarů na skenech: oblouček ≠ `@172`, `e` proti `c` nejde poznat, „dvojka“ = 12. místo kruhu, ne 4. S jistými tvary dá stejně dobré pořadí 330 ze 720 pořadí šestice (46 %). → nález o pořadí stažen.
- obstálo: společné tvary `p o r 2 y k d`; kruh i sloupec rozlišují dva tvary `r`; `c @172` na f66r = 16. a 17. místo kruhu ve stejném pořadí; číslice 1 až 5 u druhého až šestého znaku, inkoust barvou stejný.
- f66r proti pořadí kruhu: 12 kroků zpět (14,5; 9 %), nejdelší průchod 5 (7 %). Sloupec slov: `salf fary qotesy qolsa raral` jinde 0×; `rary dary fary`, `sals salf saly`.

### 3. 10. 20:48 · Druhá dávka úsporných šifer (`cipher_family.py`, `data/cipher_family_run2.txt`)
- sloupce: fakta z 21 / návaznost slov / jádra / koncovka → jádro / čtyři jádra / délka (mediány).
- indikátor 14 / 0,042 / 0,039 / 0,004 / 76 % / 3,3; klíč u čtvrtiny 9 / 0,198 / 0,119 / 0,020 / 21 % / 1,9; u poloviny 10 / 0,032 / 0,010 / 0,007 / 17 % / 1,9; u tří čtvrtin 12 / 0,000 / 0,000 / 0,001 / 9 % / 2,0; výplň 11 / 0,082 / 0,099 / 0,011 / 45 % / 2,4; řádek na přeskáčku 9 / 0,164 / 0,090 / 0,014 / 25 % / 1,8; první slabiky 10 / 0,279 / 0,129 / 0,017 / 32 % / 1,7.
- → žádná nedá zároveň nerovná jádra a nulovou návaznost; nejblíž indikátor (nejníž 0,028).

### 3. 10. 20:48 · Hledání dalších značek (`setting_marks.py`, `docs/pozorovani/okraje_skenu.md`)
- přepis: `o r y e` svisle 0×; kus řady f57v o 4+ znacích 0×; hlavička archu ne (272, 571, 347 z 1000).
- první znak řádku: stejný pod sebou 267 proti 492 ± 19; o dva řádky níž 569; směr `q` nad `ch` 37:12, `q` nad `y` 41:18, `y` nad `d` 58:33, `q` nad `sh` 37:18; nesouměrnost 130 proti 77 ± 10, 0 z 1000.
- skeny: 207 prohlédnuto, asi 135 bez nálezu; stupnice v kresbách na f67r2, f67v, rozetách, f70r1, f69r.

### 3. 10. 20:48 · Je f66r slovník? (`glossary_f66r.py`)
- slovo končí znakem u sebe 4 z 15 (rozdáno znovu 1,66; 662 z 20 000); tím nebo znakem pod ním 5 (2,19; 405 z 20 000); začíná jím 1 (1,74).
- slova u stejné dvojice znaků (`rary`, `fary` u `y o`): podobnost 0,75 proti 0,25 (1138 z 20 000).
- slovo v řádku textu ve své výšce 0 z 15; o jeden znak jiné 2 (1,20). Na stránce stojí 2 z 15 slov; blízké dvojče má 11 z 15 (slova stejné délky z ruky 5: 12,8).

### 3. 10. 20:48 · f57v: jednotlivé znaky v prstencích 1, 3, 4
- 1. prstenec 15 jednotlivých znaků ze 47 kusů (32 %); 3. prstenec 11 z 31 (35 %); 4. prstenec 27 z 34 (79 %).
- jiné kruhové texty s 20 a více slovy (57): medián 3,1 %, nejvíc 17 % (rozety); odstavcový text 3,3 %.
- položky „značky + slovo“: `[o][d] soefchees`, `[f][o] rkedam`, `[sh] ofol`, `[s][y] daiir`, `[a][r] opaiin`, `[d][o][l] shkeal`, `[o][k] sher`; `[o][d] okeeod`, `[l][o] lkeeol`, `[s][y] chedaiin`, `[k] eeety`, `[x] deeodal`, `[ch] kedar`.

### 3. 10. 20:48 · f57v proměřená na skenu (`docs/pozorovani/f57v_kotouc.md`, `scripts/ring_strips.py`)
- střed (1728, 1459), osm kružnic do 3 bodů; poloměry 514 až 1180; začátky řady 308,6°, 46,3°, 135,2°, 219,9°; čtvrtiny 97,8°, 89,1°, 84,5°, 88,6°.
- zarovnání značek s prstenci 1 / 3 / 4: vzdálenost od nejbližšího začátku slova 1,96° / 3,33° / 3,67°, při pootočení 1,98° / 3,32° / 3,37° (stejně dobrých pootočení 43 / 57 / 99 %).
- čtvrtiny, stejné slovo / první znak / poslední znak: 1. prstenec 0 / 13 / 13 (posuny 0,25 / 13,1 / 12,0); 3. prstenec 0 / 13 / 2 (0,7 / 8,9 / 10,8).
- rozteč značek 2,5° až 8,0°, korelace se šířkou znaku 0,59.
- položky: začíná první značkou / končí poslední / obojí 2 / 2 / 1 z 15 (zamíchání 1,40 / 0,86 / 0,33; 42 / 21 / 30 %). `o d` v 1. a 3. prstenci posun 4,4°, `s y` 5,4°.
- → stránka není tabulka čtená po paprsku; moje pozorování „slovo začíná první značkou a končí druhou“ staženo.

### 3. 10. 20:48 · Testy mechanismů T1 až T4, T6, T7 (`todo_mechanism.py`, `data/todo_mechanism_run.txt`; sepsáno v `docs/archiv/hypotezy_agenti/mechanismus.md`, oddíl 5)
- **T1, obliba koncovek archu jako poloha na kruhu.** Sloupce: osa 2 / osa 1, prstenec, oblouk na odložené polovině (odchylek nad náhodnými pořadími), sousedé. Ruka 1, 23 archů: 0,44 / 0,35 / 0,09 (+2,0) / 0,20 (+3,4). Zasazený kotouč 0,61 / 0,35 / 0,24 (+6,0) / 0,21; rodiny 0,54 / 0,49 / 0,25 / 0,35; zvyky 0,66 / 0,48 / 0,03 / 0,03. Ruka 2 po stránkách 0,34 / 0,50 / 0,04 / 0,14, po arších 0,31 / 0,13 / 0,10 / 0,29. Ruka 3 po stránkách 0,42 / 0,32 / 0,00 / −0,01; zasazený kotouč tam dá oblouk 0,08, test nemá sílu. 82 textů: prstenec 5 % 0,39, medián 0,55. → nerozhodnuto; čistý kotouč se nepotvrdil, šestnáct nezávislých zvyků taky ne.
- **T2, rovnoměrná slova jako značky.** Rovnoměrných z 60 / pod částmi / značky: ruka 1 49 / 0 / 0; ruka 2 35 / 1 / 0; ruka 3 49 / 5 / 5 (`chedy` 1,17 proti 2,06, `ol` 0,85 proti 1,58, `chckhy`, `air`, `okair`); `gen_e` 49 / 2 / 2; `gen_d` 48 / 2 / 2 (`ol`, `chckhy`); zkratka M2 latina 57 / 3 / 3, italština 54 / 3 / 3. Zasazená pevná slova: 26 ze 40, falešně 2,1 na text. 409 textů, podíl rovnoměrných mezi 20 nejčastějšími: 5 % 0,40, medián 0,70; ruka 1 0,65, ruka 3 0,60, ruka 2 0,25. → předpověď M2 se nepotvrdila; na zkratce M2 test selhává (3 z 55), takže ji nevylučuje.
- **T3, odklíčování švu.** Předběžný krok: ruka 1 531, ruka 2 821, ruka 3 686, `gen_e` 1 334 (výběr nejvíc 66); zasazený klíč 6 a 15, s pětinou chyb 47 a 79. Zisk z předchozí číslice / uvnitř dvojice / přes dvojice / bez přeznačení: ruka 1 +0,002 / −0,017 / +0,009 / +0,006; ruka 2 +0,046 / +0,037 / +0,054 / +0,056; ruka 3 +0,038 / +0,032 / +0,024 / +0,048; `gen_e` +0,022 / +0,018 / +0,014 / +0,016; zasazený klíč latina +0,105 / +0,443 / +0,034 / +0,022, italština +0,138 / +0,500 / +0,026 / +0,023. Řetěz švu: ruka 2 +0,014, ruka 3 +0,003. → M4 neplatí. Vedle: druh začátku → druh začátku dalšího slova o 0,03 až 0,04 bitu nad šev u rukou 2 a 3.
- **T4, třídy koncovek.** Všech 16 koncovek, bez slučování / 4 třídy (95 % náhodných): ruka 1 0,34 / 0,63 (0,42); ruka 2 0,35 / 0,67 (0,48); ruka 3 0,31 / 0,65 (0,44); `gen_e` 0,29 / 0,48 (0,38). Jen 12 plných: ruka 1 0,30 / 0,47 (0,40); ruka 2 0,23 / 0,34 (0,30); ruka 3 0,23 / 0,40 (0,30); `gen_e` 0,26 / 0,29 (0,33). Zasazené třídy do ruky 3 při 100 / 50 / 25 %: 1,00 / 0,31 / 0,23. Přenos tříd ruka 2 → 3 0,42, ruka 3 → 2 0,39. Texty s 5 třídami 5 % 0,65, medián 0,85. → skok nepřišel; společné skupiny `al ar am ain`, `ey edy`, `eey eedy`.
- **T6, začátky řádků po kruhu.** Krok po kruhu na odložené polovině: A +0,100 (1 014 přechodů), B +0,064 (1 314), `gen_e` −0,013. Zamíchané řádky +0,016 a +0,013 (nejvíc +0,076 a +0,051); jen vyhýbání +0,005 a +0,002; zasazený kruh s celou vazbou +0,191 a +0,159, s poloviční +0,076 a +0,063; náhodné obliby dvojic +0,097 a +0,087 (18 a 32 běhů ze 40 aspoň jako rukopis). Stejný znak pod sebou 5,9 % (A) a 12,2 % (B), podle četností 15,3 a 15,7 %. Celková vazba 0,235 / 0,144 / 0,034 bitu. → kruh se nepotvrdil, pouhé vyhýbání nestačí.
- **T7, popisky jedné kresby.** 62 skupin, 3 117 dvojic. Proti popiskům oddílu: stejné jádro 3,66 | 2,84 % (+1,5), vzdálenost 0,68 | 0,70 (−3,2), stejné dvojice 22 | 10,2 (+3,4). Proti koncům řádků stránky: 3,36 | 2,95, 0,71 | 0,76 (−6,3), 6 | 17,5. Proti slovům textu stránky stejné délky: 3,65 | 4,89 (−1,8), 0,67 | 0,66 (+0,7), 21 | 41,2 (−3,0). Kontroly, stejné dvojice: jména 0 | 5,7 (−2,4); římská čísla od 1 0 | 242,6 (−15,2); deset tříd se dvěma oblíbenými 729 | 465,2 (+8,4). → popisky jsou slova ve stavu stránky, ne řada a ne jména po jednom.

### 3. 10. 20:48 · Slovo jako deset míst a jako tři části (`slot_rings.py`, `data/slot_rings_run.txt`, `data/slot_pieces_run.txt`; `docs/pozorovani/krouzky.md`)
- vzorec: začátek, lavice, vysoký znak, lavice 2, počet `e`, a/o, počet `i`, `d`, koncový znak, `y`. Slov ve vzorci: ruka 1 77,8 % z 10 481, ruka 2 74,8 % z 10 806, ruka 3 69,2 % z 11 703.
- bitů na slovo 8,46 / 7,82 / 8,34; deset volných míst 12,50 / 12,83 / 13,13; různých nastavení 1 317 / 935 / 1 169 z možných 116 640 / 77 760 / 93 312.
- nejsilnější vazby uvnitř slova (nad zamícháním uvnitř stránky): a/o a koncový znak 0,588 / 0,645 / 0,663; počet `i` a koncový znak 0,524 / 0,563 / 0,606; koncový znak a `y` 0,402 / 0,662 / 0,590; začátek a vysoký znak 0,359 / 0,401 / 0,401.
- mezi slovy: koncový znak → začátek dalšího 0,024 / 0,142 / 0,116; `y` → začátek dalšího 0,019 / 0,140 / 0,122. Totéž místo v sousedních slovech nejvýš 0,040 (vysoký znak, ruka 3).
- počet `e` stejný v sousedních slovech 68,1 / 48,4 / 47,5 % (zamícháno 62,2 / 45,3 / 42,4), o jednu jinde 23,4 / 38,7 / 35,7 % (26,8 / 39,6 / 36,4); počet `i` jako zamíchaný.
- **přední kus** (ruce 1 / 2 / 3 / všechny): různých 119 / 111 / 109 / 147; nad 0,5 % 31 / 25 / 27 / 29; nad 1 % 24 / 17 / 15 / 17; nad 2 % 11 / 12 / 11 / 11; na 90 % slov stačí 28 / 23 / 24 / 27; 17 nejčastějších pokryje 78,8 / 86,6 / 85,0 / 82,5 %; bitů 4,73 / 4,55 / 4,53 / 4,72.
- **zadní kus:** různých 71 / 59 / 71 / 87; nad 0,5 % 23 / 18 / 19 / 18; nad 1 % 14 / 13 / 16 / 15; nad 2 % 11 / 11 / 13 / 13; na 90 % stačí 15 / 12 / 14 / 14; 17 nejčastějších pokryje 92,5 / 95,9 / 94,2 / 93,7 %; bitů 3,88 / 3,64 / 3,94 / 4,00.
- **vazby tří částí nad zamícháním:** přední a zadní kus 0,559 / 0,744 / 0,584 / 0,624; přední kus a počet `e` 0,129 / 0,347 / 0,329 / 0,241; počet `e` a zadní kus 0,124 / 0,488 / 0,482 / 0,355. Tři volné části 9,60 / 9,53 / 9,93 / 10,02 bitu, slovo 8,46 / 7,82 / 8,34 / 8,66.
- dva kotouče po 17 a počítadlo se třemi polohami: 867 nastavení píše 859 různých slov, 16 nastavení sdílí slovo s jiným.
- f49v: podíl slov řádku se znakem značky, vlastní řádek minus ostatní −0,038; při zamíchání značek stejně nebo víc 4 029 z 5 000.
- → slovo jsou tři části, ne deset míst, ale ani tři části nejsou nezávislé; sedmnáctka u předního kusu je věc prahu a ruky.

### 3. 10. 20:48 · Třetí dávka úsporných šifer: dva kotouče a počítadlo e, M7 (`cipher_family.py`, `data/cipher_family_run3.txt`; 50 textů)
- Voynich: A prvních 10 000 slov 2 378 různých, 68 % jednou; B prvních 10 000 slov 1 807, 65 %; B prvních 20 000 slov 3 290, 65 %.
- sloupce: fakta z 21 / návaznost slov / jádra / koncovka → jádro / čtyři jádra / délka (mediány).
- podoba A (zadní kotouč otočený jednou za arch): 10 / 0,277 / 0,032 / 0,026 / 51 % / 1,38. Návaznost slov nejméně 0,067. Různých slov na 10 000 slov 723 (337 až 823), jednou 14 %; na 20 000 slov 797 (397 až 851), jednou 8 %.
- podoba B (oba kotouče se točí po každém slově): 9 / 0,003 / 0,002 / 0,072 / 51 % / 1,39. Návaznost slov do 0,025 u 48 textů z 50, jádra do 0,005 u 42. Různých slov na 10 000 slov 823 (519 až 857), jednou 10 %; na 20 000 slov 855 (630 až 858), jednou 2 %.
- slova, která šifra napíše a která stojí v podobě B: medián 55 % (A) a 44 % (B).
- → podoba B sedí ve čtyřech mírách (pořadí, jádra, stopa po stavu, nerovná jádra) a padá na slovníku: 855 různých slov proti 3 290 a 2 % jednorázových proti 65 %.

### 3. 10. 20:48 · Jak velký slovník dají malé kotouče (`vocabulary_of_discs.py`, `data/vocabulary_of_discs_run.txt`; 50 textů v latince, prvních 20 000 slov)
- Voynich A: 11 231 slov, 2 578 různých, 67 % jednou. Voynich B: 20 000 slov, 3 290 různých, 65 % jednou.
- slova textů sama: medián 3 442 různých, 57 % jednou.
- jedno nastavení na slabiku: 794 (285 až 867), jednou 13 % (0 až 23 %); 1,00 nastavení na slovo.
- vzácné slabiky hláskované dvěma nastaveními: 1 114 (285 až 3 009), jednou 32 % (17 až 55 %); 1,03 nastavení na slovo.
- totéž s volnými tvary: 2 392 (794 až 5 035), jednou 41 % (30 až 59 %).
- jedno psané slovo za slovo textu: 3 425 (1 059 až 15 812), jednou 57 % (19 až 89 %); 1,80 nastavení na slovo.
- totéž s volnými tvary: 5 396 (2 108 až 17 470), jednou 65 % (39 až 92 %).
- → velikost a tvar slovníku rukopisu odpovídá tomu, že psané slovo je slovo textu, ne slabika.

### 3. 10. 20:48 · Dluhy na skenech (`docs/pozorovani/skeny_dluhy.md`, `data/f66r_sloupce.tsv`, `data/scans/f49v_full.jpg`)
- f49v stažena v 2 935 × 3 769 bodech (dřív 1 500 × 1 926); znak sloupce má 20 až 45 bodů. f66r větší než 2 793 × 3 707 služba nedá. Většina herbáře je ve složce v šířce 1 500.
- `e` ze sloupce f49v proti 16. místu řady f57v: řádky 13, 20, 24 ne (kulaté `c` bez dlouhého tahu), řádek 5 nejde poznat. Znak řady je asi 45 bodů široký a 25 vysoký.
- oblouček: řádek 6 čistý srpek, řádek 14 oblouk se zoubkem, řádek 21 skoro zavřený kroužek; v řadě f57v protějšek nemá.
- číslice 1 až 5: tvary jako foliace (2 ležaté „z“, 3 rovný vršek a vlnovka, 4 vzpřímená, 5 vlnovka s praporkem), jiné než ve značkách složek. Šířka tahu 2,6 až 3,7 bodu (střed 2,9), sloupec 3,4 až 4,5, text 3,5 až 4,5; nahnědlost 3 až 12 proti 10 až 16. Číslice 2 až 5 bledší než foliace, jednička tmavší. Další číslice na okraji nejsou.
- f66r: 12 slov z 15 sedí ke znaku jednoznačně, `saiin`, `qolsa`, `raral` na hraně. Test „slovo končí znakem u sebe“ při všech sousedních variantách 4 z 15, rozdáno znovu 1,66, 3,3 %; „tím nebo znakem pod ním“ 5 z 15, 2,19 až 2,39, 2,0 až 4,2 %. Tabulka `LINE` ve skriptu se u znaků 26 a 32 liší od měření o jeden řádek.
- stupnice: f67r2 12 hřebenů (zoubky 7, 5 až 6, 7, 8, 6, 6, 7, 6, 8, 8, 4, 8), 23 čitelných krátkých skupin (dvojka nejméně 10krát, trojka nejméně 8krát, čtyřka jednou), 11 dvojteček; f67v 24 rámečků, počty značek 4, čtyřikrát 5 nebo 6; rozety malý kruh 8 skupin po 3 (jedna možná 4), kroužky na stopkách 8 až 9; f70r1 9 kroužků; f69r 6 znaků, cípy po 3 dílcích, pruh se skupinami 3, 3 až 4, 4, 5, 5, 4.
- → žádná řada počtů neroste po jedné jako počítadlo; sedmnáctka nikde.

## 3. 10. 2026, den a večer: stroje, klíč, kralykovy návrhy a slitá slova

Po dluzích na skenech se den točil kolem jedné otázky: jde postavit pomůcka do ruky, která rukopis napíše? Postupně vznikly stroje z okrajů řádku (O), z popisků a archu (P), stroje, kde psané slovo je slovo textu (W), otočná mřížka (G), šifry nad řadou sedmnácti značek (M8 až M11), hranol s kroužky (M7b), tři pomůcky doslova podle f57v (F) a nakonec syntéza S1 až S3. K obrázkům strojů vznikly společné kreslicí díly (`scripts/figure_parts.py`) a nákres f57v s přepisem (`scripts/f57v_drawing.py`); to nejsou měření. Všechno je sepsané v `docs/archiv/hypotezy_agenti/mechanismus.md`. Nejblíž vyšel list se seznamem slov a mřížkou měněnou po arších (S1), a chyběla mu slova psaná jednou a obliba archu.

Potom RemoteFox tlačil na klíč: není počasí archu změna klíče, není poslední znak slova klíč, nemíchá první znak řádku něco jiného než četnosti, není to špatná dobová šifra s nulami poznatelnými od oka? Čtyři testy, každý se zasazeným klíčem, a čtyřikrát ne. U dvou z nich první verze neměla sílu nebo měřila špatnou věc (`seam_key.py`, `line_key_relations.py`); obě první verze jsou uložené jako `_run_first.txt`. Hledání skrytých tříd se zachovaným švem kontrolou neprošlo vůbec.

Večer (od 20:48 je složka git repozitář, časy u nadpisů jsou časy commitů) přišly kralykovy dva návrhy a šifra Naibbe. Test pevného odstupu neměl sílu, takže o návrhu nic neřekl; další čtyři testy (K3 až K6) už sílu měly. Pak otázka RemoteFox na malý slovník kotoučů ukázala, že slovník má dvě vrstvy, a z ní vyšla poslední otázka dne: jsou slitá slova chyba, nebo zvyk písaře v psaní mezer? Zvyk. Tím se změnilo, proti čemu se stroje mají měřit, a z toho vzešla celá práce 4. 10.

Dávky z tohoto dne (stroje, periody kol, lokalita slov, šev za prvním znakem, počasí jako klíč) neprošly nezávislou recenzí.

### 4. 10. 23:47 · Dlužné testy z textu (`owed_tests.py`, `data/owed_tests_run.txt`; `docs/pozorovani/dluzne_testy.md`)
- sedm testů, které zůstaly jen jako návrh, každý se zasazeným signálem.
- okraj f49v jako „předchozí slovo“: p 0,80 až 0,91; zasazený signál test pozná v 59 až 93 % běhů.
- písmeno navíc na začátku řádku se jako konec předchozího slova chová jen u `s` a `o`, ne u `y` a `d`.
- šev přes konec řádku: 0 ± 0,01 bitu proti 0,09 až 0,26 uvnitř řádku.
- střídání prvního znaku řádku má směr (131 proti 74 ± 10), cyklus ne.
- samotné znaky mezi slovy jsou většinou odtržený první znak dalšího slova.
- kontroly u T2 a T4 neprošly kvůli šifře, ne kvůli testu; T4 vylučuje jen podobu M2, kde jádro je celé heslo.
- → soubor záporných odpovědí: okraj f49v ani písmeno navíc šev nenahrazují, přes konec řádku nevede nic.

### 4. 10. 23:47 · Stroje z okrajů řádku a řetězu slov, O1 až O10 (`machines_edges.py`, `data/machines_edges_run.txt`; 9 textů, O10 později na 17)
- co se v rukopisu jak často mění: nastavuje se jednou za arch, přední i zadní kus; řádek ani odstavec nic nenastavují; mezi slovy vede řetěz o jednom článku, který se na konci řádku přetrhne.
- řetěz s dorazem (O2, O10): návaznost slov 0,007 a 0,010, čtyři jádra 45 a 46 %, různých slov 987 a 1 359 (rukopis 3 290).
- → kostra řetězu sedí, všechny padají na slovníku; okraje řádku vycházejí jako zvyk písaře, ne klíč.

### 4. 10. 23:47 · Je f57v doslovný nákres kotoučů? F1 až F3 (`f57v_device.py`, `data/f57v_device_run.txt`; `docs/pozorovani/f57v_nakres_kotoucu.md`)
- pro nákres: kružnice z jednoho vpichu po stejném kroku (stejně pravidelné je 1 % náhodných sad poloměrů); řada sedmnácti čtyřikrát, každé opakování nad jednou postavou.
- proti: položky „značky + slovo“ nemají pravidlo vstup → výstup; sedm ze šestnácti značek řady se v textu skoro nevyskytuje; prázdné pásy jsou holý pergamen; čtvrtý prstenec není druhý kotouč; nápisy u postav nejsou jedno slovo ve čtyřech nastaveních.
- tři pomůcky podle stránky: F1 přečte 55 % znaků, F2 není jednoznačná, F3 pokryje šest dvojic.
- → nakreslená jako kotouč, jako pomůcka na text nefunguje.

### 4. 10. 23:47 · Stroje, kde psané slovo je celé slovo textu, W1 až W8 (`machines_words.py`, `data/machines_words_run.txt`; 4 texty, W8 později na 17)
- slovník rukopisu je blíž slovům jazyka než slabikám ve 49 textech z 50.
- rozptyl délky slova složeného z nastavení slabik 3,7, rukopis 1,6; slovo rukopisu má 57 % jeden kus, 27 % dva, druhý kus je přívěsek o jednom znaku.
- nejblíž W8: návaznost 0,001, čtyři jádra 42 %, 4 705 různých slov, rozptyl délky 2,68.
- → padají na délce slova; přeházení celých slov mřížkou je jediné, co srazí návaznost bez stopy stavu.

### 4. 10. 23:47 · Hranol s navlečenými kroužky, M7b (`machine_prism.py`, `data/machine_prism_run.txt`; 50 textů)
- deset kroužků o 2 až 6 stranách, dvě podoby (slabika jako číslo; každý kroužek nese svůj kus slabiky).
- návaznost slov 0,86 až 0,94 bitu; nejsilnější vazba míst slova 0,04 až 0,14 bitu (rukopis 0,59 až 0,66); točí se jiné kroužky než v rukopisu.
- → padá; zadní místa slova se v rukopisu chovají jako jeden kus.

### 4. 10. 23:47 · Řádky podle prvního písmene (`line_groups.py`, `data/line_groups_run.txt`)
- liší se jen řádky začínající vysokým znakem (první řádky odstavců).
- řádky na `y`, `d`, `s`, `o` se mezi sebou neliší: stejně velký rozdíl dá náhoda v 25 až 70 % přerozdělení; kontrola s klíčem řádku rozdíl ukáže pokaždé.
- → řádky se stejným prvním písmenem jiná slova nenesou.

### 4. 10. 23:47 · Šifry nad řadou sedmnácti značek, M8 až M11 (`cipher_marks.py`, `data/cipher_marks_run.txt`)
- kolo se čtyřmi zastávkami, posuvný pásek (značka řádku = posun), kolo s ukazatelem, list s tabulkou 17 × 17 a sloupcem hesel.
- návaznost slov 0,42 až 0,92; nejvýš 1 156 různých slov; zápis přes dvojnásobek vstupu.
- pásek u prvního znaku řádku: o dva řádky níž se opakuje jako v rukopisu, o řádek níž ne.
- → všechny padají.

### 4. 10. 23:47 · Stroje z popisků, archu a gramatiky slova, P1 až P10 (`machines_labels.py`, `data/machines_labels_run.txt`)
- první písmeno popisku o druhu věci: +0,005 bitu; popisek je slovo bez sousedů.
- pořadí oblíbenosti koncovek mezi archy drží: pořadová korelace 0,68 až 0,75 (pootočený kotouč dá 0,07).
- polovina očekávaných kombinací částí slova chybí; tři zarážky jich vysvětlí 78 %.
- návaznost slov deseti strojů 0,113 až 0,820.
- → jako šifra padají; jako popis obstojí klidová poloha pro popisek (P2) a zarážky (P6).

### 4. 10. 23:47 · Otočná mřížka a test periody, G1 až G4 (`machines_grille.py`, `grille_test.py`, `data/machines_grille_run.txt`, `data/grille_test_run.txt`)
- mřížka nad celými slovy: návaznost slov 0,60 → 0,016, četnosti zůstanou.
- test periody najde mřížku 3 × 3 až 6 × 6 v textu velikosti jedné ruky v 95 až 100 % případů, v zamíchaném textu nikdy.
- rukopis: nic, u žádné ruky, se čtverci od stránky, odstavce ani řádku.
- test oslepne, když se velikost mřížky mění po arších nebo se při opisu ztrácejí slova; šev ani značky na krajích řádku mřížka nevyrobí.
- → mřížka pevné velikosti v rukopisu, jak je psán, není.

### 4. 10. 23:47 · Nastavuje písmeno na začátku řádku první slovo? (`line_letter.py`, `data/line_letter_run.txt`)
- slovo pod písmenem navíc, při stejném písmenu a stejném začátku, se od slov uvnitř řádku neliší koncovkou, počtem `e` ani délkou; jen ruka 3 má malý posun koncovek.
- písmeno se volí podle prvních jednoho dvou znaků slova; týž základ dostane jiné písmeno ve 40 až 60 % řádků; řádek nad, konec řádku nad ani stránka to neřídí.
- rozdíly z prostého srovnání vyrobí kritérium „písmeno + základ“ samo (`daiin` je slovo, proto se `d` + `aiin` nikdy nepřečte).
- → nenastavuje; sedí čtení „sada předpon vybraná podle slova“.

### 4. 10. 23:47 · Je v textu vidět kolo s periodou? (`wheel_periods.py`, `data/wheel_periods_run.txt`; `docs/pozorovani/periody_kol.md`; otázka RemoteFox)
- skládání přes periodu, spektrum a kruh pro přední kus, počet `e` a zadní kus; slova, první slova řádků, řádky se stejným písmenem, archy; ruce 1 až 3.
- žádná perioda 2 až 40 nepřešla práh: nejvýš 4,1 při prahu 5; kontroly bez kola až 4,5.
- zasazené kolo o 4, 6, 12 a 17 polohách: když řídí aspoň polovinu slov, test ho najde vždy, i dvě kola naráz; u čtvrtiny slov napůl nebo vůbec.
- kolo po archu (28, 11 a 8 archů) a kolo jen na řádcích s jedním písmenem test nevidí.
- → kolo po slově a po řádku není; pro arch slabé.

### 4. 10. 23:47 · Syntéza strojů S1 až S3 (`machines_synthesis.py`, `data/machines_synthesis/`; 50 textů, předpovědi zapsané před měřením)
- S1 (list, mřížka měněná po arších, pravidla opisu): návaznost slov 0,000, čtyři jádra 41 %, 2 108 různých slov, 0,89 znaku na písmeno, rozptyl délky 1,43, šev 0,105; test periody mřížku nenajde.
- S1 padá na slovech stojících jednou (34 % proti 65 %) a na oblibě archu (0,042 proti 0,11 až 0,15).
- S2 (dvojníky častých slov): návaznost 0,177. S3 (řetěz s dorazem): koncovka → jádro 0,366, čtyři jádra 18 %.
- M7 B: vazba předního a zadního kusu 0,026 proti 0,32 až 0,35.
- výhrady: tabulka, lísteček švu a pravidla zlomu jsou odečtené z rukopisu, takže délka slova, šev, okraje a popisky jsou do stroje vložené; nulová návaznost S1 plyne z přeházení slov samého.
- → S1 je nejbližší celek, nerozhodnuto; S2 a S3 padají.

### 4. 10. 23:47 · Lokalita slov: schová stroj, který přehází slova, i to, o čem text je? (`topic_locality.py`, `data/topic_locality_run.txt`; FAKTA P43)
- dvě míry, které se na pořadí nedívají: vlastní slova dokumentu a slova vázaná na odstavec; dokumenty po 90 slovech; 50 textů a dva herbáře.
- vlastní slova S1 smaže: Egerton 0,60 na heslo → 0,00; odchylka od rozdání u S1 medián 3,6, rukopis +3,0 / +2,3 / −1,8.
- vázaná slova, poměr k rozdání: holý text medián 1,5 (nejméně 1,11), po S1 medián 1,3 (nejméně 1,05), rukopis 1,13 / 1,15 / 1,08 při chybě asi 0,05; rukopis leží pod 43 z 50 textů zapsaných S1.
- návod pro písaře: 0,31 až 0,37 vlastního slova na dokument a poměr 1,49 až 1,54; podoba B ze stejné šablony 0,02 a 1,11.
- předpověď u vlastních slov nevyšla (čekala jsem, že S1 si je nechá).
- → slabé; S1 se od rukopisu odliší jen slabě, návod pro písaře na téhle míře padá.

### 4. 10. 23:47 · Skrytý proud symbolů proti nule se švem (`class_seam.py`, `data/class_seam_run.txt`, `data/class_seam_run_all_types.txt`)
- zasazená šifra „písmeno na slovo“ vyšla v obou bězích pod nulou (ruka 2: 0,054 až 0,075 proti 0,080 ± 0,010).
- rukopis nad nulou se zachovaným švem: 0,011 / 0,123 / 0,082 proti 0,002 / 0,080 / 0,061, tedy +4,0 / +4,2 / +5,0 odchylky.
- → kontrola neprošla, o šifře test nic neříká; platí jen, že pořadí nad šev existuje.

### 4. 10. 23:47 · Jak hluboko do dalšího slova šev sahá (`seam_depth.py`, `data/seam_depth_run.txt`; FAKTA D18; 60 zamíchání)
- další slovo na `ch` má vysoký znak po `-l` v 18 / 14 / 16 % proti 22 / 25 / 27 % z nuly (−3,6 / −8,6 / −6,5 odchylky); po `-n` v 33 / 39 / 37 % proti 29 / 30 / 31 % (+2,9 / +6,6 / +4,3).
- u dalších slov na `q` nic.
- dvojice: `ol chedy` 100 proti 73, `qokain chckhy` 23 proti 9, `dain chedy` 19 proti 28, `chey chedy` 2 proti 11.
- bez kontroly na srovnávacích textech.
- → konec slova řídí i to, jestli další slovo dostane vysoký znak, u všech tří rukou.

### 4. 10. 23:47 · Počasí archu jako klíč nebo pootočený rotor (`group_keys.py`, `data/group_keys_run.txt`, `data/group_keys_run_text_only.txt`; FAKTA H17; otázka RemoteFox)
- mezi stránkami z obou konců osy počasí: 0 přesunutých koncovek a 0 jader u všech tří rukou; zasazené pootočení o krok přes +180 odchylek.
- arch proti ostatním: 40 srovnání, medián −0,2, nad +3 dva archy.
- index koincidence po arších: koncovky +12 až +16 %, celá slova +27 až +36 %; po stránkách +4 až +6 % a +10 %.
- podle prvního znaku řádku se text nezostří (začátky a koncovky do +1 %, jádra +1 %).
- přejmenovává se `ain` ↔ `aiin`: arch T3 ruky 3 má `aiin` 17,7 % proti 10,7 % a `ain` 3,1 % proti 7,1 %; mezi rukou 1 a rukama 2 a 3 šest koncovek z šestnácti, zisk 0,078 proti 2,2 u zasazeného rotoru.
- stránky bez kreseb dávají totéž (ruka 3 11 119 slov, ruka 2 1 782).
- → počasí je obliba, ne klíč; výjimka je počet čárek.

### 4. 10. 23:47 · Je poslední znak slova klíč, kterým se čte další slovo? (`seam_key.py`, `data/seam_key_run.txt`, první verze `data/seam_key_run_first.txt`)
- zasazený klíč: políčko jádro × koncovka je uvnitř skupin ostřejší o 24 až 34 % (+40 až +60 odchylek), přejmenování +6 až +258, třetí slovo ví o konci prvního (+11 až +14).
- rukopis: zostření +1,5 / +3,1 / +4,2 % (+4,1 / +5,1 / +8,7 odchylky); přejmenování nejvýš +2,7 a +3,0 (po `-n`, ruce 2 a 3).
- tři slova do hloubky: +1,7 / +2,1 / +1,7 odchylky (0,012 až 0,013 bitu; zasazený klíč 0,083); slovo o jedno dřív +0,6 / −1,4 / −0,6.
- první verze testu (stejná stránka a stejné prostřední slovo, klíč zasazený na 38 až 46 % slov) neměla sílu.
- → klíč, který přepíná abecedy, to není.

### 4. 10. 23:47 · Nuly poznatelné od oka a symbol z části slova (`null_readings.py`, `data/null_readings_run.txt`; úvaha RemoteFox)
- 1 256 čtení (výběr slov podle jednoho nebo dvou rysů × symbol z jádra, koncovky nebo políčka).
- zasazené čtení obsadí špičku žebříčku (+1,9 / +8,5 / +4,7); ruka 1 dostala své písmeno jen na 38 % míst.
- rukopis: nejlepší čtení má nejmenší skóre +5,0, ale „všechna slova“ +3,8 / +4,4 / +6,9 a medián přes všechna čtení +1,4 až +1,9.
- pořadí nad nulou: políčko 0,024 / 0,028 / 0,040 bitu; `-edy` po `-edy` 376 proti 309, `-eey` → `-eedy` 19 proti 33, `-ey` → `-edy` 82 proti 104.
- → žádné čtení nevyčnívá; zbylé pořadí je barva místa.

### 4. 10. 23:47 · První znak řádku a vztahy uvnitř řádku (`line_key_relations.py`, `data/line_key_relations_run.txt`, první běh `data/line_key_relations_run_first.txt`; námitka RemoteFox)
- třináct vztahů × tři ruce: všech 39 políček mezi −1,5 a +2,8 odchylky.
- zasazený posun začátků slov po řádku: +5 až +37.
- první běh dal +5 až +16; dělala to četnost `p`/`f` v prvním řádku odstavce a míra, která změnu četnosti počítala jako změnu vztahu.
- → první znak řádku vztahy uvnitř řádku nemění.

### 4. 10. 23:47 · Řídká šifra s pevným odstupem (`fixed_offset.py`, `data/fixed_offset_run.txt`, první běh `data/fixed_offset_run_first.txt`; návrh kralyka; zapsáno 20:56)
- zasazená šifra bez chyby v odpočtu: součet skóre −1,5 odchylky (po rukách −2,5 až +3,5), míra na dvojice −1,3 (po rukách −1,9 až +3,0); z dvaceti nejvyšších dvojic na pravém odstupu 5.
- rukopis: součet skóre +0,9 / +2,9 / +0,1 a +2,9 dohromady; dvojice +1,4 / +0,1 / −1,8 a +0,5.
- 120 a 300 zamíchání místo tisíce.
- → test nemá sílu, hypotéza zůstala neměřená.

### 4. 10. 23:47 · Dvě vrstvy slovníku (`long_discs.py`, `data/long_discs_run.txt`; FAKTA A16; otázka RemoteFox; 21:25)
- prvních 20 000 slov B, jak jsou v přepisu, bez slučování volných tvarů: 4 261 různých slov.
- do vzorce přední kus + počet `e` + zadní kus padne 72 % slov: 1 397 různých, 47 % jednou.
- mimo vzorec 28 % slov: 2 864 různých, 78 % jednou, délka 5,48 proti 4,09; 81 % jde rozříznout na dvě slova ve vzorci.
- kusů 124 předních a 81 zadních; nezávislé kotouče ze všech 2 307 různých slov a 49 % jednou (po sedmnácti 859 a 16 %); rukopis má 35 % slov, která napíšou.
- jedno nastavení a u 28 % slov krátké druhé: 3 905 různých, 58 % jednou, délka 4,58 ± 1,65 (rukopis 4 261, 68 %, 4,48 ± 1,56); libovolné druhé nastavení 5 883, 78 %, rozptyl 2,45.
- → malý slovník kotoučů není překážka; platí jako počet, ne jako stroj.

### 4. 10. 23:47 · Šifra Naibbe a opisování tabulek od sousedů, K1 a K2 (`naibbe_tests.py`, `data/naibbe_tests_run.txt`; návrh kralyka; 21:32)
- 50 textů po 20 000 slovech, medián proti rukopisu B: fakta 12 z 21 (9 až 13); návaznost slov 0,006 proti 0,005; jádra 0,000 proti 0,003; koncovka → další jádro 0,029 proti 0,082; čtyři jádra 47 % proti 54 %; 3 203 různých slov proti 3 290, jednou 41 % proti 65 %; šev 0,005 proti 0,245; vazba kusů 0,373 proti 0,325; 3,02 glyfu na písmeno.
- autorův text Plinia: 12 faktů, šev 0,003, jednou 41 %.
- opis (p = 0,5 a 0,9): šev 0,005 a 0,007; stejný přední kus vedle sebe 0,95 → 1,07 → 1,22 (rukopis 1,06); při p = 0,9 návaznost slov 0,045.
- rukopis rozložený Greshkovými tabulkami: jedno čtení 80,1 % slov B a 71,3 % ruky 1, žádné 17,4 % a 24,6 %.
- sled písmen nad nulou se švem: B +0,012 bitu (4,9 odchylky), ruka 1 +0,002; šifra +0,588 (0,369 až 0,900), s polovinou slov nahrazenou +0,065.
- tabulka → tabulka: B +0,006, ruka 1 +0,012; šifra s opisem +0,175, s polovinou slov nahrazenou +0,024.
- z předpovědi nevyšla vazba kusů, návaznost jader a to, že opis podobnost sousedů přežene.
- → Naibbe padá na švu a slovníku, ne na pořadí; opis šev nevyrobí. Platí pro Greshkovy tabulky.

### 4. 10. 23:47 · Řídká šifra, testy K3 až K6 (`kralyk_tests.py`, `data/kralyk_tests_run.txt`; 22:24)
- **K3, opis od slova na řádku výš:** rukopis 0 z 54 buněk nad 3 odchylky u všech rukou; zasazený opis v síle 0,30 15 / 16 / 15 buněk, v síle 0,10 4 / 0 / 3. První běh měl chybu v nule (řádek mohl dostat nad sebe sám sebe), rukopis vyšel −3 až −5; opraveno. Nevysvětlená buňka: ruka 3, začátek proti začátku slova vpravo nad, −5,2.
- **K4, vata za prvním slovem odstavce:** stejné jádro −0,3 / +1,4 / +0,3 odchylky, vzdálenost nejvýš 1 +1,8 / +1,2 / +0,8; zasazená vata opisem 0,25 +5,4 / +7,2 / +10,3, opisem 0,75 +10,1 / +12,5 / +25,7; losovaná −0,6 / +0,0 / −0,4.
- **K5, řetěz s přeskokem podle rysu slova:** zasazený se vrátil celý ve 14 případech ze 14 (+9,9 až +22,1); po rukách 18 z 19, s 5 % chyb 17 z 20. Rukopis −1,3 až +1,6 po rukách, −1,1 až +1,9 dohromady. První běh hledal jiným skórem a zasazený řetěz neviděl.
- **K6, které hotové míry řídkou šifru poznají:** zisk ze slov o 6 až 11 míst zpět: rukopis 0,009 / 0,020 / 0,007, losovaná vata 0,018 / 0,019 / 0,014. Vata opisem: návaznost jader 0,177 / 0,136 / 0,195 proti 0,000 / 0,001 / 0,001.
- → praktická podoba řídké šifry v rukopisu není; otevřené zůstává přeskok podle celého slova, stálý přeskok a kombinace rysů.

### 4. 10. 23:47 · Stroje S4 až S8 (`machines_appended.py`, `data/machines_appended/summary_run.txt`; otázka RemoteFox; 23:09)
- S4 (list s 1 016 políčky): 2 790 různých slov, 38 % jednou (S1 2 108 a 34 %).
- S5a (přívěsek nesoucí konec slova): 3 064 slov, 42 % jednou, rozptyl délky 1,60, mimo vzorec 22 %, vstup jednoznačně u 81 % slov.
- S8 (úplný glosář): 4 750 slov, 64 % jednou; vlastní opakované slovo 0,28 na dokument (rukopis 0,01 až 0,07), poměr vázaných slov 1,38 (1,08 až 1,15).
- S5b (volná vata): 4 550 slov, 50 % jednou, obliba archu 0,007 bitu (rukopis 0,076 až 0,100).
- S6 (dlouhé kotouče s řetězem): návaznost 0,330, stopa 0,652, 2 096 slov, zpět jdou přečíst 2 % slov. S7: 1 988 slov, vazba kusů 0,77.
- obliba archu u všech 0,047 až 0,056 proti 0,11 až 0,15; nad zamíchaným vstupem 0,000.
- předpovědi vyšly u S4, S5a a S8; nevyšly u S5b, S6 a S7.
- → díru S1 nezavře žádný; slova psaná jednou a chybějící téma jdou proti sobě.

### 4. 10. 23:47 · Jsou slitá slova chyba písaře, nebo způsob psaní mezer? (`glued_words.py`, `data/glued_words_run.txt`; FAKTA A17; otázka RemoteFox; 23:21)
- jak často se kus píše dohromady s dalším slovem: `l` 90 %, `r` 78 %, `ol` 71 %, `al` 54 %, `or` 35 %, `ar` 31 %.
- kde stojí kus zvlášť, je mezera v přepisu nejistá ve 36 až 62 % případů (v celém textu 8 %).
- kratší kus u rozříznutelných slov: jeden znak 26 %, dva 47 %, tři 23 %, čtyři a víc 4 %.
- dvě běžná plná slova slitá v 7,9 % případů (389 proti 4 525 s mezerou).
- slovník prvních 20 000 slov: jak je psáno 4 397 různých a 69 % jednou; po rozříznutí 2 069 a 57 %; bez 588 slov (2,9 %), která rozříznout nejdou, 1 626 a 46 %.
- → zvyk v psaní mezer u krátkých kusů, ne nahodilá chyba; dělá polovinu slov psaných jednou.

## 4. 10. 2026: text po rozdělení slitých slov, jedna cesta měření, znak na začátku řádku

Den začal tam, kde 3. 10. skončil: otázkou RemoteFox, jestli slitá slova nejsou jen zvyk písaře. Jsou, takže všechny stroje se dosud měřily proti textu, který má slovník nafouknutý mezerami. V noci (commity ve 3:04) jsem slitá slova rozdělila ve dvou podobách (opatrné a volné), přeměřila na rozděleném textu vlastnosti a potom 66 strojů, Naibbe a návod pro písaře. Nesedělo nic, jen se přeskládalo pořadí. Do `SIFRA.md` přibyly dva požadavky z praxe ručního šifrování, které řekl RemoteFox.

Odpoledne šla slova psaná jednou: překlepy to nejsou, víc než polovina jsou dál slití a šum přepisu, a stojí na okrajích řádku. Z toho vznikl normalizovaný korpus (jedna tabulka slov s polohou a vrstvami úprav) a nad ním jedna cesta měření: korpusy, jedna sada měr, tabulka pro každý korpus, stroje proti tabulkám. Odhad z rozboru slov psaných jednou, že bez slití a šumu jich zbyde 38 až 40 %, nevyšel: zůstává 63 % (opatrný řez). Měření strojů novou cestou (822 běhů) se večer po dvou hodinách zastavilo na 434. běhu, pak navázalo a doběhlo před půlnocí.

Mezitím revize: které vyloučené třídy šifer stály na vlastnostech, které řez změnil? Do hry se nevrátilo nic, ale „slovo je slabika“ teď padá na pořadí, ne na velikosti slovníku. Periody se přeměřily na rozděleném textu. První přeměření kol a mřížky bylo neplatné: skripty vrátily výsledky uložené v mezipaměti ze psaného textu. Druhý běh šel s prázdnou mezipamětí.

Večer vznikl spis `remotefox_analyza_kola_pokusy.md` o řadě značek a stránka `STRANGE.md`. Ze spisu vyšlo, že staré testy řady braly první znak každého řádku, ale jen u čtvrtiny řádků je to znak přidaný navíc; test řady se proto zopakoval jen na oddělených znacích. Řada to není. V debatě o tom, co ten znak je, jsem dvakrát přehnala formulaci. Nejdřív jsem napsala, že znak jde za slovem za sebou, tedy že je slovem určený; po přepočtu vysvětlí slovo z 2,16 bitu znaku asi 0,45, zhruba pětinu, a s rukou 0,6. Opraveno v dalším commitu (21:57): obliba podle slova, ne určení. Podruhé jsem řekla, že začátek slova nenese obsah; měření částí slova ukázalo, že začátek jde hlavně se svým jádrem (0,57 až 0,58 bitu), takže ke slovu patří.

RemoteFox dal dva tipy. První: znak je náhodný a píše se od něj dál jako od konce slova (výchozí stav). Slovo za znakem na něj švem nenavazuje, takže v téhle podobě ne; náhodná volba sama vyvrácená není. Druhý: klíče jsou dva, znak a stránka. Uvnitř stránky si řádky se stejným znakem podobnější nejsou. Pak jeho námitka, že ozdoba se nedělá nahodile u čtvrtiny řádků: člověk zdobí všude, nikde, nebo skoro všude. Spočítáno obráceně vyšlo, že řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů; znak navíc je jen viditelná část pravidla.

Na otázku, jestli to nemůže být sanskrt ve zvláštním písmu, vyšlo ne po slovech i po slabikách, a prohlídka indických písem očima předlohu taky nenašla. U popisků RemoteFox upozornil, že stejné slovo u různých věcí na různých stránkách nemusí znamenat jen „nejsou to jména“, ale i klíč podle stránky; je to zvýrazněné v `SIFRA.md` s plánem v `TODO.md`, změřené to není.

Měření strojů skončilo tím, že nesedí nic a nejblíž je návod pro písaře (25 až 30 měr z 36). Doklad pro postup bez obsahu to není: návod je model naučený na rukopisu, jeho tabulky jsou z textu odečtené. Stránka návodu to má teď nahoře. A poslední argument dne: jemné pravidelnosti textu (šev, řádek, obliba archu) nikdo v patnáctém století neviděl a nemohl je hlídat, a přesto drží u všech rukou. Musí tedy padat z postupu samy, jako vedlejší účinek. To vyřazuje i návod pro písaře jako doslovný popis toho, co písař dělal.

### 4. 10. 23:47 · Odlitý korpus: jak rozdělit slitá slova zpět (`unglued.py`, `data/unglued/corpus_run.txt`, `data/unglued/check_run.txt`; FAKTA A18; otázka RemoteFox; 3:04)
- opatrná podoba rozřízne 17,9 % slov (ruce 13,0 / 17,8 / 21,1 %), volná 24,0 % (18,5 / 22,5 / 27,4 %).
- kus = slovo, které stojí samo aspoň v 0,1 % slov (39krát z 38 718) a s tímtéž sousedem se píše i zvlášť aspoň v 5 % míst; prošlo 102 ze 158. Druhá podmínka přibyla po prvním pohledu na data, před měřením vlastností.
- neprošly `o` (2 % při 1 313 slitých místech), koncové `y` (1 %, 721), `cho` (4 %, 657), `d` (1 %, 331), `qo` (2 %, 301).
- kontrola 1 (1 169 slitých slov se známými hranicemi): opatrná 85,2 % správně, 1,8 % jinde, 13,0 % mine; volná 95,2 % a 4,8 % jinde.
- kontrola 2 (opatrný korpus slitý znovu): opatrná 90,2 % správně, vedle řízne 1,8 % celých slov; volná 81,7 % a vedle 8,9 % celých slov.
- po opatrném řezu mimo vzorec 10,0 % slov (2 684 různých, 87 % jednou; `odaiin` 66, `choky` 40, `cheky` 66); po volném 3,9 %.
- předpovědi: podíl řezu vyšel výš (čekáno 16 %), kusů třikrát víc než čekaných 30; přesnost kontroly vyšla.
- prahy jsou volba: při 0,05 až 0,2 % a 2,5 až 10 % se řeže 16,3 až 19,7 % slov.
- → opatrná podoba platí s chybou kolem desetiny hranic; volná řeže vedle.

### 4. 10. 23:47 · Které vlastnosti textu byly věc slitých slov (`unglued.py`, `data/unglued/properties_run.txt`; FAKTA A19; 3:04)
- opatrný řez, B: různých slov na 20 000 z 3 290 na 1 894 (volný 1 462); slova psaná jednou 65 → 63 % (volný 55 %); deset nejčastějších slov 20 až 23 → 30 až 32 % textu.
- délka slova rukou 2 a 3: 4,36 a 4,60 → 3,69 a 3,78 znaku; slova ve vzorci 75 a 69 → 92 a 90 %.
- čtyři jádra 53 → 69 % (A 45 → 55 %); vazba předního a zadního kusu 0,325 → 0,701 bitu.
- návaznost slov B 0,005 → 0,033 (volný 0,045), A 0,003 → 0,007; po rukách 0,002 / 0,003 / 0,002 → 0,006 / 0,021 / 0,022. Bez odříznutých kusů 0,006 (B) a 0,004 (A); bez všech slov typu kusu 0,000 až 0,001.
- šev 0,138 / 0,257 / 0,238 → 0,194 / 0,345 / 0,351; koncovka → další jádro 0,082 → 0,111.
- nemění se: arch → zadní kus 0,115 / 0,147 / 0,145 → 0,121 / 0,146 / 0,157; okraje řádku; bity na znak 1,89 a 1,96 → 1,84 a 1,89; poměr slov vázaných na odstavec 1,13 / 1,15 / 1,08 → 1,05 / 1,10 / 1,09.
- půlky odlitého B splní se starými rozsahy 18 a 19 faktů z 21, volně odlité 16 a 16.
- předpovědi nevyšly u slov jednou (čekáno 55 %, je 63 %), slovníku (čekáno 2 300) a čtyř jader (čekáno 55 %).
- → slití dělalo velikost slovníku, délku slova, čtyři jádra, vazbu kusů a nulovou návaznost slov v B; slova psaná jednou, arch, okraje řádku a lokalita drží.

### 4. 10. 23:47 · Stroje a šifry proti rukopisu s rozdělenými slitými slovy (`unglued_machines.py`, `data/unglued/machines_summary_run.txt`, `data/unglued/machines_table_run.txt`; 3:04)
- 66 strojů, Naibbe a návod pro písaře, každý rozříznutý stejnou funkcí jako rukopis; pásma: návaznost slov −0,013 až 0,053, čtyři jádra 50 až 74 %, aspoň 1 151 různých slov, délka do 2,0.
- kontrola staré míry: S1 13 faktů, 0,000, 2 093 slov proti 2 108 na padesáti textech.
- list se seznamem slov, čtyři jádra: S1 48 %, S4 46 %, S5a 45 %, S8 48 % proti 55 % (A) a 69 % (B); z prvních čtyř míst na 5., 6., 16. a 7.; slova jednou 33 až 42 % (S8 50 %) proti 63 %.
- G1 a G4 ve všech čtyřech pásmech (čtyři jádra 56 a 57 %), ale 31 a 32 % slov jednou a šev 0,06 proti 0,35.
- Naibbe: návaznost 0,051, čtyři jádra 61 %, 2 007 slov, šev 0,121; slov jednou 43 %, obliba archu 0,000, 12 faktů.
- návod pro písaře: 20 faktů a čtyři pásma; vlastní opakované slovo 0,18 (rukopis 0,01), poměr vázaných slov 1,46 (1,05).
- zamíchaná písmena splní 16 faktů, víc než každý stroj nad textem kromě indikátoru (16).
- meze: S1 je pod pásmem čtyř jader o dva body; souhrn strojů neprošel nezávislou recenzí (skripty ano).
- → nesedí nic; pořadí se přeskládalo, a rozhodují o něm čtyři jádra.

### 4. 10. 23:47 · Slova psaná jednou: překlepy, slitá slova, nebo výjimky? (`rare_words.py`, `data/rare_words_run.txt`; FAKTA A20; 17:54)
- celý rukopis, opatrně odlitý: 46 235 slov, 5 464 různých, 3 765 jednou.
- třídy: 45 % jde rozdělit na dvě slova vzorce, 10 % na tři, 16 % vzácný nebo nečitelný znak, 22 % slovo vzorce s neobvyklým kusem, 6 % z obvyklých kusů. U slov psaných pětkrát a víc 12 / 0 / 1 / 30 / 57 %.
- jeden znak od běžného slova 51 % (texty 5 až 34 %, medián 25 %); rukopis z nezávislých kusů 53 %; zasazené překlepy 92 %.
- místo: první slovo řádku 14,8 %, poslední 12,3 %, uvnitř 5,7 %; první slovo odstavce 35,5 %; ruce 9,5 / 4,9 / 7,3 %; popisky 18,1 %.
- rozptyl po stránkách 4,6krát nad náhodou (texty medián 3,5; překlepy 0,9); po slově psaném jednou 1,40krát častěji (texty 1,15; překlepy 0,88).
- soused o jeden znak jiný: 9 %, na zamíchané stránce taky 9 %.
- „jde rozdělit“ platí i pro 12 % běžných slov, takže ne všech 55 % jsou slití.
- → překlepy to nejsou; z větší části zbylá slití a šum přepisu, a stojí na okrajích řádku.

### 4. 10. 23:47 · Normalizovaný korpus (`corpus.py`, `data/corpus/build_run.txt`, `data/corpus/table_run.txt`; FAKTA A21, A22; 19:03)
- 39 026 slov v `data/corpus/tokens.tsv`; nečitelných 308, se vzácným znakem 588; opatrně rozříznuto 6 929, volně 9 297.
- znak navíc před prvním slovem řádku: sejmut u 801 z 3 319 (24,1 %); `y` 237, `d` 214, `t` 157, `s` 156, `p` 37. Kontrola na druhém slově řádku: 85 ze 4 037 (2,1 %).
- první slovo odstavce: 324 ze 712 (45,5 %); `p` 182, `t` 94, `k` 34, `f` 14.
- slovník, prvních 20 000 slov B: 3 342 různých a 65 % jednou; bez šumu 3 176 a 64 %; bez znaků navíc 3 058 a 65 %; s opatrným řezem 1 708 a 63 %; s volným 1 317 a 53 %.
- jednou ze všech slov textu: 10,9 % → 5,4 % → 3,5 %.
- odhad 38 až 40 % slov psaných jednou nevyšel.
- → znak navíc na začátku řádku je skutečný; podíl slov psaných jednou vrstvy nesrazí.

### 4. 10. 23:47 · Jedna cesta měření (`metrics.py`, `data/metrics/tables_run.txt`; `SYSTEM.md`, `docs/system/`; 19:30)
- čtyři korpusy (jak je psán, očištěný, opatrně a volně rozdělený), jedna funkce s 38 čísly (21 faktů síta a 17 měr ze souhrnu strojů), na A, B, jejich půlkách a rukách 1 až 3.
- rozsah pro stroj se bere z rozdílu mezi půlkami téhož textu.
- korpus „jak je psán“: A 11 231 slov, B 23 084, ruce 10 481 / 10 806 / 11 703; dává do slova stejný text jako starý čtenář (`tests/test_corpus.py`).
- → nové stroje a míry se měří touhle cestou, ne vlastním skriptem.

### 4. 10. 23:47 · Je slovo slabika, když se slitá slova rozdělí? (`syllable_units.py`, `data/syllable_units_run.txt`; FAKTA C10; 20:25)
- B ve čtyřech korpusech proti slabikám a slovům 40 textů v latince; prvních 20 000 jednotek.
- různých jednotek v 10 000: jak je psán 1 807, opatrně 995, volně 834; slabiky 545 / 813 / 1 362 (nejméně / medián / nejvíc), slova 1 149 / 2 050 / 3 455.
- z nich jednou: 65 / 62 / 55 %; slabiky 26 / 35 / 47 %.
- růst slovníku z 10 000 na 20 000: 1,82 / 1,72 / 1,58krát; slabiky 1,23 / 1,30 / 1,47krát.
- opakované dvojice proti zamíchaným: 1,24 / 1,13 / 1,15krát; slabiky nejméně 1,57krát, slova nejméně 1,35krát.
- část slov psaných jednou jsou zbylá slití a šum (A20); dělení na slabiky je hrubé.
- → slabika to není, ale z jiného důvodu než dřív: padá na pořadí a růstu slovníku, ne na velikosti.

### 4. 10. 23:47 · Periody po řezu (`data/recheck/period_key_*.txt`, `wheel_periods_*.txt`, `grille_test_*.txt`; 20:37)
- první přeměření kol a mřížky neplatné: skripty vrátily uložené výsledky ze psaného textu. Druhý běh s prázdnou mezipamětí.
- klíč posouvaný po slovech: nejvýš 1,10; texty bez klíče 1,05 až 1,09, s klíčem 1,39 až 1,70.
- kola po slově, řádku a archu: nejvýš 4,1 při prahu 5.
- mřížka, bloky od druhého slova řádku, ruce 2 a 3: z 9 až 17 (psaný text 6 až 10; zamíchaný 4 až 6; nejslabší zasazená mřížka 10,7, typicky 29 až 36); nejlepší velikost 8 až 9.
- signál vázaný na odstavec (z až 39) je celý z prvního řádku odstavce: bez něj 2,8 až 5,0.
- → klíč po slovech ani kolo s periodou nejsou; u mřížky zůstal signál vázaný na řádek, nejspíš místo slova v řádku, kontrola na to chybí.

### 12. 10. 02:46 · Jdou znaky navíc před řádky pod sebou v pevném pořadí? (`marks_order.py`, `data/marks_order_run.txt`; FAKTA A23; `remotefox_analyza_kola_pokusy.md`; 21:50 až 22:23)
- 174 odstavců, 508 znaků (`d p s t y`), 334 dvojic.
- stejný znak pod sebou 29 % (−1,6 odchylky); zasazená řada 10 a 15 %; jen vyhýbání 0 % (−7,5).
- nejlepší kruhové pořadí, krok o jedno: −1,8; zasazená řada +11,2.
- co znak říká o dalším: 0,070 bitu (−1,2); zasazená řada 0,547 (+21,9).
- pořadí kruhu z f57v mezi `d p t y`: druhé místo ze šesti, +0,2.
- s čím znak jde: první znak slova za ním 0,447 bitu (zamíchané 0,039), ruka 0,103, druh stránky 0,095, délka řádku 0,009.
- před `ch` (343 řádků) `y` 40 % a `d` 33 %; před `o` (199) `s` 58 % a `t` 29 %; před `sh` (175) `d` 51 % a `y` 32 %; před `a` (49) `t` 57 %.
- konec chybějícího slova to není: uvnitř řádku stojí před `ch` konce `y` 29 %, `n` 24 %, `l` 20 %, `r` 18 %; `n`, `l`, `r` jako znak navíc nestojí nikdy.
- tip RemoteFox (náhodný znak jako výchozí stav): po slově na `-y` začíná další na `q` ve 28 % a na `ch` ve 13 %; po znaku navíc `y` na `ch` v 58 %, na `sh` ve 24 %, na `q` nikdy. Rozdíl rozdělení 0,66 (`y`), 0,72 (`d`), 0,51 (`s`).
- znak nese 2,16 bitu; začátek slova za ním vezme asi 0,45, s rukou asi 0,6; zbývá kolem 1,6 bitu.
- první zápis („jdou za slovem za sebou“) říkal víc, než čísla nesou; opraveno na „oblibu podle slova“.
- → řada to není, šev to není; znak má oblibu podle slova za sebou a z větší části ho neurčuje nic, co jsme měřili.

### 4. 10. 23:47 · Dva klíče naráz: znak řádku a stránka (`marks_page.py`, `data/marks_page_run.txt`; FAKTA A24; tip RemoteFox; 22:40)
- znak navíc (717 řádků), koncovky / jádra / slova: stránka −0,6 / +1,4 / +1,1; arch +1,7 / +2,2 / +2,0.
- první znak každého řádku (3 578 řádků): stránka +3,4 / +3,0 / +3,6; arch +5,1 / +5,4 / +6,0; bez prvních řádků odstavců +2,0 / +1,2 / +2,4 a +2,4 / +2,4 / +3,3.
- zasazený klíč znak × stránka: u 10 % slov +3,4 až +15,8 (arch +6,5 až +26,8), u 20 % slov +10,7 až +54,7 (+18,0 až +70,3).
- pohled „první slovo“ +9 až +33: známá věc z A23.
- slepé místo: klíč, který mění význam a četnosti nechá; u znaků navíc je na stránku průměrně šest řádků.
- → klíč znak × stránka, který by měnil četnosti, v textu není.

### 4. 10. 23:47 · Čím řádek začíná (`line_start.py`, `data/line_start_run.txt`; FAKTA A25; námitka RemoteFox; 22:58)
- se začátkem / vysoký znak / holé `ch`, `sh` / holé `a` / holé jiné: uvnitř řádku 51 / 9 / 27 / 5 / 8 % (22 127 slov); první slovo řádku 75 / 9 / 10 / 0 / 5 % (3 161); druhé slovo 39 / 9 / 39 / 6 / 7 % (3 875); poslední 55 / 8 / 17 / 9 / 11 % (3 875); první slovo odstavce 13 / 85 / 2 / 0 / 1 % (714).
- ruce: první slovo řádku má začátek v 75, 74 a 77 %.
- → řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů (uvnitř řádku 60 %); znak navíc u čtvrtiny řádků je viditelná část pravidla.

### 4. 10. 23:47 · Je skutečná mezera až před jádrem dalšího slova? (`word_joints.py`, `data/word_joints_run.txt`; FAKTA D19; otázka RemoteFox; 23:08)
- bity nad zamíchanými částmi, A / B jak je psán a A / B opatrně rozdělený.
- začátek ~ vlastní jádro 0,579 / 0,571 a 0,587 / 0,474.
- jádro ~ koncovka 0,904 / 1,007 a 1,058 / 1,180.
- koncovka ~ začátek dalšího slova 0,037 / 0,116 a 0,044 / 0,154.
- koncovka ~ jádro dalšího slova 0,067 / 0,117 a 0,082 / 0,138.
- → ne; začátek patří ke svému slovu, šev je proti vazbám uvnitř slova malý.

### 4. 10. 23:47 · Sanskrt po slovech a po slabikách (`sanskrit_check.py`, `data/sanskrit_check_run.txt`; FAKTA C11; otázka RemoteFox; 23:08)
- tři sanskrtské texty, dva pálijské, tibetský lékařský svazek; jen míry, které písmo nezmění.
- sanskrt po slovech: 5 301 až 6 667 různých v 10 000, jednou 81 až 85 %, délka 8,1 až 11,1, opakované dvojice 2,76 až 4,37krát.
- sanskrt po slabikách: 1 308 až 1 820, jednou 42 až 46 %, růst 1,33 až 1,39krát, opakované dvojice 2,46 až 3,13krát.
- rukopis B: 1 807 (jak je psán) a 995 (opatrně), jednou 65 a 62 %, opakované dvojice 1,24 a 1,13krát.
- tibetština po slabikách: 1 211, 34 %, opakované dvojice 1,75krát, jednotka o další 0,567 bitu.
- → nesedí; padá na tomtéž co ostatní jazyky, sousedé se opakují.

### 4. 10. 23:47 · Stroje proti čtyřem tabulkám (`metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/summary_run.txt`; `docs/system/vysledky_stroju.md`; 23:24)
- 68 strojů a šifer a pět kontrol, 822 běhů, 36 měr proti rozsahu B. Běh se ve 21:25 zastavil na 434 z 822 (průběžné pořadí `data/metrics/summary_partial_run.txt`), pak navázal.
- měr v rozsahu (jak je psán / očištěný / opatrně / volně): návod pro písaře 25 / 25 / 29 / 30 (3 běhy); Naibbe 19 / 18 / 16 / 17; Naibbe s opisem 20 / 18 / 17 / 16; S1 18 / 18 / 17 / 15; S5a 18 / 19 / 13 / 15; S7 20 / 20 / 15 / 15; M7 A / B 9 / 10, 9 / 9, 10 / 8, 7 / 9; G1 7 / 6 / 10 / 9; zamíchaná písmena 11 / 12 / 18 / 17.
- všech 68 strojů proti opatrně rozdělenému textu: nejméně 3, medián 10, nejvíc 17; proti textu, jak je psán: 3, 9 a 20.
- na čem padají (z 68, text jak je psán): slova psaná jednou 66, `ch` s předponou 66, vzácná slova na začátku řádku 66, koncovka → další jádro 65, vazba přes mezeru 64, obliba koncovek 64, šev uvnitř řádku 62.
- návod pro písaře má proti opatrně rozdělenému textu mimo rozsah sedm měr: obě míry slov psaných jednou, délku častých slov, návaznost jader, vzácná slova na začátku řádku a obě míry tématu.
- M7 má 7 až 10 měr z 36, šifry v pořadí řeči nad částmi slova (M6) 10 až 15.
- počet měr v rozsahu je hrubé číslo: míry nejsou nezávislé (šev se měří čtyřmi způsoby); návod běžel na třech semínkách a jeho tabulky jsou odečtené z rukopisu.
- → nesedí nic; nejblíž je návod pro písaře, a ten je model naučený na rukopisu, ne doklad.

### 4. 10. 23:47 · Indická písma proti znakům rukopisu, očima (`docs/pozorovani/sanskrt_pismo.md`; 23:29)
- patnáct písem v tabulkách a třináct listů (tři z doby rukopisu: 1407, 1408 a asi 1465).
- osm slabých podob u nejjednodušších tvarů, rozházených mezi šest písem; vysoké znaky se dvěma smyčkami a lavice `ch` nemají protějšek nikde.
- stavba písma: linka nad znaky, značky nad a pod, spřežky pod sebou, přes 45 znaků proti 20 až 25.
- čtení očima, ne měření.
- → předloha mezi nimi není; o jazyku pod písmem to neříká nic.

