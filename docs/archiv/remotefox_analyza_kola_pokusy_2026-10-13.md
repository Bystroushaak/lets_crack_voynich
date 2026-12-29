# Analýza kola: zápisy pokusů

Zápisy všech pokusů o kole na f57v, o sloupcích jednotlivých znaků na f49v a f66r, o strojích postavených podle nich a testů teorie kola, v plném znění. Jsou ve třech skupinách podle tématu, uvnitř skupiny od nejstaršího; za nimi je deník a seznam podkladů. Co na kole stojí a jak ho čteme, je na stránce [Analýza kola](remotefox_analyza_kola.md); tam je na konci i [přehled, co je změřeno](remotefox_analyza_kola.md#what-is-measured). Teorie krátce: [RemoteFoxova teorie](remotefox_teorie.md). Hra s kolem rukou: [spojení kola a listu f66r](remotefox_analyza_spojeni_dokumentu.md).

Obecné testy, které se netýkají přímo těchto listů (kolo s periodou v textu, obliba archu jako poloha na kruhu, znak navíc na začátku řádku), jsou v `EXPERIMENTY.md`. Nový pokus o těchhle listech se zapisuje sem.

Zkratky ze zápisů testů teorie: **K1** je vnější kolo nastavené jednou na stránku nebo arch, **K2** vnitřní kolo nastavené na začátku řádku vymyšleným znakem a pak po každém slově jeho posledním znakem, **K3** kolo navíc, které se po každém slově pootočí o krok, a **z₀** ten vymyšlený znak na začátku řádku.

Zápisy stojí na čtení kola, jaké platilo, když vznikly: do 8. 10. 2026 `sal` a `y` zvlášť, do 9. 10. dvojice značek `l g` (dnes `l m`), do 11. 10. `c` na šestnáctém místě řady a ve čtvrtém prstenci (dnes `e`), do 12. 10. `eeety` ve třetím prstenci (dnes `chety`).


Co na stránkách stojí, jaké tvary značky mají a jestli jsou jinde další.

### Sloupce písmen na okraji stránek
Vypsány okrajové sloupce jednotlivých znaků (f49v, f66r, f76r).

**Výsledek:** **platí.** Písmena se opakují, na f49v periodicky, takže to není abeceda; číslování v cyklu vyloučené není.

![Sloupec znaků na okraji f49v](images/cisla/f49v_sloupec_26.jpg)

**Soubory:** `docs/log.md`, FAKTA E17

### Kruh na f57v
Řádek kruhového textu a výskyt jeho znaků jinde.

**Výsledek:** **platí.** [Řada 17 znaků](docs/pozorovani/rada_znacek.md) stojí čtyřikrát za sebou; několik jejích znaků se jinde v rukopise skoro nevyskytuje. Co řada znamená, není známo.

![Řada sedmnácti znaků na kruhu f57v, čtyřikrát za sebou](images/cisla/f57v_rada_ctyrikrat.jpg)

**Soubory:** `images/f57v.jpg`, FAKTA I7

### Jsou v rukopisu číslice jako zvláštní znaky?
Soupis vzácných znaků přepisu (kde stojí, v jakém oddílu, samostatně nebo ve slově), sloupce znaků na okrajích stránek a kruh znaků na f57v, s pohledem na skeny.

**Výsledek:** **platí** (nejsou). Vzácných znaků je nejmíň právě v receptech a lázních. Tři místa jsou řady znaků: f57v (17 znaků čtyřikrát dokola), f49v ([sloupec, ve kterém se třikrát vrací táž šestice](docs/pozorovani/cisla.md#f49v-a-column-of-signs-at-the-lines-with-digits-1-5-next-to-it); vedle něj arabské 1–5 jinou rukou) a f66r. Žádné prokazatelně nepočítá. Řady čárek `i`, `ii`, `iii` čísla nejsou.

*Obrázek sloupce s číslicemi je v oddílu [f49v: sloupec před řádky](remotefox_analyza_kola.md#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it).*

*Novější: „jinou rukou“ sken v plném rozlišení nepotvrdil; kdo číslice psal, je otevřené ([zápis](#co-ukaze-sken-f49v-v-plnem-rozliseni)).*

**Soubory:** `scripts/numerals_hunt.py`, `docs/pozorovani/cisla.md`, FAKTA E18

### Je sloupec na f49v táž řada jako kruh na f57v? A sloupec na f66r?
Pořadí znaků sloupců na f49v a f66r proti pořadí sedmnácti znaků kruhu na f57v, nejdřív z přepisu a pak s tvary ověřenými na skenech; proti zamíchání a proti všem pořadím šestice.

**Výsledek:** **společná zásoba tvarů platí, pořadí staženo.** Z přepisu vyšlo pořadí kruhu na 7 z 20 000 zamíchání, ale se ztotožněními, která na skenech neobstála. S jistými tvary dá stejně dobrou shodu 46 % všech pořadí šestice. Obstálo: společné tvary `p o r y k d` a „dvojka“; kruh i sloupec rozlišují stejné dva tvary `r`; na f66r stojí `c` a `@172` ve stejném pořadí jako 16. a 17. místo kruhu. f66r proti pořadí kruhu: 12 kroků zpět proti 14,5 (9 %).

![Znaky ze sloupce na f49v vedle téhož místa kruhu na f57v ve čtyřech opakováních](images/cisla/sloupec_kruh_srovnani.jpg)

**Soubory:** `scripts/column_f66r.py`, `scripts/column_ring_order.py`, `data/column_f66r_run.txt`, `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/cisla.md`, FAKTA E22

### Co ukáže sken f49v v plném rozlišení?
f49v byla ve složce jen v polovičním rozlišení; stažena ve dvojnásobném (2935 × 3769 bodů). Na ní srovnány tvary: `e` a oblouček ze sloupce proti řadě na f57v, číslice 1 až 5 proti foliaci a značkám složek, šířka a odstín tahu. Okraj prohledán v celé výšce na další číslice.

**Výsledek:** **`e` ze sloupce není znak 16. místa řady na f57v** (tři čitelné výskyty jsou kulaté `c` bez dlouhého tahu, čtvrtý nejde poznat). **Oblouček v řadě protějšek nemá** a jeho tři výskyty jsou tři různé tvary. **Číslice mají tvary jako foliace** (vzpřímená čtyřka, pětka jako vlnovka s praporkem), ne jako značky složek; odstín to nepotvrzuje (tah 2,6 až 3,7 bodu proti 3,4 až 4,5 u sloupce, číslice 2 až 5 bledší než foliace). Další číslice na okraji nejsou. Kdo a kdy číslice psal, je **otevřené**. Více listů herbáře je ve složce jen v polovičním rozlišení.

![Číslice 1 až 5 z okraje f49v proti foliaci a značkám složek](images/znacky/f49v_cislice_proti_foliaci.jpg)

**Soubory:** `docs/pozorovani/skeny_dluhy.md` (oddíly A, B1, B2), `data/scans/f49v_full.jpg`, `images/znacky/`, FAKTA E18, E22

### Jsou v přepisu nebo na okrajích skenů další zapsané značky?
Sedm hledání přes celý přepis (lokusy z jednoho znaku, první, druhý a poslední znak řádku čtený svisle, kusy řady z f57v, vzácné a osamělé znaky, hlavičky stránek a archů), každé proti zamíchání. K tomu prohlídka 207 skenů: celé stránky a 70 výřezů v plném rozlišení.

**Výsledek:** **další řada značek není.** Hledání samo najde f49v a f57v (oba 0 z 1000 zamíchání) a nic dalšího. `o r y e` se svisle nevrací ani jednou, kus řady z f57v o čtyřech a více znacích taky ne, hlavička archu není. Na skenech jsou věci s povahou stupnice jen uvnitř kreseb (f67r2, f67v, rozety, f70r1, f69r). **Nové:** první znak řádku se pod sebou střídá se směrem: stejný znak pod sebou 267krát proti čekaným 492, `q` nad `ch` 37krát a obráceně 12krát, nesouměrnost 130 proti 77 ± 10 (0 z 1000). Pevný cyklus to není.

**Soubory:** `scripts/setting_marks.py`, `data/setting_marks_run.txt`, `docs/pozorovani/znacky_nastaveni.md`, `docs/pozorovani/okraje_skenu.md`, FAKTA E19, E20

### Je sada znaků na kole táž jako sada znaků, které v knize stojí na okraji?

Test čtení [Kolo jako abeceda nastavení](#je-sada-znaku-na-kole-taz-jako-sada-znaku-ktere-v-knize-stoji-na-okraji), na pokyn RemoteFox jedním testem s kontrolou (subagent; definice a prahy dané předem, hlavní varianta ta pro hypotézu méně příznivá; [zpráva](docs/pozorovani/kolo_abeceda_nastaveni.md)). Zásoba písma G: druhy glyfů s aspoň 100 výskyty v odstavcovém textu (23 druhů). W: druhy, které stojí jako jednotlivý znak ve 2. nebo 4. prstenci f57v. S, „nastavení“, je sjednocení čtyř sad: znak přidaný před řádek (aspoň 10krát), před odstavec (aspoň 10krát), první znak popisku (aspoň 5 % popisků a 1,5krát častěji než uvnitř řádků), poslední znak slova (aspoň 1 % slov). Míra T: kolik druhů z G je zařazeno shodně (v obou sadách, nebo v žádné). Nula: náhodná podmnožina G stejné velikosti místo W, přesným výčtem; druhá nula losuje podle četnosti znaku.

**Výsledek:** **shoda sad platí; výklad „abeceda nastavení“ je otevřený.** T = 21 z 23: na kole 12 druhů (`o y a d l k r t s p m f`), nastavením 12 (`o y d l k r n t s p m f`), společných 11. Neshodují se `a` (na kole jednou, nastavením není) a `n` (končí jím 17 % slov, jako jednotlivý znak na kole není). Náhodná podmnožina dá stejnou nebo lepší shodu v 0,0098 % případů, losovaná podle četnosti v 0,0035 %. Kdyby kolo neslo prostě dvanáct nejčastějších znaků, vyšlo by T = 15 (15 %).

| znak | výskytů | na kole | před řádkem | před odstavcem | první v popisku | poslední ve slově | shoda |
|---|---|---|---|---|---|---|---|
| `o` | 22 076 | ano | | | 57 % | 3,0 % | ano |
| `e` | 17 905 | | | | | | ano |
| `y` | 15 852 | ano | 237 | | 7,5 % | 41 % | ano |
| `a` | 12 697 | ano | | | | | **ne** |
| `d` | 11 769 | ano | 214 | | | 1,6 % | ano |
| `ch` | 10 005 | | | | | | ano |
| `l` | 9 421 | ano | | | | 16 % | ano |
| `k` | 9 063 | ano | | 34 | | | ano |
| `r` | 6 480 | ano | | | | 15 % | ano |
| `n` | 5 783 | | | | | 17 % | **ne** |
| `q` | 5 307 | | | | | | ano |
| `t` | 5 039 | ano | 157 | 94 | | | ano |
| `sh` | 4 212 | | | | | | ano |
| `s` | 2 226 | ano | 156 | | | 2,4 % | ano |
| `p` | 1 270 | ano | 37 | 182 | | | ano |
| `m` | 921 | ano | | | | 2,7 % | ano |
| `f` | 339 | ano | | 14 | | | ano |

(Zbylých šest druhů zásoby, `ii`, `i`, `iii`, `cth`, `ckh`, `cph`, na kole není a nastavením není.)

- **Na prazích to nestojí.** Ve všech 432 kombinacích prahů je náhoda pod 1 %, u obou nul; nejhorší případ 0,17 %.
- **Na složení zásoby stojí víc.** Sedm druhů z 23 jsou běhy a slitky (`ii`, `iii`, `ch`, `sh`, `cth`, `ckh`, `cph`), které se shodují „v žádné sadě“ skoro z konstrukce. Bez `ii`, `iii` a vysokých znaků s lavicí (18 druhů) je T 16 a náhoda 0,39 %; jen s jednotlivými znaky přepisu (16 druhů) T 14 ze 16 a náhoda 2,7 % (podle četnosti 0,05 %).
- **Nezávislé opory jsou dvě, ne pět.** Shodu nesou „poslední znak slova“ (`l r m o`) a „před odstavcem“ (`k f`); bez kterékoli z nich je T 19. „Před řádkem“ a „první v popisku“ nepřidají nic, co by už v ostatních nebylo. Každá sada sama je slabá (náhoda 1,9 až 26 %). Zvlášť stojící znaky v textu (`o y d l r s`) nezmění nic.
- **Proti čtení: `ch` a `sh` na kole jsou, jen ne v prstencích znaků.** V prvním prstenci stojí samostatně `sh` (mezi `rkedam` a `ofol`) a ve třetím `ch'`. Když se počítají i značky prvního a třetího prstence včetně nich, T klesne na 19 (náhoda 0,25 %). Věta citace „co na kole není: `q`, `ch`, `sh`, `e`, `i`, `n`“ platí pro oba prstence znaků, ne pro celé kolo.
- **Kolo v tom není samo; sloupce značek ale nad jiné seznamy nevyčnívají.** Sloupec na f49v dá T 18 (náhoda 0,69 %), sloupec na f66r T 19 (0,22 %). Osamělé znaky v ostatních kruhových textech T 15 (14 %) a v obyčejných popiscích T 16 (6 %): chybějí jim vysoké znaky a `m`. **Oprava po recenzi:** tohle srovnání neplatí. Každý seznam je ve výpisu ve dvou prazích (znak aspoň jednou, aspoň dvakrát) a já u sloupců citovala ten lepší a u ostatních ten horší. S prahem „aspoň dvakrát“ padají sloupce na T 14 (f49v; 19 %) a T 16 (f66r; 4,5 %), kdežto obyčejné popisky dají T 17 (0,92 %); všechny popisky dohromady T 18 a T 19 při obou prazích. Že mají tři řady značek společnou vlastnost, kterou jiné seznamy nemají, z testu neplyne. Nejsilnější protipříklad ve výpisu jsou osamělé znaky odstavcového textu (T 18; 0,46 %), které vycházejí jako f49v. f49v ale nese čtyřikrát `e` a f66r dvakrát `sh`.
- **Konkurenční vysvětlení test neodliší.** Dělení „plná písmena proti tahům a slitkům“ (`e`, `i`, `ch`, `sh` složené z obloučků a čárek, `n` jako `i` s ocáskem) vysvětluje kolo o jeden znak líp (T 22 z 23) a nastavení k němu nepřidávají nic prokazatelného. Pak by shoda s okraji slov byla vlastnost písma, ne pomůcky. Z těchhle dat to rozhodnout nejde.

Meze: test vidí jen zásobu G; sedm ze sedmnácti míst řady jsou znaky, které text skoro nemá (`v`, `x`, `c`, `I`, `@169` až `@172`), a ty do něj nevstupují. Co se počítá za okraj, je volba (konec slova ano, začátek ne; se začátkem slova by nastavením bylo i `q`). Zasazená kontrola se známou odpovědí tu není, sílu udává přesná nula. Bez recenze.

**Soubory:** `scripts/wheel_alphabet.py`, `data/wheel_alphabet_run.txt`, [zpráva](docs/pozorovani/kolo_abeceda_nastaveni.md), FAKTA I44

### Střed f57v očima pěti čtenářů naslepo: z které strany je která postava a kdo na koho ukazuje
Hlavní relace přečetla střed f57v jako jednu postavu otočenou čtyřikrát o čtvrt kruhu (zezadu, z profilu, zepředu, z profilu) s rukama, které ukazují z postavy na postavu dokola, a rodina kol dostala to pořadí čtvrtin jako kandidáta. Jeden pohled na jeden výřez. Pět subagentů dostalo jen kruhový výřez středu bez prstenců, každý jinak otočený, a jen úkol popsat. Odpovědi jsou otočené zpět do polohy na stránce.

![Střed f57v bez prstenců, jak ho dostali čtenáři](images/znacky/f57v_stred_bez_prstencu.jpg)

**Výsledek:** **„jedna postava otočená čtyřikrát“ se nepotvrdila, ani ukazování dokola.**

| postava na stránce | pět čtenářů | hlavní relace |
|---|---|---|
| nahoře | zezadu 4, nejde poznat 1 | zezadu |
| vlevo | zepředu 5 | z profilu, tvář doprava |
| dole | zezadu 4, z profilu 1 | z profilu, tvář doleva |
| vpravo | zepředu 2, z profilu 2, nejde poznat 1 | zepředu |

- **Shoda je na třech postavách:** nahoře zezadu, vlevo zepředu, dole zezadu. Pravá je sporná. Dvě postavy proti sobě jsou zezadu; čtyři různé pohledy to nejsou.
- **Spodní postavu vidí z profilu jen čtenář s neotočeným obrázkem,** tedy ve stejné poloze, v jaké ji viděla hlavní relace. Čtyři s otočeným obrázkem ji vidí zezadu. Výklad postavy se mění s tím, jak je obrázek natočený.
- **Ruce:** spodní a pravá postava mají ruce skoro u sebe (zmiňuje všech pět, z toho pět zmínek jako jisté nebo dost jisté); horní sahá k levé (čtyři, tři jisté). Spojení levé se spodní je u všech jen nejisté. Kruh „každá ukazuje na další“ z toho nevychází, spíš dvě dvojice.
- **Ruce většinou končí u konců nápisů,** ne u postav; několik čtenářů to výslovně píše. Jestli ukazují na postavu, nebo na nápis, nejde říct.
- **Na čem se shodnou všichni:** osmilaločná růžice s kroužkem a tečkou, čtyři postavy hlavami ke středu (těla za kružnicí nejsou), osm nápisů, z toho čtyři jako paprsky.

Pět běhů téhož modelu; těla postav nejsou nakreslená, takže přiřazení paží je odhad i u čtenářů.

**Soubory:** `scripts/readers_f57v.py`, `data/readers_f57v_run.txt`, čtení a zadání v `data/readers_f57v/`, FAKTA I33

### Stojí znak `v` jinde než na kole?

Otázka RemoteFox (7. 10. 2026): „to písmeno v se normálně v textu používá?“ Spočítány výskyty písmene `v` v celém přepisu po stránkách (komentáře a čísla vzácných znaků se nečtou).

**Výsledek:** **ne. `v` stojí v přepisu patnáctkrát: čtrnáctkrát na f57v a jednou na f3r. Vedle čtyř znaků psaných číslem je to pátý znak řady sedmnácti, kterým kniha nepíše.**

- **Na kole:** páté místo řady čtyřikrát, těsně u znaku 169 čtyřikrát (přepis `169v`), jako značka v prvním prstenci třikrát (`v`, `vs`, `v`), ve třetím dvakrát (`vo`, `v`) a ve čtvrtém jednou.
- **Mimo kolo:** f3r.9, `sho vor sheoldam otchody ol` (ruka 1). Na skenu je první znak toho slova malá stříška, tvarem `v` z kola podobná, užší; z jednoho výskytu nejde říct, jestli je to `v`, nebo nedotažený jiný znak.
- **Co mohlo stát místo `vor`** (slova téže šablony v běžném textu podoby A, a kolikrát stojí hned po slově na `-o`, jako `vor` po `sho`):

| slovo | kolikrát v podobě A | z toho hned po slově na `-o` | kolikrát by se po `-o` čekalo |
|---|---|---|---|
| `vor` | 1 | 1 | 0,1 |
| `ror` | 1 | 1 | 0,1 |
| `lor` | 4 | 0 | 0,2 |
| `sor` | 20 | 0 | 1,2 |

- **Jediné `ror` knihy stojí ve stejném okolí:** f90v1.6 `shctheo ror sheol ol` proti `sho vor sheoldam otchody ol`. Přepis má u něj nejisté mezery z obou stran (`shctheo,ror,sheol,ol`). `lor` má jiný tvar prvního znaku; `sor` a `ror` začínají háčkem, ale větším.
- **Znaky kola s nejvýš pěti výskyty jinde** jsou jen tyhle: 169 (jednou ve sloupci na f66r), 170, 171, 172 (jednou ve sloupci na f66r) a `v`. Další v pořadí je `x`: 7 na kole a 34 jinde (pracovní počet mimo skript).
- **Kde `v` a číslované znaky na kole stojí** (čáry ze středu ke každému výskytu): `v` u znaku 169 stojí na 358°, 91°, 182° a 262°, tedy tři ze čtyř do dvou stupňů na osách skenu; čtyři ze šesti značek `v` leží u začátku prstenců (294° až 333°). Číslované znaky mimo řadu:

| znak | prstenec | položka | úhel | co leží na téže loukoti v řadě |
|---|---|---|---|---|
| 171 | 2 | `171` | 23,6° | – |
| 171 | 2 | `171` | 114,2° | – |
| 171 | 2 | `171` | 200,9° | – |
| 171 | 2 | `171` | 284,6° | – |
| 171 | 4 | `171` | 79,7° | `m` |
| 169 | 2 | `169v` | 355,4° | – |
| 169 | 2 | `169v` | 89,3° | – |
| 169 | 2 | `169v` | 179,5° | – |
| 169 | 2 | `169v` | 259,4° | – |
| 170 | 2 | `170` | 16,8° | – |
| 170 | 2 | `170` | 106,2° | – |
| 170 | 2 | `170` | 195,4° | – |
| 170 | 2 | `170` | 278,6° | – |
| 170 | 4 | `170` | 2,0° | `t` |
| 172 | 2 | `172` | 41,7° | – |
| 172 | 2 | `172` | 131,4° | – |
| 172 | 2 | `172` | 216,8° | – |
| 172 | 2 | `172` | 298,6° | – |
| 172 | 3 | `172` | 235,2° | `v` |

- **Dvě hypotézy RemoteFox, neměřené:** `v` je separátor (znaky, které jsou jen na kole, dělí řadu na `o l d r` · `x k m f/p` · `t r` · `y c`, tedy 4, 4, 2, 2); `v` je zobáček, který ukazuje na slovo nad sebou, možná při otáčení kruhů.

Meze: počty jsou z přepisu; tvar na f3r je posouzen na jednom výřezu, bez srovnání s více výskyty `s` a `r` téhož listu; úhel `v` uvnitř položek `169v`, `vs`, `vo` je odhad podle pořadí znaků; „osy skenu“ nejsou změřené osy listu. Ve spisu dřív stálo „dvanáctkrát a pokaždé na f57v“ (I7).

**Soubory:** `scripts/theory_page_figures.py`, `data/theory_page_figures_run.txt`, `scripts/f57v_quarters.py`, `data/f57v_quarters_run.txt`, `images/teorie/f3r_vor.jpg`, `images/teorie/f3r_vor_kandidati.jpg`, `images/teorie/f57v_kolo_cary_do_v.jpg`, FAKTA I61

### Je na začátku prstenců nakreslená čára, a kde leží hranice čtvrtin?

Upozornění RemoteFox (7. 10. 2026): „tam co je dairal, reálně je čára už“. Čtvrtina je jedno opakování řady sedmnácti; hranice se bere jako střed mezery mezi posledním znakem jednoho opakování a prvním znakem dalšího. Začátek prstenců a okolí ostatních tří hranic jsem prošla na skenu narovnaném do pásů.

| čtvrtina | mezera před prvním znakem řady | hranice | šířka čtvrtiny |
|---|---|---|---|
| 1. | 300,0° až 308,6° (8,6°) | 304,3° | 100,4° |
| 2. | 43,1° až 46,2° (3,1°) | 44,7° | 89,4° |
| 3. | 133,0° až 135,2° (2,2°) | 134,1° | 85,0° |
| 4. | 218,4° až 219,8° (1,4°) | 219,1° | 85,1° |

**Výsledek:** **ano. V prstencích 1, 2 a 3 je přes pás nakreslený tah a ty tři tahy leží na jedné přímce, která nemíří do středu kola. Na ostatních třech hranicích žádný tah není.**

| prstenec | co tam je | kde |
|---|---|---|
| 1 | jeden tah přes celý pás, mezi `saiin` a `v` | asi 307° |
| 2 | dvě svislé čárky těsně vedle sebe, uprostřed mezery mezi `172` a `o` | asi 304° |
| 3 | šikmý tah přes celý pás, mezi `v` a `daiin` | nahoře asi 303°, dole asi 301° |
| 4 | v mezeře mezi `l` a `o` (288° až 299°) tah není, jen tečka na vnější kružnici | asi 296° |

Přímka proložená šesti konci tahů a první položka každého prstence za ní:

| prstenec | přímka protíná střed pásu na | první položka za ní začíná na | o kolik za přímkou |
|---|---|---|---|
| 1 | 306,7° | 308,2° (`v`) | 1,5° |
| 2 | 304,7° | 308,6° (`o`) | 3,8° |
| 3 | 301,6° | 305,6° (`daiin`) | 4,1° |
| 4 | 297,4° | 298,9° (`o`) | 1,4° |

- **Přímka míjí střed kola o 179 bodů skenu** (nejblíž mu je na 226°) a běží směrem 135,9°, skoro rovnoběžně s hranicí mezi druhou a třetí čtvrtinou. Konce tahů od ní leží 4, 10, 20, 2, 3 a 5 bodů. Paprsek od středu ji protne jen ve druhém prstenci; v úhlech proto každý vnitřní tah stojí o dva až tři stupně dřív.
- **Směr jednotlivých tahů:** prstenec 1 132°, prstenec 2 124° (kolmo na pás), prstenec 3 135°. Tah ve třetím prstenci má sám směr přímky; paprsek od středu by tam měl 122°.
- **Přímka prochází i mezerou čtvrtého prstence,** kde tah není, a text každého prstence začíná 1,4° až 4,1° za ní.
- **Mezera před prvním opakováním řady je 8,6°,** před ostatními 3,1°, 2,2° a 1,4°; první čtvrtina je široká 100,4°, ostatní 85,0° až 89,4°.
- **Co hranice čtvrtin v prstencích textu protínají:**

| hranice | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|
| před 1. čtvrtinou, 304,3° | `saiin` | mezera | mezera |
| před 2. čtvrtinou, 44,7° | `rkedam` | `lkeeol` | `k` |
| před 3. čtvrtinou, 134,1° | `dkals` | `eeety` | mezera |
| před 4. čtvrtinou, 219,1° | `daram` | `kedar` | `otodal` |

- **Jen první hranice leží v mezeře** (ve třetím a čtvrtém prstenci; v prvním zasáhne konec `saiin`, jehož tah stojí o tři stupně dál). Ostatní tři jdou v prvním a třetím prstenci pokaždé skrz slovo.

Meze: konce tahů jsou odečtené okem z narovnaného skenu, asi na půl stupně, a přímka stojí na třech krátkých tazích; směr jednoho tahu je jistý jen na několik stupňů. Moje první znění „není to jedna přímka“ bylo špatně (dívala jsem se na úhly, ne na rovinu); na neshodu paprsku se skutečnou čarou upozornil RemoteFox. Popis listu výš měl čárku z prvního pohledu u prstenců 2, 3 a 4.

**Soubory:** `scripts/f57v_quarters.py` (`STROKES`, `line_through_strokes`), `data/f57v_quarters_run.txt`, `images/teorie/f57v_kolo_ctvrtiny.jpg`, `images/teorie/f57v_zacatek_cary.jpg`, `images/teorie/f57v_ctvrtina_1.jpg` až `_4.jpg`, FAKTA I62

### Co leží na jedné loukoti se znaky řady a kam míří nápisy středu?

Řada obrázků pro kapitolu „Grafické vztahy v kole“ na stránce analýzy (zadání RemoteFox 7. 10. 2026; čáry skrz nápisy středu jsou námět Indyho). Loukoť je paprsek od středu kola středem znaku řady; položku protíná, když ten úhel leží mezi začátkem a koncem jejího inkoustu.

**Výsledek:** **prstence proti sobě zarovnané nejsou (totéž co I24, tady znak po znaku), nápisy středu nemíří přesně od středu, ale čtyři čáry vedené od znaku `d` řady skrz nápis téže čtvrtiny se sejdou v jednom bodě. Je to konstrukce, která jde udělat, ne doklad, že ji písař udělal.**

| prstenec | na značku | z toho na tentýž znak, jaký má řada | na slovo | do mezery |
|---|---|---|---|---|
| 1 | 9 | 0 (žádný) | 40 | 19 |
| 3 | 9 | 0 (žádný) | 37 | 22 |
| 4 | 24 | 3 (`l`, `r`, `d`) | 21 | 23 |

- **Stejné místo řady nedá ve dvou čtvrtinách stejnou položku ani jednou,** v žádném ze tří prstenců. Tabulky po čtvrtinách jsou ve výpisu.
- **Čára ze středu kola středem nápisu a osa nápisu samého** (osa je hlavní směr inkoustu slova; „míjí střed o“ v bodech skenu):

| nápis | čára | úhel u nápisu | úhel na okraji | míjí střed o | řada | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|---|---|---|
| `aralarar` | ze středu skrz střed slova | 57,2° | 57,2° | 0 | 3. místo 2. čtvrtiny, `d` | `sh` | `dkedar` | `x` |
| `aralarar` | osa slova | 58,5° | 59,6° | 5 | mezera | mezera | `dkedar` | mezera |
| `okeely` | ze středu skrz střed slova | 134,6° | 134,6° | 0 | mezera | `dkals` | `eeety` | mezera |
| `okeely` | osa slova | 135,8° | 142,7° | 23 | mezera | mezera | mezera | mezera |
| `ocfhor okear` | ze středu skrz střed slova | 225,5° | 225,5° | 0 | 3. místo 4. čtvrtiny, `d` | `qokar` | `dal` | mezera |
| `ocfhor okear` | osa slova | 226,3° | 236,2° | 45 | 5. místo 4. čtvrtiny, `v` | `okal` | `172` | `sheky` |
| `arkaldy` | ze středu skrz střed slova | 327,2° | 327,2° | 0 | mezera | `soeos` | mezera | `m` |
| `arkaldy` | osa slova | 326,8° | 316,6° | 45 | mezera | `l` | `otey` | mezera |

- **Přesně od středu je napsaný jen `aralarar`.** Osy ostatních tří míjejí střed o 23 až 45 bodů a na okraji končí o 8° až 11° jinde než paprsek od středu.
- **Čtyři čáry od stejného místa řady, každá středem nápisu své čtvrtiny** (společný bod nejmenšími čtverci a jak daleko ho čáry míjejí):

| místo | znak | společný bod: bodů od středu, směr | čáry ho míjejí o (bodů skenu, 1. až 4. čtvrtina) | úhly mezi sousedními čarami |
|---|---|---|---|---|
| 1 | `o` | 44, 54° | 41, 42, 37, 34 | 100°, 93°, 83°, 85° |
| 2 | `l` | 41, 55° | 23, 24, 20, 20 | 100°, 92°, 81°, 87° |
| 3 | `d` | 40, 57° | 1, 1, 1, 2 | 100°, 92°, 78°, 90° |
| 4 | `r` | 36, 67° | 24, 23, 21, 19 | 98°, 92°, 79°, 91° |
| 5 | `v` | 33, 76° | 44, 44, 38, 38 | 97°, 92°, 79°, 92° |
| 6 | `x` | 30, 76° | 69, 68, 57, 60 | 97°, 91°, 78°, 94° |
| 7 | `k` | 29, 84° | 91, 92, 74, 81 | 97°, 91°, 78°, 95° |
| 8 | `m` | 25, 92° | 107, 108, 88, 98 | 96°, 91°, 78°, 95° |
| 9 | `f` | 23, 107° | 125, 134, 103, 121 | 96°, 90°, 80°, 93° |
| 10 | `169v` | 17, 116° | 145, 152, 121, 143 | 95°, 90°, 81°, 95° |
| 11 | `t` | 10, 131° | 161, 168, 138, 163 | 92°, 90°, 82°, 96° |
| 12 | `r` | 3, 166° | 171, 179, 152, 182 | 90°, 89°, 85°, 96° |
| 13 | `170` | 4, 24° | 184, 188, 159, 198 | 90°, 87°, 85°, 98° |
| 14 | `171` | 9, 41° | 197, 197, 162, 212 | 91°, 84°, 86°, 99° |
| 15 | `y` | 10, 43° | 204, 204, 166, 220 | 92°, 83°, 87°, 98° |
| 16 | `c` | 15, 56° | 210, 203, 164, 226 | 92°, 81°, 86°, 101° |
| 17 | `172` | 17, 65° | 213, 202, 163, 229 | 90°, 82°, 85°, 103° |

- **U třetího místa, znaku `d`, se čáry sejdou na 1 až 2 body skenu;** společný bod leží 40 bodů od středu kružnic směrem 57°. Úhly mezi čarami jsou 100°, 92°, 78° a 90°.
- **Přímky dvojicí protějších nápisů** svírají 89,8° a kříží se 30 bodů od středu:

| přímka | konec v 1. nebo 2. čtvrtině | konec ve 3. nebo 4. čtvrtině |
|---|---|---|
| nápisy 1. a 3. čtvrtiny | 322,8°, nejblíž 4. místo 1. čtvrtiny `r` (-1,9°) | 140,3°, nejblíž 2. místo 3. čtvrtiny `l` (-0,2°) |
| nápisy 2. a 4. čtvrtiny | 52,8°, nejblíž 2. místo 2. čtvrtiny `l` (+1,3°) | 230,0°, nejblíž 4. místo 4. čtvrtiny `r` (-1,2°) |

- **Řada sama je do kříže rozvržená kolem bodu pod středem kružnic:** přímka tímtéž místem řady v první a třetí čtvrtině a přímka tímtéž místem ve druhé a čtvrté svírají u všech sedmnácti míst 85,8° až 89,8° a kříží se 55 až 108 bodů od středu směrem 176° až 202°. Kříž s rameny po 90° vedený ze středu kružnic stejným místem ve všech čtvrtinách neprojde (tabulka ve výpisu).
- **Nápisy středu proti hranicím čtvrtin:**

| nápis | jak je psaný | kde leží | od hranice |
|---|---|---|---|
| `otodaram` | obloukem | 43° až 72° | hranice 44,7° leží uvnitř, 2° od začátku nápisu |
| `oparairdly` | obloukem | 124° až 156° | hranice 134,1° leží uvnitř, 10° od začátku nápisu |
| `olkeedal` | obloukem | 196° až 226° | hranice 219,1° leží uvnitř, 23° od začátku nápisu |
| `otardaly` | obloukem | 255° až 306° | hranice 304,3° leží uvnitř, 49° od začátku nápisu |
| `aralarar` | paprskem | 57,2° | 12,5° za hranicí své čtvrtiny |
| `okeely` | paprskem | 134,6° | 0,5° za hranicí své čtvrtiny |
| `ocfhor okear` | paprskem | 225,5° | 6,4° za hranicí své čtvrtiny |
| `arkaldy` | paprskem | 327,2° | 22,9° za hranicí své čtvrtiny |

- **Čtení RemoteFox, neměřené:** střed je přechodový graf mezi čtyřmi čtvrtinami; nápis psaný obloukem leží na hranici a vede mezi sousedy oběma směry, nápis psaný paprskem leží ve čtvrtině a vede naproti. Tabulka a nákres jsou na [stránce analýzy](remotefox_analyza_kola.md#transition-graph-of-the-centre). Graf je úplný, takže žádný sled stavů nezakazuje.

Meze: nic z toho nemá nulu ani zasazenou kontrolu. Že se čáry u nějakého místa na začátku řady skoro sejdou, plyne z polohy nápisů; že to vyjde přesně na znak, a ne mezi dva, je náhoda asi jedna ku pěti (můj odhad z kroku mezi sousedními místy, ne výpočet). Shoda na 1 až 2 body je lepší než přesnost středů. Osa krátkého slova je jistá jen na několik stupňů (bez ořezu vyšla o 3° až 5° jinak).

**Soubory:** `scripts/f57v_quarters.py`, `data/f57v_quarters_run.txt`, `images/teorie/f57v_kolo_loukote.jpg`, `images/teorie/f57v_kolo_cary_z_napisu.jpg`, `images/teorie/f57v_kolo_cary_jednim_znakem.jpg`, `images/teorie/f57v_prechodovy_graf.svg`, FAKTA I63

### Jsou prstence 1 a 3 jeden text, který se čte od třetího?

Hypotéza 1 RemoteFox ze [stránky analýzy](remotefox_analyza_kola.md#hypotheses-to-verify): „Prstence 1 a 3 jsou jeden text a čte se nejdřív třetí, potom první. Do třetího se nevešel, tak pokračuje ve vnějším.“ Hypotéza říká tři věci a každá jde na listu změřit zvlášť: že se text do třetího prstence nevešel (místo), co stojí na spoji obou prstenců, a jestli věci, které oba prstence sdílejí, stojí za sebou, nebo vedle sebe. Text knihy se nepoužívá, takže podoby korpusu do toho nevstupují.

**Výsledek:** **jeden text: ano, slabě, drží to spoj. Pořadí „třetí, potom první“: nerozhodnuto, `v` mluví spíš pro ně. Důvod „nevešel se“: ne, třetí prstenec končí volným místem.**

**Spoj.** Co stojí po obou stranách začátku:

| prstenec | poslední dvě položky | první dvě položky |
|---|---|---|
| 1 | `sher` `saiin` | `v` `sa` |
| 3 | `daro` `v` | `daiin` `otey` |

Třetí prstenec končí znakem `v` a první jím začíná; první končí slovem `saiin` a třetí začíná slovem `daiin`. Proti tomu každý začátek, který oba prstence mohly mít (prstenec pootočený po položkách, pořadí položek zůstává):

| co | na listu | při kolika začátcích |
|---|---|---|
| konec 3. = začátek 1. | ano (`v`, `v`) | 22 z 1643 (1,3 %) |
| konec 1. = začátek 3. | ne (`saiin`, `daiin`) | 22 z 1643 (1,3 %) |
| aspoň jeden z obou spojů stejný | ano | 42 z 1643 (2,6 %) |
| konec 1. a začátek 3. jsou slova lišící se nejvýš jedním písmenem | ano | 14 z 1643 (0,9 %) |
| konec 3. a začátek 1. jsou slova lišící se nejvýš jedním písmenem | ne | 14 z 1643 (0,9 %) |
| konec 3. = začátek 1. a zároveň konec 1. skoro jako začátek 3. | ano | 1 z 1643 (0,1 %) |

- **Obojí naráz vyjde při jediném z 1 643 začátků, tom skutečném.** Stejná položka na spoji 3 → 1 sama v 1,3 %, slova lišící se jedním písmenem na spoji 1 → 3 sama v 0,9 %.
- **Znak `v` stojí u začátku ve všech třech prstencích s textem** (I61: knize jako písmeno neslouží):

| prstenec | položek `v` | nejbližší ke spoji | tak blízko nebo blíž při kolika začátcích |
|---|---|---|---|
| 1 | 2 | 1. položka od začátku | 4 z 53 (7,5 %) |
| 3 | 1 | 1. položka od konce | 2 z 31 (6,5 %) |
| 4 | 1 | 2. položka od začátku | 4 z 35 (11,4 %) |

Ve všech třech naráz 0,06 % začátků. To je ale součin tří podílů s mezemi položenými na pozorované hodnoty, a `v` na konci třetího a na začátku prvního prstence je totéž pozorování jako spoj výš; nové je jen `v` ve čtvrtém. Přirozené míry dají 0,11 až 0,22 % a „obojí naráz“ na spojích je v rodině všech takových kombinací 3 začátky z 1 643, tedy 0,18 % ([recenze](docs/pozorovani/spojeni_recenze.md), vlastní počet).

- **Čtení RemoteFox (8. 10. 2026), neměřené:** „to `v` je, že to skočilo seshora, nebo naopak, a spojuje to `saiin` a `daiin`.“ Tedy `v` jako značka skoku mezi prstenci; sedí k jeho dřívější hypotéze o `v` jako zobáčku.
- **Kterým směrem skok jde, spoj sám neřekne;** je souměrný, dá se číst jako smyčka 3 → `v` `v` → 1 → `saiin` `daiin` → 3. Jedna stopa pro „ze třetího do prvního“: každé `v` stojí těsně u textu na své straně nakreslené čáry, tedy na konci třetího prstence a na začátku prvního:

| prstenec | mezera mezi `v` a sousedem na téže straně čáry | mezera mezi `v` a sousedem přes čáru |
|---|---|---|
| 1 | 1,6° (`sa`) | 2,1° (`saiin`) |
| 3 | 3,3° (`daro`) | 10,1° (`daiin`) |

**Místo.** Text, který se nevešel, popíše prstenec až do konce.

| prstenec | položek | mezera na spoji | střední mezera jinde | největší mezera jinde | místa navíc | to je znaků |
|---|---|---|---|---|---|---|
| 1 | 53 | 2,1° | 2,0° | 4,5° | 0,2° | 0,1 |
| 2 (řada) | 68 | 8,6° | 2,0° | 4,2° | 6,6° | 1,3 |
| 3 | 31 | 10,1° | 3,0° | 5,2° | 7,1° | 2,2 |
| 4 | 35 | 10,5° | 3,2° | 6,3° | 7,2° | 1,3 |

- **Třetí prstenec končí mezerou 10,1°,** dvakrát větší než kterákoli jiná v něm (5,2°); nad obyčejnou mezeru je to 7,1°, místo asi pro dva znaky. Stojí v ní jen nakreslená čára.
- **Stejně velkou mezeru na začátku mají i oba prstence znaků** (8,6° a 10,5°); může to tedy být úmyslný okraj u čáry, ne zbylé místo. Bez mezery je jen první prstenec: `saiin` končí u čáry a `v` začíná hned za ní.
- **Písmo se ke konci nezužuje, ale rozšiřuje:**

| prstenec | 1. čtvrtina od začátku | 2. čtvrtina od začátku | 3. čtvrtina od začátku | 4. čtvrtina od začátku | první 4 slova | poslední 4 slova |
|---|---|---|---|---|---|---|
| 1 | 25,5 (6 slov) | 29,5 (8 slov) | 29,3 (8 slov) | 33,2 (7 slov) | 25,8 | 33,6 |
| 3 | 26,3 (5 slov) | 29,8 (4 slov) | 30,3 (4 slov) | 29,3 (5 slov) | 26,6 | 28,9 |

| prstenec | slov | roste šířka písmene s místem slova? (pořadová korelace) | stejně nebo víc při novém rozdání slov |
|---|---|---|---|
| 1 | 29 | 0,50 | 0,4 % |
| 3 | 18 | 0,34 | 8,2 % |

- **Kontrola, že by zúžení bylo vidět:** řada sedmnácti se do druhého prstence vejít musela čtyřikrát a písař ji opakování od opakování stahuje, o 15 %:

| opakování | od začátku prvního znaku po konec posledního | mezera před ním |
|---|---|---|
| 1. | 94,6° | 8,6° |
| 2. | 86,8° | 3,1° |
| 3. | 83,2° | 2,2° |
| 4. | 80,2° | 1,4° |

- **V prvním prstenci je to obráceně:** poslední čtvrtina je psaná o 30 % šířeji než první (33,2 proti 25,5 bodu na písmeno) a roste to plynule (0,4 % při novém rozdání slov). Tak píše ten, komu text dochází dřív než místo, ne ten, kdo musí pokračovat jinde.

**Vedle sebe, nebo za sebou.** Co mají oba prstence společného (slovo nebo celá skupina sousedních značek) a kde to stojí:

| co | v 1. prstenci | ve 3. prstenci | o kolik stupňů vedle |
|---|---|---|---|
| `s y` | 99° | 95° | 4,2° |
| `o d` | 353° | 360° | 6,4° |
| `v` | 309° | 294° | 15,2° |
| `dal` | 179° | 227° | 48,4° |
| `sh` | 57° | 201° | 144,2° |
| `otey` | 117° | 321° | 155,8° |

| jak blízko protějšku | společných věcí tak blízko | tolik nebo víc při pootočení | nejvíc při pootočení |
|---|---|---|---|
| do 5° | 1 z 6 | 120 z 720 (16,7 %) | 1 |
| do 10° | 2 z 6 | 37 z 720 (5,1 %) | 2 |
| do 15° | 2 z 6 | 60 z 720 (8,3 %) | 3 |
| do 20° | 3 z 6 | 37 z 720 (5,1 %) | 3 |

- **Na jednom paprsku stojí jen `s y`, skoro i `o d`;** při pootočení prstenců proti sobě to vyjde v 5 až 17 % poloh podle toho, jak blízko se počítá. Dva rovnoběžné opisy téže věci to nejsou.
- **Značky pod značkami:** z 10 skupin značek třetího prstence mají značku prvního na svém paprsku 2 (`s y`, `sh`); při pootočení v průměru 3,6.
- **Značky jednoho prstence a slovo na témže paprsku ve druhém k sobě nepatří:**

| značky z | slovo z | skupin se slovem na paprsku | sedí | které | při pootočení v průměru | tolik nebo víc |
|---|---|---|---|---|---|---|
| 1 | 3 | 9 z 12 | 2 | `l y` a `otey`, `d o l` a `daiin` | 1,2 | 243 z 720 (33,8 %) |
| 3 | 1 | 7 z 10 | 0 | – | 0,5 | 720 z 720 (100,0 %) |

Meze: jeden list a jeden spoj. Dvojic na spoji jsem si všimla na výpisu položek dřív, než jsem je počítala, takže 0,1 % je odhad shora na to, jak vzácné to je, ne předem vyslovená zkouška; a „skoro stejné slovo“ je u slov na `-aiin` snazší než u jiných. Šířka písmene stojí na 29 a 18 slovech a na úhlech odečtených ze skenu; slova s `i` jsou užší a rozdání slov to bere jen jako šum. Kontrola je jedna (řada sedmnácti) a je to jiný druh zápisu než slova. Jestli se prstence jiných kruhových stránek knihy na začátku taky vážou opakováním, neměřeno; to by řeklo, jestli je to zvyk písaře. Bez recenze.

**Soubory:** `scripts/f57v_ring_order.py`, `data/f57v_ring_order_run.txt`, `images/teorie/f57v_kolo_prstence_1_3.jpg`, `images/teorie/f57v_zacatek_cary.jpg`, FAKTA I67

### Jdou sloupce listu f66r po některém prstenci kola?

Zadání RemoteFox (8. 10. 2026 v noci): „prostě nějak se to musí na sebe matchovat … můžeme najebat všechno do polí a pak ty pole nějak posouvat mezi sebou?“ List f66r a kolo jsou jeden kus pergamenu a sloupec znaků na listu má znaky, které jinde než na kole nejsou. Všechno, co na kole stojí v řadě (položky, slova a jednotlivé znaky prstenců 1, 3 a 4, řada, prstence za sebou, slova středu), jsem posouvala proti všemu, co stojí v řadě na listu (znaky sloupce, slova sloupce, první, druhá a poslední slova řádků, řádky, text slovo po slovu): od každého místa prstence, po směru i proti směru hodin, po jednom i ob jedno. Dvojice sedí, když jsou dva znaky tentýž znak, když slovo znakem začíná nebo končí, nebo když se dvě slova liší jedním glyfem či sdílejí první nebo poslední tři. Nula: pole z listu v náhodném pořadí.

**Výsledek:** **nález to není; po kalibraci a po pohledu na tvary poctivě nerozhodnuto. Sloupec slov položený na čtvrtý prstenec proti směru hodin dá 8 slov z 15, která začínají nebo končí svou položkou (0,03 % při přeházení slov), ale totéž hledání najde stejně vzácnou shodu na 4,3 % náhodných listů, a dvě z osmi shod stojí na tom, že se týž tvar čte jednou `r` a jednou `s`. Při jednom čtení je to 7 z 15 a 0,5 až 0,8 %, tedy tolik, kolik hledání najde na náhodném listu běžně.** Slovo „na úrovni náhody“, které tu stálo, bylo pevnější, než kalibrace unese ([druhá recenze](docs/pozorovani/spojeni_recenze.md), nález 4): 4,3 % je číslo, které se jinde počítá mezi „pod 5 %“, a zasazená shoda osmi slov z 15 vypadá v hledání stejně jako skutečný list (medián 0,020 % proti 0,03 %). Rozhoduje čtení háčků na 70° a 24°, a to byl úsudek z výřezů. Tvar je teď změřený ([zápis](#jsou-hacky-ctvrteho-prstence-ktere-prepis-cte-r-a-s-jeden-tvar), I79): čtyři slepí čtenáři čtou všech šest háčků čtvrtého prstence jako jeden tvar. Při jednotném čtení, ať `r` (0,28 %), nebo `s` (0,76 %), sedí 7 slov z 15, což je běžné. **Nález to není.**

**Přepočet 12. 10. 2026** (RemoteFox: „přepočítej tu kapitolu“). Tři skripty puštěné znovu s dnešním čtením kola: `e` na šestnáctém místě řady a ve čtvrtém prstenci (dřív `c`), `m` místo `g`, `y` ve čtvrtém prstenci na 111° až 115°. Tabulky níž jsou z běhu 8. 10.; kde se liší, platí tohle:

| co | 8. 10. | 12. 10. |
|---|---|---|
| sloupec slov proti čtvrtému prstenci, proti směru hodin | 8 z 15 | 8 z 15 |
| totéž po směru hodin | 5 z 15 | 5 z 15 |
| při přeházení slov sedí v průměru | 4,5 | 4,8 |
| stejně nebo víc při přeházení (400 000 přeházení) | 0,0307 % | 0,0583 % |
| po vynásobení 388 porovnáními | 11,9 % | 22,6 % |
| náhodný list: nejvzácnější porovnání aspoň jako u f66r | 13 ze 300 (4,3 %; 2,5 až 7,3 %) | 19 ze 300 (6,3 %; 4,1 až 9,7 %) |
| náhodný list: sloupec slov aspoň 8 z 15 | 17 (5,7 %) | 12 (4,0 %) |
| háčky na 70° a 24° oba `r`; oba `s` | 7 z 15; 0,48 % a 0,77 % | 7 z 15; 1,08 % a 1,95 % |
| `r` a `s` jeden znak na kole i na listu | 8 z 15; 0,23 % | 8 z 15; 0,59 % |
| jen začíná položkou; jen končí položkou | 4 z 15 (11,6 %); 4 z 15 (34,6 %) | 5 z 15 (1,2 %); 4 z 15 (57,0 %) |
| zasazená shoda 8 slov z 15: je nejvzácnější porovnání hledání | 75 z 80 | 62 z 80 |
| sloupec znaků proti čtvrtému prstenci | 8 z 34 (0,8 %) | 8 z 34 (1,4 %) |
| nejdelší společný kus sloupce znaků a prstence | `s` `f` `c` (14,1 %) | `s` `f` `e` (17,2 %) |

- **Shoda je stejná, vzácnost zhruba poloviční.** Verdikt se nemění: nález to není.
- **`qotesy` má teď svou položku uvnitř** (`e` na 10°), mezi shody se nepočítá. Řádek „jen začíná položkou“ dává 5, kdežto na tomhle zarovnání začínají položkou 4 slova (`rary`, `salf`, `fary`, `doly`); odkud je pátý, jsem nedohledala.
- **Znaky u slov podle přepisu RemoteFox z papíru** (`papir_prepis.txt`; slovo má znaky svého řádku a řádků pod ním až k dalšímu slovu, jedenáctkrát dva a čtyřikrát tři). Od přiřazení podle výšky na skenu se liší u 10 slov z 15. Slovo jako znak prstence, střed a znak ze sloupce: táž tři slova (`rary`, `salf`, `fary`), 3 ze 4, náhodou ve 4,15 % (podle skenu 4,04 %). Znaky vedle slova proti kolu: 1. prstenec 1 společný znak (85,2 %), 3. prstenec 2 (47,2 %), řada 2 (72,3 %); podle skenu 0, 1 a 3 (100 %, 83,6 %, 43,2 %). Nic z toho se nezvedlo.

Soubory přepočtu: `data/f66r_wheel_match_run.txt`, `data/f66r_match_calibration_run.txt`, `data/f66r_column_words_run.txt`.

Porovnání: 388. Vzácnějších než 5 % je 12 (náhodou by jich bylo asi 19), vzácnějších než 1 % je 3 (náhodou asi 4).

| pole z kola | pole z listu | krok | od místa | sedí | při přeházení listu | stejně nebo víc |
|---|---|---|---|---|---|---|
| 4. prstenec, položky (35) | slova sloupce (15) | -1 | 16 | 8 | 4,4 | pod 0,25 % |
| všechny prstence za sebou (195) | slova sloupce (15) | -1 | 176 | 8 | 4,6 | 0,2 % |
| 4. prstenec, znaky (28) | znaky sloupce (34) | -1 | 0 | 8 | 5,1 | 0,5 % |
| všechny prstence za sebou (195) | text slovo po slovu (266) | +2 | 50 | 40 | 34,3 | 1,2 % |
| prstence 3 a 1 za sebou, položky (88) | druhá slova řádků (32) | -2 | 84 | 9 | 6,6 | 1,8 % |
| 3. prstenec, slova (18) | řádky (32) | -1 | 8 | 13 | 10,0 | 2,2 % |
| 3. prstenec, značky (15) | druhá slova řádků (32) | +1 | 3 | 10 | 7,4 | 2,2 % |
| prstence 3 a 1 za sebou, značky (40) | poslední slova řádků (32) | +2 | 0 | 12 | 9,0 | 2,2 % |

- **Celé hledání nedalo vzácných shod víc, než dá náhoda** (12 pod 5 %; strop při nezávislých porovnáních by byl 19). První dvě nejvzácnější jsou totéž zarovnání (místo 176 všech prstenců za sebou je položka 16 čtvrtého); třetí, sloupec znaků, je jiné zobrazení a se sloupcem slov se na prstenci a kroku shodne náhodou v 6,7 % listů (recenze).

Sloupec slov sám, s padesáti tisíci přeházeními:

| směr | nejlepší začátek | sedí | při přeházení slov | stejně nebo víc | po vynásobení počtem porovnání hledání |
|---|---|---|---|---|---|
| proti směru hodin | položka na 70° | 8 z 15 | 4,5 | 0,026 % | 10 % |
| po směru hodin | položka na 323° | 5 z 15 | 4,5 | 43,534 % | 100 % |

| slovo sloupce | znaky vedle něj | položka 4. prstence | kde | jak sedí |
|---|---|---|---|---|
| `rary` | `y` `o` | `r` | 70° | začíná |
| `sals` | `s` `sh` | `l` | 62° | obsahuje |
| `qor` | `y` `d` `o` | `x` | 55° | – |
| `dary` | `f` `169` | `k` | 47° | – |
| `ykeol` | `x` `air` `d` | `l` | 38° | končí |
| `saly` | `sh` `y` | `y` | 32° | končí |
| `salf` | `f` `f` | `s` | 24° | začíná |
| `fary` | `y` `o` | `f` | 17° | začíná |
| `qotesy` | `d` `s` `f` | `c` | 10° | – |
| `ykaly` | `c` `172` | `170` | 2° | – |
| `doly` | `x` `t` | `d` | 355° | začíná |
| `saiin` | `o` `195` `l` | `aiin` | 343° | končí |
| `qokal` | `r` `t` | `m` | 330° | – |
| `qolsa` | `o` `x` `p` | `r` | 323° | – |
| `raral` | `d` | `l` | 315° | končí |

![Slova sloupce f66r vyříznutá ze skenu vedle položek čtvrtého prstence kola, na které vycházejí](images/teorie/f66r_slova_proti_prstenci4.jpg)

![Kolo na f57v s patnácti položkami čtvrtého prstence, na které vychází sloupec slov f66r](images/teorie/f57v_kolo_sloupec_slov.jpg)

- **Je to patnáct položek hned za začátkem čtvrtého prstence** (za `o` a `v`), od 315° do 70°, čtených pozpátku: první slovo sloupce leží na položce nejdál od začátku.
- **`saiin` vychází na jediné slovo, které ten úsek prstence má, `aiin`.**
- **Počet shod na čtení skoro nestojí, vzácnost ano:**

| čtení | sedí proti směru hodin | při přeházení slov | stejně nebo víc |
|---|---|---|---|
| naše čtení | 8 z 15 | 4,5 | 0,06 % |
| `r` a `s` jako jeden znak | 8 z 15 | 5,2 | 0,26 % |
| vybledlé `l` na 315° jako `x` | 7 z 15 | 4,4 | 0,52 % |
| druhá čtení přepisu v prstenci (`a`, `r`, `r`, `r` místo `v`, `s`, `s`, `s`) | 7 z 15 | 4,2 | 0,20 % |
| druhé slovo sloupce `rals` místo `sals` | 8 z 15 | 4,6 | 0,05 % |
| třetí slovo sloupce `qon` místo `qor` | 8 z 15 | 4,3 | 0,01 % |

- **Položka na 70° a položka na 24° mají na skenu týž tvar** a přepis u té druhé váhá mezi `s` a `r`. Pět háčků čtvrtého prstence (323°, 24°, 70°, 137°, 282°) je jeden tvar a stejný mají `r` v řadě; jiný je jen `r` na 106° (čárka s tečkou). Shody `rary` na `r` a `salf` na `s` tedy nemůžou platit obě, leda by `r` a `s` byl jeden znak i na listu. `l` na 315° je vybledlé a vypadá spíš jako křížek.

![Znaky kola, které přepis čte r nebo s: čtvrtý prstenec, řada a značky prstenců 1 a 3](images/teorie/f57v_hacky_r_s.jpg)

**Slovo jako znak prstence, střed a znak ze sloupce** (návrh RemoteFox: „možná jsou to části těch slov“):

Slov, která začínají svou položkou čtvrtého prstence, je 4; z nich končí jedním ze znaků, které stojí vedle nich na listu, 3. Při novém rozdání skupin znaků mezi slova v průměru 1,00; tolik nebo víc v 4,04 %.

| slovo | znak 4. prstence vpředu | střed | znak ze sloupce vzadu |
|---|---|---|---|
| `rary` | `r` | `ar` | `y` |
| `salf` | `s` | `al` | `f` |
| `fary` | `f` | `ar` | `y` |

- **Je to táž stavba jako u dvou příkladů ve třetím prstenci** (`o d` `okeeod`, `l o` `lkeeol`; I68): znak vpředu, střed, znak vzadu. Tady je první znak z čtvrtého prstence a druhý ze sloupce na listu. Tři slova a 4 %; vybráno po prohlédnutí.

**Co k tomu neříkají znaky vedle slov.** Znaky, které stojí na listu vedle slova, nejsou znaky, které na kole stojí u jeho položky čtvrtého prstence:

| odkud z kola | společných znaků | při novém rozdání skupin znaků | stejně nebo víc |
|---|---|---|---|
| 1. prstenec | 0 | 1,9 | 100,0 % |
| 3. prstenec | 1 | 1,5 | 83,6 % |
| řada | 3 | 2,4 | 43,2 % |

**Sloupec znaků** sedí nejlíp taky na čtvrtý prstenec proti směru hodin, ale slaběji:

Znak proti znaku, čtvrtý prstenec (jen jednotlivé znaky, 28) proti směru hodin: nejvíc 8 shod z 34, při přeházení sloupce 5,0, stejně nebo víc v 0,8 %.

- Nejdelší společný kus sloupce a prstence čteného proti směru hodin (znak přesně): `s` `f` `c`; stejně dlouhý nebo delší při přeházení sloupce v 14,1 %.
- Nejdelší společný kus sloupce a prstence čteného proti směru hodin (číslované znaky jako jeden): `s` `f` `c` `172`; stejně dlouhý nebo delší při přeházení sloupce v 1,1 %.

Co nevyšlo (rychlé počty mimo skript, bez výpisu):

- **Pořadí:** sloupec znaků není opis značek žádného prstence. Nejdelší společná podposloupnost s prstencem 3, 1, oběma za sebou, čtvrtým a s řadou, popředu i pozpátku, vyjde při přeházení sloupce stejně nebo líp ve 13 až 98 % případů.
- **Skupiny:** 15 skupin o dvou a více značkách z prstenců 1 a 3 (33 značek) proti 15 slovům sloupce s 34 znaky sedí počtem, ne obsahem: pět měr, obě pořadí prstenců, oba směry, nejlíp 5 %.
- **Paprsky:** znaky vedle slova nejsou první ani poslední glyfy toho, co stojí v prstencích 1 a 3 na paprsku jeho položky (9 z 33, přeházení 8,9), a velikost skupiny znaků nejde s počtem věcí na paprsku (korelace −0,38 až 0,31).
- **Pootočení řady:** o kolik by se řada musela pootočit, aby znak vedle slova stál nad jeho položkou, vychází pro každý znak jinak (−47° až +40°).

**Kalibrace a nezávislá recenze** (agent, 8. 10. 2026 k ránu; [poznámky](docs/pozorovani/spojeni_kalibrace.md)). Totéž hledání puštěné na kontrolní listy a kola; laťka je vzácnost nejlepšího porovnání skutečného listu, 0,0307 % (ze 400 000 přeházení).

| kontrola | běhů | nejvzácnější aspoň jako u f66r | interval 95 % | sloupec slov aspoň 8 z 15 |
| --- | --- | --- | --- | --- |
| náhodný list (slova, znaky, řádky) proti kolu | 300 | 13 (4,3 %) | 2,5 až 7,3 % | 17 (5,7 %) |
| skutečný sloupec slov v náhodném pořadí | 4000 | 13 (0,3 %) | 0,2 až 0,6 % | 48 (1,2 %) |
| skutečný sloupec slov v jiné abecedě | 3000 | 15 (0,5 %) | 0,3 až 0,8 % | 256 (8,5 %) |
| skutečný list proti čtvrtému prstenci v náhodném pořadí | 300 | 3 (1,0 %) | 0,3 až 2,9 % | 6 (2,0 %) |
| skutečný list proti kruhům jiných stránek | 23 | 1 (4,3 %) | 0,8 až 21,0 % | 4 (17,4 %) |

- **Odhad „asi 10 %“ nahrazuje první řádek: 4,3 % (2,5 až 7,3 %).** Jen tam se mění celý list, takže se započítá celé hledání.
- **Zasazenou shodu hledání najde od osmi slov z patnácti:**

| zasazeno slov z 15 | sedí pak na zasazeném místě, průměr | je nejvzácnější porovnání hledání | aspoň tak vzácné jako u f66r | medián podílu přeházení |
|---|---|---|---|---|
| 4 | 5,2 | 4 z 80 (5 %) | 2 z 80 (2 %) | 28,125 % |
| 6 | 6,8 | 27 z 80 (34 %) | 7 z 80 (9 %) | 1,953 % |
| 8 | 8,7 | 75 z 80 (94 %) | 49 z 80 (61 %) | 0,020 % |
| 10 | 10,4 | 80 z 80 (100 %) | 80 z 80 (100 %) | 0,000 % |

- **Při jednom čtení obou háčků** (oba `r`, nebo oba `s`) sedí 7 slov z 15 a vzácnost je 0,48 % a 0,77 %; s `r` a `s` jako jedním znakem na kole i na listu 8 z 15 a 0,23 %. Nejvzácnější porovnání náhodného listu má medián 0,49 %.
- **Míra dává slovu dvě šance:** jen začátky dají 4 z 15 (11,6 %), jen konce 4 z 15 (34,6 %).
- **Společný kus sloupce znaků a prstence má na prstenci 170, ne 172;** přesná shoda `s f c` je 14,1 %.
- **Chybu v kódu recenze nenašla** (indexy, směr, znaky psané číslem, `vo`, dvouglyfové položky); její hledání dá na skutečném listu stejná čísla.
- **Zkoušky mimo skript** (pořadí, skupiny, paprsky, pootočení) v 388 porovnáních nejsou, takže 4,3 % je dolní odhad pro celou noc.

Meze: jeden list a patnáct slov. Hledání mělo 388 porovnání. Nula mění jen pořadí slov. Kalibrace a dvě recenze jsou výš. Totéž číslo stojí v zápisu z různých běhů (pod 0,25 %, 0,026 %, 0,06 %, 0,0307 %); platí poslední, z kalibrace. Řádky „sloupec znaků proti čtvrtému prstenci 8 z 34 (0,8 %)“ a „3 slova ze 4 (4,0 %)“ jsou bez násobení počtem porovnání.

**Soubory:** `scripts/f66r_wheel_match.py`, `scripts/f66r_match_calibration.py`, `data/f66r_wheel_match_run.txt`, `data/f66r_match_calibration_run.txt`, `images/teorie/f66r_slova_proti_prstenci4.jpg`, `images/teorie/f57v_kolo_sloupec_slov.jpg`, FAKTA I70

### Co stojí ve sloupci znaků f66r a odkud z kola to je?

Co jsme s RemoteFox v noci na 8. 10. 2026 vyčetli ze sloupce 34 znaků na f66r a z toho, kde tytéž znaky stojí na kole. Většina je čtení skenů a počítání položek; kde je to rychlý počet mimo skript, je to řečeno.

**Výsledek:** **`169v` z řady jsou dva znaky, ne jeden. Sloupec znaků má `sh`, které je na kole jen v prstencích 1 a 3, a 169 a 172, které stojí v řadě (čtyřikrát každý) i ve třetím prstenci; odkud z kola sloupec bere, nejde rozhodnout.**

Opraveno po [recenzi](docs/pozorovani/spojeni_recenze.md) (nález 1): původní znění „bere ze značek prstenců s textem, ne z řady“ neplatí. Z 34 znaků sloupce stojí jako jednotlivý znak v řadě 28 (12 druhů z 16), mezi značkami třetího prstence 27 (10), ve čtvrtém prstenci 27 (10), mezi značkami prvního 23 (8). Proti řadě mluví `sh` a `s` (čtyři znaky sloupce), proti prstencům 1 a 3 `c`, dvakrát `t` a `p`. Sousední dvojice sloupce, které jsou sousedy i v řadě, jsou 2 z 33 (`f 169`, `c 172`; při přeházení sloupce 0,9; 22 %), u značek prvního a třetího prstence 2 a 2 (3,4 a 2,7). 169 ve třetím prstenci je čtení z téže noci, ne údaj přepisu; bez něj je 169 na kole jen v řadě. Počty jsou vlastní počet recenze, bez výpisu v repozitáři.

![Znak 169 se svým v ve čtyřech čtvrtinách řady, dva drobné znaky třetího prstence, znak ze sloupce f66r a znak 170](images/teorie/f57v_f66r_znak_169.jpg)

- **`169v` jsou dva znaky vedle sebe** (RemoteFox; přepis to tak píše od začátku, `@169;v`). V řadě stojí čtyřikrát a pokaždé stejně: čárka s patkou, na ní smyčka, zprava stříška `v`. Tři místa je ukazují odděleně: ve sloupci f66r stojí 169 bez `v`; ve třetím prstenci stojí oba díly v obráceném pořadí; `v` samo stojí na pátém místě řady a jako značka v prstencích 1, 3 a 4. Řada má pak 17 míst, ale 18 znaků.
- **Ve třetím prstenci na 173° až 179° nestojí `vo`, ale `v` a malá smyčka ze 169** (upozornění RemoteFox: „je tam 169v“). Smyčka je velká jako ta ze 169, ne jako běžné `o`. Proti řadě je to zrcadlově (stříška první) a bez patky. Stojí přímo pod `169v` třetí čtvrtiny řady (178° až 183°). V našem čtení kola (`scripts/f57v_reading.py`) a na obrázcích je to místo pořád vedené jako `vo`.
- **Kde číslované znaky stojí mimo řadu:**

| znak | kde ještě |
|---|---|
| 169 | třetí prstenec (se `v`), sloupec na f66r (bez `v`) |
| 172 | třetí prstenec, sloupec na f66r (dvakrát, jestli je 195 týž znak) |
| 170 | čtvrtý prstenec |
| 171 | čtvrtý prstenec |

- **Znak ze sloupce f66r, který přepis vede jako 169, má tečku a pod ní krátký oblouček,** tedy stavbu jako 170 (schůdek s tečkou), ne jako 169 z řady (patka se smyčkou). Otevřené; RemoteFox: „je to možné“.
- **Znak 195 ve sloupci (27. znak) je podle RemoteFox 172:** na skenu je to tatáž vidlička jako 23. znak, jen bledší.
- **`sh` jako samostatný znak je na kole jen dvakrát,** v prvním prstenci (55°) a ve třetím (199°); v řadě ani ve čtvrtém prstenci není. Ve sloupci f66r stojí dvakrát a obakrát u slova na `sal-` (`sals` má vedle sebe `s sh`, `saly` má `sh y`).
- **Oba číslované znaky stojí ve sloupci ve stejném motivu:** `f 169 x` a `f c 172 x`. Před nimi je soused z řady (známé), za oběma je `x`; `x` je ve sloupci třikrát. V řadě je `x` znak hned za `v`, a sloupec f66r nemá `v` ani jednou.
- **34 je dvakrát 17.** Prvních 17 znaků stojí po jednom u 17 řádků prvních tří odstavců (7 + 6 + 4), osmnáctý stojí sám v mezeře mezi odstavci a zbylých 16 je u 15 řádků. S řadou se ale poloviny sloupce neshodnou: při nejlepším posunu první polovina sedí na `f`, 169 a `y` (tři místa; při přeházení tolik nebo víc ve 46 %).
- **Stavba „slovo a dva až tři samostatné znaky“ je na listu i na kole:** v prstencích 1 a 3 stojí značky před slovem (`o d` `okeeod`), na listu vedle slova pod sebou a každý znak má svůj řádek textu. Skupiny znaků u slov sloupce: `rary` `y o`, `sals` `s sh`, `qor` `y d o`, `dary` `f 169`, `ykeol` `x air d`, `saly` `sh y`, `salf` `f f`, `fary` `y o`, `qotesy` `d s f`, `ykaly` `c 172`, `doly` `x t`, `saiin` `o 195 l`, `qokal` `r t`, `qolsa` `o x p`, `raral` `d`. Obě slova na `-ary` s `r` a `f` vpředu mají tutéž dvojici `y o`.
- **`saly` ve sloupci je totéž, co kolo píše na začátku prvního prstence rozepsaně** (`sa l y`, mezery 7, 17 a 20 bodů); na listu jsou ta čtyři písmena psaná těsně jako slovo. Jako samostatné slovo stojí `saly` v knize čtyřikrát (f66r, f73v.22, f80v.7, f116r.3) a na f88r.18 stojí `salsaly`, druhé a šesté slovo sloupce za sebou.

Rychlé počty, které tu stály bez výpisu, jsou přepočítané skripty:

- **Řádky nejsou varianty jedné věty** a **stejný počet slov v řádku dělá šířka řádku:** [zápis](#jsou-radky-f66r-varianty-jedne-vety-a-proc-maji-stejny-pocet-slov) (I78). Směr rychlých počtů se potvrdil; f66r v tom mezi stránkami nevybočuje.
- **Znak a jeho řádek:** [zápis](#co-dela-znak-pred-radkem-s-textem-radku-na-f66r-a-f49v) (I72). Slova v řádku pod znakem jím začínají 25krát proti 15,6 při rozdání (3,4 %, ne 0,2 % jako v rychlém počtu); na f49v je tam opak.
- **Dosazení:** [zápis](#co-rikaji-sloupce-f66r-o-sobe-navzajem-bez-radku-textu) (I77). Rychlý počet („existující slovo vznikne jen tam, kde je to slovo samo“) nebyl přesný: `orary` je v knize třikrát, `osaiin` sedmkrát; proti rozdání skupin znaků to ale nevybočuje (19 tvarů proti 17,1).

Fyzicky (z hlaviček přepisu): f57 a f66 jsou vnější arch složky H; f49, kde je třetí sloupec znaků, je s f56 vnější arch složky G, která leží hned před ní; f49v i f57v jsou rub prvního listu své složky.

Meze: čtení tvarů je z výřezů skenu a u 169 na listu a u smyčky ve třetím prstenci jde o znaky velké pár bodů.

**Soubory:** `images/teorie/f57v_f66r_znak_169.jpg` (`scripts/f66r_wheel_match.py`), `images/teorie/f66r_sken_s_prepisem.jpg`, `data/f66r_sloupce.tsv`, FAKTA I71

### Liší se čtvrtiny kola, a jdou nápisy středu se čtvrtinami, které spojují?

Hypotéza 8 RemoteFox ze [stránky analýzy](remotefox_analyza_kola.md#hypotheses-to-verify): „zkusit podrtit nějakou statistikou ty slova v grafu přechodů uprostřed nebo celkově ty kvadranty ideálně.“ Čtvrtina je jedno opakování řady; každá položka prstenců 1, 3 a 4 patří do čtvrtiny, ve které má střed. Sedm rysů položek proti čtvrtinám (nula: položky každého prstence rozdané znovu mezi jeho místa), a osm nápisů středu, jak je RemoteFox čte v přechodovém grafu.

**Výsledek:** **slabé: čtvrtiny se v ničem neliší víc, než unese sedm zkoušených rysů, a nápisy středu se slovům svých čtvrtin nepodobají víc než slovům cizích. Bez kontroly se známou odpovědí; na 55 slovech a osmi nápisech by slabší pravidlo vidět nebylo.**

| prstenec | čtvrtina | slova | značky |
|---|---|---|---|
| 1 | 1 | `sa` `soeos` `okees` `soefchees` `sos` `okey` `defo` | `v` `l` `y` `vs` `ar` `o` `d` `l` `g` `f` `o` |
| 1 | 2 | `rkedam` `ofol` `sar` `ddal` `yty` `daiir` `otey` `dshdy` | `sh` `s` `y` |
| 1 | 3 | `dkals` `oty` `pchchy` `opaiin` `dal` `karody` `okeey` `daram` | `a` `r` `v` `r` |
| 1 | 4 | `qokar` `okal` `okal` `shkeal` `dydas` `sher` `saiin` | `d` `o` `l` `o` `k` |
| 3 | 1 | `daiin` `otey` `ofchey` `shes` `okeeod` `lkeeol` | `o` `d` `l` `o` |
| 3 | 2 | `dkedar` `aros` `chedaiin` | `yf` `s` `y` `k` |
| 3 | 3 | `eeety` `deeodal` `tchor` `kedar` | `x` `vo` `sh` |
| 3 | 4 | `dal` `daiin` `aiin` `otal` `daro` | `172` `v` |
| 4 | 1 | `aiin` | `v` `l` `r` `m` `d` `170` `c` `f` `s` `y` `l` |
| 4 | 2 | `ar` | `k` `x` `l` `r` `171` `o` `r` `a` `t` `l` |
| 4 | 3 | `dar` `teodar` `otodal` | `s` `d` `y` |
| 4 | 4 | `sheky` `oteeody` | `o` `x` `s` `l` |

| rys | položek | nerovnost tabulky | při novém rozdání v průměru | stejně nebo víc | nejvíc vybočuje |
|---|---|---|---|---|---|
| slovo, nebo značka | 119 | 5,2 | 3,0 | 15,6 % | `značka` ve 1. čtvrtině: 26 z 64 (čekáno 21,5) |
| první glyf slova | 55 | 48,5 | 40,8 | 8,4 % | `s` ve 1. čtvrtině: 4 z 6 (čekáno 1,5) |
| poslední glyf slova | 55 | 28,5 | 26,7 | 34,8 % | `s` ve 1. čtvrtině: 5 z 8 (čekáno 2,0) |
| začátek slova | 55 | 15,3 | 15,7 | 48,8 % | `s` ve 1. čtvrtině: 4 z 6 (čekáno 1,5) |
| koncovka slova | 55 | 50,8 | 38,1 | 3,7 % | `-` ve 1. čtvrtině: 8 z 12 (čekáno 3,1) |
| délka slova | 55 | 3,0 | 6,7 | 84,4 % | `4 až 5` ve 4. čtvrtině: 10 z 31 (čekáno 7,9) |
| který znak je značka | 64 | 66,1 | 70,8 | 73,1 % | `o` ve 4. čtvrtině: 3 z 8 (čekáno 1,4) |

- **Vybočuje jen první čtvrtina:** slova bez koncovky (8 z 12) a slova na `s` (začíná 4 ze 6, končí 5 z 8): `soeos`, `okees`, `soefchees`, `sos`, `shes`. Koncovka vyjde ve 3,7 %, po vynásobení sedmi rysy 26 %. Potvrzuje to rychlý počet ze 6. 10. (22 až 32 %).
- **Protější nápisy psané po kruhu jsou si ze tří možných spárování nejpodobnější** (`otodaram` s `olkeedal`, `oparairdly` s `otardaly`; 0,75 proti 0,68 a 0,57), u nápisů po paprsku je protější spárování prostřední. Tři možnosti, takže to neříká skoro nic.
- **Svým čtvrtinám je podobnější 3 nápisů z 8** (86 %).

| nápis | spojuje čtvrtiny | podoba se slovy těch dvou čtvrtin | podoba se slovy zbylých dvou |
|---|---|---|---|
| `otodaram` | 1 a 2 | 0,31 | 0,50 |
| `oparairdly` | 2 a 3 | 0,30 | 0,25 |
| `olkeedal` | 3 a 4 | 0,50 | 0,56 |
| `otardaly` | 4 a 1 | 0,44 | 0,50 |
| `arkaldy` | 1 a 3 | 0,36 | 0,36 |
| `aralarar` | 2 a 4 | 0,25 | 0,25 |
| `okeely` | 3 a 1 | 0,75 | 0,54 |
| `ocfhorokear` | 4 a 2 | 0,39 | 0,33 |

Meze: 55 slov, 64 značek a osm nápisů na jednom listu; které čtvrtiny nápis spojuje, je čtení RemoteFox, ne měření. Bez recenze.

**Soubory:** `scripts/f57v_quarter_words.py`, `data/f57v_quarter_words_run.txt`, FAKTA I73

## Pokusy o textu vedle značek

Jestli značka něco říká o řádku nebo o slově, u kterého stojí.

### Říká sloupec znaků na f49v něco o svých řádcích? (T5)
Na f49v stojí před každým z 26 řádků jeden znak. Tři měření: jestli jsou si řádky pod stejným znakem podobnější než řádky pod různými (jádra, profil koncovek, první slovo; proti značkám zamíchaným mezi řádky, se zasazeným vlivem jako kontrolou síly); jestli je sloupec písmeno ze začátku řádku napsané stranou (jak často řádky začínají na `y`, `d`, `s` proti 88 stránkám téže ruky); a jestli řádky pod stejným znakem nebo na stejném místě cyklu sdílejí skupinu znaků (hledání nejlepší skupiny opakované na 5 000 zamícháních).

**Výsledek:** **o obsahu řádku nic měřitelného; řada sama je pevná.** Profil koncovek pod stejným znakem 0,537 proti 0,463 (p 0,07), jádra p 0,25, první slovo p 0,62; test by s jistotou viděl jen vliv na polovinu slov řádku. Nejlepší společná skupina znaků (`oke` ve 4 z 5 řádků pod `y`) vyjde při zamíchaných značkách stejně silná v 600 z 5 000 případů. Řádky f49v začínají na `y`, `d` nebo `s` jen ve 12 % (medián stránek ruky 38 %, stejně nebo níž 5 z 88), přísnější míra rozdíl neukazuje (46 % proti 47 %). Nový popis: se sloučením `f` = `p` a `@192;` = `r` je sloupec řada `p o r y e ɔ` třikrát přesně, a arabské číslice 1 až 5 stojí u druhého až šestého znaku, tedy značka `p` a pět očíslovaných znaků. Na f76r nic, f66r nešlo spárovat. [Srovnání s kruhem](#je-sloupec-na-f49v-taz-rada-jako-kruh-na-f57v-a-sloupec-na-f66r) na f57v má vysokou prioritu.

*Obrázek sloupce u všech 26 řádků, každý výřez s číslem řádku a přepisem, je u zápisu [Sloupce písmen na okraji stránek](#sloupce-pismen-na-okraji-stranek).*

**Soubory:** `scripts/column_f49v.py`, `scripts/margin_key.py`, `scripts/todo_mechanism.py`, `data/column_f49v_run.txt`, `data/margin_key_run.txt`, `data/todo_mechanism_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (T5), `docs/pozorovani/cisla.md`, FAKTA E18

### Je f57v nákres kotouče, na kterém se proti značce čte slovo?
Druhý prstenec f57v nese řadu sedmnácti značek čtyřikrát dokola a v ostatních prstencích stojí jednotlivé znaky po dvou před slovem. Na skenu změřen střed, poloměry osmi kružnic a úhel začátku a konce každého slova a znaku všech čtyř prstenců. Zkoušeno: stojí značka řady proti začátku slova v sousedním prstenci častěji než při libovolném pootočení; nesou čtyři čtvrtiny proti téže značce stejná slova; jsou značky vynesené na dílky; začíná a končí slovo za značkami těmi značkami.

**Výsledek:** **neplatí jako tabulka čtená po paprsku; obstojí jako výčet značek s textem.** Podíl jednotlivých znaků je výjimečný: 32 % kusů v prvním prstenci, 35 % ve třetím, 79 % ve čtvrtém; jiné kruhové texty mají medián 3 % a nejvíc 17 %. Znaky jsou na skenu opravdu oddělené (mezery 1,8° a 3,6°, uvnitř slov do 0,6°). Prstence ale zarovnané nejsou: stejně dobrých pootočení je 43, 57 a 99 %. Stejné slovo proti téže značce ve dvou čtvrtinách 0krát ze 102 dvojic. Rozteč značek kolísá od 2,5° do 8,0° a sleduje šířku znaku; dělicí čárky, vpichy ani ukazatel nejsou. Slovo začíná první a končí poslední značkou u 1 položky z 15 (při zamíchání stejně nebo víc 30 %). Osm kružnic má jeden střed s přesností na tři body.

*Obrázek stránky a nákres s přepisem jsou v oddílu [f57v: kolo](remotefox_analyza_kola.md#second-ring-the-row-of-seventeen).*

**Soubory:** `scripts/ring_strips.py`, `scripts/f57v_drawing.py`, `data/f57v_prstence.tsv`, `data/f57v_polozky.tsv`, `docs/pozorovani/f57v_kotouc.md`, `docs/pozorovani/rada_znacek.md`, `images/cisla/f57v_pasy.jpg`, `images/cisla/f57v_prepis.svg`, FAKTA I23, I24

### Je f66r slovník? (znak ↔ slovo)
Otázka RemoteFox. Vlevo od textu f66r stojí sloupec 15 slov a sloupec 34 jednotlivých znaků. Zkoušeno, jestli slovo končí nebo začíná znakem, u kterého stojí (nebo znakem pod ním), jestli jsou si podobná slova u stejné dvojice znaků a jestli slovo stojí v řádku textu ve své výšce; proti týmž slovům rozdaným znovu mezi svá místa. Polohy slov vůči znakům přeměřeny na skenu.

**Výsledek:** **slabé.** Glosa k textu to není (0 z 15 slov stojí v řádku vedle sebe, na stránce jsou 2 z 15) a slovník „jeden znak = jedno slovo“ taky ne (tentýž znak stojí u různých slov). Slovo končí znakem u sebe 4krát z 15 (při novém rozdání 1,66; stejně nebo víc 3,3 %), tím nebo znakem pod ním 5krát (2,19; 2,0 %); začíná jím 1krát (1,74). Je to osm měr na patnácti slovech. Polohy potvrzeny: 12 slov sedí jednoznačně, 3 na hraně, a při posunu hraničních slov zůstává 4 z 15. Nejbližší čtení je tabulka příkladů ke značkám.

![Sloupec slov a sloupec znaků vlevo od textu f66r](images/cisla/f66r_sloupec.jpg)

**Soubory:** `scripts/glossary_f66r.py`, `data/glossary_f66r_run.txt`, `data/f66r_sloupce.tsv`, `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/skeny_dluhy.md` (oddíl B3), FAKTA I25

### Co říkají položky „značky a slovo“ na f57v?
Otázka RemoteFox: „ten text ti nic neříká?“. V prstencích f57v stojí jednotlivé znaky po dvou a třech a za nimi slovo (`[o][d] soefchees`, `[s][y] daiir`, `[a][r] opaiin`, `[o][k] sher`). Domněnka z hlavní relace: dvě značky jsou souřadnice slova, tedy políčko tabulky 17 × 17. Agent nad položkami přemýšlel se vším, co víme o stavbě slova, a každý nápad zkoušel na všech položkách (20 podle skenu, 15 podle přepisu) proti dvěma kontrolám: značky rozdané znovu mezi položky a slova nahrazená náhodnými slovy rukopisu stejné délky. Sloupce na f66r, které mají stejný tvar, sloužily jako nezávislá zkouška. Zkoušeno 32 pravidel, přes sto porovnání.

**Výsledek:** **slovo za značkami ze značek složené není a značky ho viditelně neurčují. Čtení „souřadnice v tabulce“ ani „klíč značka → hodnota“ položky nepodporují.** Vyloučené jsou jen vztahy viditelné na znacích; nastavení, které slovo změní k nepoznání, z dvaceti položek poznat nejde.

- **Padlo:** slovo začíná první nebo končí poslední značkou, nebo značky obsahuje (2 z 20, stejně jako kontrola); značky a slovo dají dohromady známé slovo (2 z 20, kontrola 1,55 až 1,83); stejná značka na stejném místě dá stejný okraj slova, tedy test souřadnic (0 z 18 dvojic, kontrola 2,16).
- **Značky stojí před dlouhými slovy:** 4,85 znaku proti 3,73 u ostatních slov prvního a třetího prstence (náhodou 0,10 %). V běžném textu i v kruzích jiných stránek je to obráceně. Jediné číslo, které unese vydělení počtem zkoušených pravidel.
- **Skupina značek končí stejným znakem jako slovo před ní** (`defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`): na f57v 3 ze 14, s f66r dohromady 7 z 29 (náhodou 0,32 %; se sadou podle skenu 7 z 34, 1,8 %). Běžný volný znak v textu se konci předchozího slova naopak vyhýbá (5,2 % proti 13,1 %). Slabé: stojí na sedmi položkách a pravidlo vzniklo po prohlédnutí položek.
- **Značky nejsou obyčejné volné znaky rukopisu:** běžný volný znak dá se slovem za sebou známé slovo v 58 % případů, na f57v ve 3 z 20.
- **Zásoba značek u slov:** 75 % je z řady sedmnácti a z nich 83 % z jejích prvních sedmi míst (`o l d r v x k`); vzácné znaky řady u slov nestojí nikdy.
- **Čtvrtý prstenec** není řada čtená s krokem a s ostatními prstenci nesouvisí.

Co by pomohlo: na skenu rozhodnout, jestli `defo [f][o]` (mezera 0,3°) není slovo `fo`, a nejisté mezery, které rozhodují, jestli je položek 15, nebo 20. Recenze neproběhla.

**Soubory:** `scripts/f57v_items.py`, `data/f57v_items_run.txt`, [dokument](docs/pozorovani/f57v_polozky_cteni.md), FAKTA I31

### Jsou dvojice značek záměna, a jsou to znaky ze začátků slov?

Otázka RemoteFox (6. 10. 2026): „Ty dvojice písmen nejsou náhodou podezřelé k nějaké substituci, nebo co nám říkají? Jsou to ta písmena používaná jen na začátcích?“ Obrázek se zvýrazněnými skupinami je v oddílu [Skupiny značek mezi slovy](remotefox_analyza_kola.md#rings-1-and-3-rewrite-rules).

**Výsledek:** **nejsou to jen znaky ze začátků slov a jako záměna jednoho znaku na okraji slova nevycházejí.**

Kde znaky značek stojí ve slovech běžného textu (podíl výskytů znaku; text, jak je psán, a v závorce rozsah přes ostatní čtyři podoby):

| znak | kolikrát | na začátku slova | na konci slova | kde ve dvojicích |
|---|---|---|---|---|
| `o` | 22 337 | 31 % (33 až 39) | 5 % | první v `o d`, `o k`; druhý ve `f o`, `l o` |
| `d` | 11 861 | 27 % (26 až 38) | 4 % (5 až 10) | druhý v `o d`; první v `d o l` |
| `f` | 353 | 30 % (28 až 44) | 5 % | první ve `f o` |
| `s` | 2 257 | 39 % (33 až 39) | 36 % | první v `s y` |
| `a` | 12 854 | 14 % (14 až 27) | 0 % | první v `a r` |
| `l` | 9 477 | 13 % (2 až 13) | 56 % (56 až 77) | první v `l g`, `l o`; poslední v `d o l` |
| `y` | 16 106 | 9 % | 87 % (88 až 90) | druhý v `s y` |
| `r` | 6 543 | 5 % (1 až 5) | 77 % (77 až 87) | druhý v `a r`, `v r` |
| `g` | 121 | 2 % | 84 % | druhý v `l g`; po očištění textu z něj zmizí |
| `k` | 9 191 | 13 % (13 až 27) | 1 % | druhý v `o k` |
| `v` | 1 | | | první ve `v r`; text ho nepoužívá |

Totéž po dvojicích (kde ve slovech běžného textu stojí první a kde druhý znak):

| dvojice | první znak | druhý znak |
|---|---|---|
| `s y` | začátek (39 % výskytů) | konec (87 %) |
| `d o l` | začátek | konec (`l` 56 až 77 %) |
| `a r` | vnitřek slova | konec (77 %) |
| `v r` | text ho nepoužívá | konec |
| `l g` | konec | konec (84 %) |
| `o d` | začátek | spíš začátek |
| `f o` | začátek | začátek |
| `o k` | začátek | vnitřek |

- **Nejsou to jen znaky ze začátků.** Druhý znak dvojice je znak konce slova u pěti dvojic z osmi (`g`, `y`, `r`, `r`, `l`); první znak je častěji znak začátku (`o`, `f`, `s`, `d`), ale ne vždy (`l`, `a`, `v`). Čtení „první znak je začátek slova, druhý jeho konec“ sedí čistě na `s y`, na `d o l` a napůl na `a r` a `v r`; `f o` jsou dva začátky a `l g` dva konce.
- **Dvě dvojice jsou samy běžná krátká slova:** `ar` stojí v textu 331krát (po řezech 528 až 815krát), `ol` z trojice `d o l` 531krát (946 až 1 760krát). Ostatní jako slova skoro nestojí (`sy` 35, `lo` 20, `do` 14, `od` 7, `ok` 7, `lg` 1, `fo` 0).
- **Jako záměna „piš druhý místo prvního“ na okraji slova nevycházejí.** Počítal se podíl druhů slov, které mají dvojče lišící se jen tou záměnou na začátku nebo na konci, proti témuž podílu u všech uspořádaných dvojic běžných znaků. Na začátku slova je nejvýš `l` → `o` (19. až 32. z 323 až 513 dvojic ve čtyřech podobách z pěti; 43 % druhů na `l-` má dvojče na `o-`), ostatní dvojice jsou uprostřed pořadí. Na konci je nejvýš `s` → `y` (8. až 15. z 190 až 324 dvojic; 40 až 47 % druhů na `-s` má dvojče na `-y`) a `o` ↔ `d` (14. až 38.). Všechno tři je vysoko, ale `o-` je nejběžnější začátek a `-y` nejběžnější konec vůbec, takže dvojče s nimi má skoro cokoli.
- **Meze.** Zkouší jen záměnu jednoho znaku na okraji slova. Pravidlo, které mění kus slova (`qo-` → `y-`), nevidí, a pravidlo platné jen v některém stavu taky ne. `g`, `v`, `x` jsou v textu tak vzácné, že o nich test neříká nic. Bez zasazené kontroly a bez recenze (I37).

**Soubory:** `scripts/f57v_mark_pairs.py`, `data/f57v_mark_pairs_run.txt`, `images/znacky/f57v_dvojice.jpg`, FAKTA I37

### Poslední značka a první znak slova za ní k sobě patří

Otázka RemoteFox (6. 10. 2026) k tomu, jak by pomůcka dělala šev: „Vidíme někde na tom kole něco takového? Nejsou náhodou ty páry písmen návod na tohle?“

**Výsledek:** **poslední značka skupiny a první znak slova za ní k sobě patří: platí, ale nesou to čtyři položky ze třinácti a míra nerozliší, jestli je značka konec předchozího slova, nebo první znak téhož slova napsaný zvlášť.** Proti švu textu +0,49 až +0,87 bitu, proti sousedství znaků uvnitř slova +0,41 až +0,84; přeházení v obou případech pod 1 %. Bez položek `k eeety`, `s aiin`, `f o rkedam`, `l o lkeeol` zbývá +0,18 až −0,12 (2,6 až 9 %).

**Co se zkouší.** V běžném textu se začátek slova řídí posledním znakem slova před ním (šev). Jestli jsou značky na kole nastavení pomůcky, má se slovo za značkou chovat, jako by před ním stálo slovo, které tou značkou končí.

**Jak se to počítá, na jednom příkladu.** Na kole stojí `f o rkedam`: značky `f` a `o`, za nimi slovo `rkedam`. Vezmu poslední značku, `o`, a první znak slova, `r`. V běžném textu najdu všechna slova končící na `-o` a podívám se, čím začíná slovo za nimi. Na `r-` začíná 4,6krát častěji, než slova na `r-` začínají obvykle. Položka na kole tedy dělá totéž co text: po `o` přichází `r-`.

Totéž pro každou položku (číslo nad 1 znamená „po směru švu“, pod 1 „proti“):

| položka na kole | poslední značka → začátek slova | kolikrát častěji než obvykle to tak je v textu |
|---|---|---|
| `f o rkedam` | `o` → `r-` | 4,6× |
| `l o lkeeol` | `o` → `l-` | 3,4× |
| `s aiin` | `s` → `a-` | 5,0× |
| `k eeety` | `k` → `e-` | 8,5× (3 případy ze 129, všechny přes nejistou mezeru; přes jisté mezery žádný ze 78) |
| `o k sher` | `k` → `sh-` | 2,0× (`ch-` a `sh-` dohromady) |
| `d o l shkeal` | `l` → `sh-` | 1,3× (`ch-` a `sh-` dohromady) |
| `a r opaiin`, `v r okeey` | `r` → `o-` | 1,2× |
| `y soeos` | `y` → `s-` | 1,4× |
| `s y daiir` | `y` → `d-` | 1,1× |
| `o d soefchees` | `d` → `s-` | 0,95× |
| `o d okeeod` | `d` → `o-` | 0,86× |
| `s y chedaiin` | `y` → `ch-` | 0,68× |

Deset položek ze třinácti jde po směru švu. Čtyři další položky spočítat nejdou, protože znaky `v`, `g`, `x`, `@172` text na konci slova skoro nemá.

**Je to náhoda?** Stejných třináct slov rozdám za skupiny značek náhodně, pět tisíckrát, a dívám se, jak často vyjde shoda aspoň tak dobrá jako ta skutečná. K tomu tři jiná čtení týchž položek pro srovnání. Čísla jsou rozsah přes pět podob textu.

| co beru jako nastavení | položek | v průměru kolikrát častěji než obvykle | náhodné rozdání vyjde stejně dobře nebo líp |
|---|---|---|---|
| **poslední značku skupiny** | 13 | 1,4× až 1,8× | v 0 až 1 % případů |
| první značku skupiny | 8 | 0,6× až 0,75×, tedy proti švu | v 74 až 88 % |
| žádnou značku, jen poslední znak slova, které stojí před skupinou | 16 | 1,0× až 1,2× | ve 2 až 12 % |
| poslední značku, a jen položky, kde se liší od konce slova před skupinou | 8 až 10 | 1,35× až 1,8× | v 0 až 5 % |

Jak to číst: první řádek je to, co se zkouší, a vychází. Druhý říká, že první značka dvojice tu roli nehraje. Třetí je kontrola, jestli nejde o obyčejný šev mezi slovem před značkami a slovem za nimi, který by značky jen přeskočil: nejde. Čtvrtý to potvrzuje z druhé strany: vychází to i tam, kde značka říká něco jiného než konec slova před ní.

- **Značku je k tomu potřeba.** Kdyby šlo o obyčejný šev, který běží přes značky, vyšlo by to stejně s koncem slova před skupinou. Vychází to slabě (+0,01 až +0,21; přeházení 2,4 až 12,5 %). A vyjde to i u položek, kde se značka od konce toho slova liší.
- **První značka dvojice stav není.** Co dělá, z toho vidět není.
- **Odštípnutý první znak slova to být může** ([osmá recenze](docs/pozorovani/recenze_2026-10-06_e.md)). Počítání švu jen po slovech o třech a víc znacích to nevylučuje, říká jen něco o textu, ne o položkách. Tytéž položky vyjdou stejně dobře proti sousedství znaků uvnitř slov běžného textu: +0,80 / +0,77 / +0,41 / +0,59 / +0,45 bitu v pěti podobách (přeházení nejvýš 0,02 %). A `saiin` je běžné slovo (122krát), `olkeeol` stojí v textu dvakrát.
- **Nesou to čtyři položky jednoho druhu.** Ze součtu 11,01 dělají `k` → `e-`, `s` → `a-`, `o` → `r-`, `o` → `l-` 9,35; jsou to ty, kde slovo za značkou začíná znakem, kterým slova běžně nezačínají. Vynechání kterékoli jedné položky výsledek nezmění (+0,66 až +0,97; nejvýš 0,15 %), vynechání všech čtyř ano. Jen přes jisté mezery textu vychází +0,65 (0,06 %).
- **Sedí to se zásobou značek.** Nejčastější jednotlivé znaky v prstencích 1, 3 a 4 jsou `o` (8), `l` (8), `s` (6), `y` (5), `d` (5), `r` (5); `l`, `s`, `y`, `r` jsou znaky konce slova, `o` a `d` znaky začátku (I37). `q`, `ch` a `sh`, tedy typické začátky, jako jednotlivý znak nestojí nikdy.
- **Co z toho plyne.** Značka a začátek slova za ní jsou svázané tak, jak jsou v textu svázané sousední znaky. S teorií kola se to dá číst jako nastavení („po tomhle nastavení piš slovo takhle“), bez ní jako slovo, jehož první znak je napsaný zvlášť. Na listu, kde jsou mezery u značek třikrát až šestkrát širší než uvnitř slov, je odstup úmysl (námitka RemoteFox níž); co ten odstup znamená, tohle měření neříká. S výsledkem I36 se to nepere.
- **Dvě čtení téhož čísla** (z rozhovoru 6. 10. 2026 večer). Největší díl shody dělají položky `f o rkedam` a `l o lkeeol`: po `o` začíná slovo na `r-` nebo `l-`. V textu je to tak proto, že `ol` a `or` bývají rozdělené mezerou: z 27 slov na `-lo` jich 9 stojí před slovem na `l`, `r` nebo `m` (`alo laiin`, `okalo l`) a 8 na konci řádku; u `-ro` 9 a 8 z 20 (rychlý počet mimo skripty). Položka `l o lkeeol` se pak dá číst i jako `l` a `olkeeol` (slovo, které rukopis zná), tedy „značka je první znak slova napsaný zvlášť“, ne „značka je nastavení“. Námitka RemoteFox: tak se dá dívat na běžný text, ale ne na list kreslený kružítkem, kde jsou dva celé prstence jen z jednotlivých znaků; tam je odstup úmysl. Sedí k ní změřené mezery (1,8° až 3,6° u značek, do 0,6° uvnitř slov; I23). Obrácené čtení, které z toho plyne: volné `o` před slovem na `l-` v běžném textu nemusí být přeřeknutá mezera, ale tatáž značka jako na kole, v textu jen hůř vidět. Rozhodlo by změřit na skenech, jak daleko od slova takové volné znaky v textu stojí proti běžné mezeře.
- **Proč `lkeeol` a ne `lkeelo`** (otázka RemoteFox). Konec slova v tomhle písmu snese `o` jen před souhláskou: `-ol` 2 738krát proti `-lo` 27krát, `-od` 181 proti `-do` 12, `-or` 1 676 proti `-ro` 20 (odstavcový text, rychlý počet mimo skripty). Pravidlo „na konec dej obě značky“ je tedy u `o d` → `od` i `l o` → `ol` totéž; pořadí určuje písmo, ne značky.
- **Meze.** Třináct položek na jedné stránce; jedno čtení řečené před počítáním a tři kontrolní; přeházení mění jen to, které slovo stojí za kterou skupinou. Prošlo [osmou recenzí](docs/pozorovani/recenze_2026-10-06_e.md), která číslo potvrdila a výklad zúžila (I38).

**Soubory:** `scripts/f57v_marks_seam.py`, `data/f57v_marks_seam_run.txt`, FAKTA I38

### Je skupina značek se slovem příklad pravidla švu, a jak se skupina čte?

Zadání RemoteFox (10. 10. 2026): tabulka švu je daná a kolo je šifrovací pomůcka; napasovat tabulku na kolo. A ke skupinám značek: „Možná je něco z toho před? Možná naopak? Možná je pár výčet znaků, co ve skutečnosti říkají, že se s nima nic nedělá? Co když už to tam je, jen to neumíme přečíst.“ Navazuje na [I38](#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri), kde se měřil jen první znak slova za značkou. Tady se slovo za skupinou rozloží na začátek a zbytek a hledá se v textu, jaký začátek má slovo po daném konci před daným prvním znakem zbytku. Třináct čtení skupiny (A až M v docstringu skriptu), osmnáct skupin prstenců 1 a 3. K tomu čtení A pro každé slovo prstenců 1, 3 a 4 (konec z položky před ním, o dvě před ním a za ním), pro list f66r (znak před řádkem a první slovo řádku), a opačný směr: nejsilnější pravidla textu a místa kola, kde stojí slovo v téže poloze. Bucket korpus, ruce 1, 2 a 3 dohromady a ruka 1.

**Výsledek:** **slabé (pohled bez nuly), ale souhlasné: poslední značka skupiny čtená jako konec předchozího slova dává slovu za skupinou ten začátek, který text po takovém konci píše nejčastěji, u 12 skupin ze 14 (ruka 1: 11 ze 13). V prvním prstenci to platí po značce 8krát z 8 a po slově 8krát z 19. Čtení „první značka“, „značky patří ke slovu před sebou“, „rám slova“ a „výčet znaků, po kterých se nic nepřidává“ nesedí.**

| čtení | ruce 1, 2 a 3 | ruka 1 |
|---|---|---|
| A: poslední značka je konec, slovo za skupinou má nejčastější začátek | 12 ze 14 | 11 ze 13 |
| B: totéž s první značkou | 4 z 9 | 4 z 9 |
| C: značky nic neznamenají, rozhoduje konec slova před skupinou | 12 z 18 | 9 z 18 |
| D: dvojice je sama šev, první značka konec a druhá začátek | 5 ze 7 (`o d` 2,4krát, `s y` 1,9krát, `o k` 2,0krát) | 3 ze 4 |
| E: totéž obráceně | 3 z 5 (`o` → `l` 3,0krát, `r` → `a` 3,1krát, `o` → `p` 2,0krát) | 4 z 5 |
| F a G: dvojice stojí u sebe uvnitř slov, v pořadí a obráceně | 2 z 5 a 5 z 9 | 4 ze 7 a 7 z 10 |
| H: slovo před skupinou končí, první značka začíná další | 1 z 5 | 1 z 5 |
| I: poslední značka končí, první znak slova za ní začíná | 5 ze 7 | 6 z 8 |
| J a K: značky jsou rám slova za sebou, slova před sebou | 1 z 12 (`o d` `okeeod`) a 0 z 12 | stejně |
| L: první a poslední značka jsou běžný rám slov textu | 1 ze 4 | 2 ze 4 |
| M: po poslední značce slovo začátek nedostane | nejde říct: podíl slov bez začátku je po těch znacích 0,7 až 1,3 obvyklého | stejně |

- **Čtení A po prstencích** (ruce 1, 2 a 3; konec z položky před slovem): první prstenec po značce 8 z 8, po slově 8 z 19; třetí po značce 4 ze 6, po slově 6 z 9; čtvrtý 1 ze 2 a 2 ze 4. Konec z položky o dvě před slovem: první prstenec 5 z 12 a 3 z 12, třetí 1 ze 4 a 8 z 12. Konec z položky za slovem (proti směru hodin): první 1 ze 6 a 7 z 19, třetí 3 ze 6 a 5 z 9.
- **f66r:** znak před řádkem jako konec a první slovo řádku: 8 z 21 (ruka 1: 4 ze 17).
- **Od textu ke kolu:** 35 pravidel s aspoň sto dvojicemi a začátkem aspoň v 55 % z nich; 14 má na prstencích 1, 3 a 4 místo, dohromady 27 míst, z nich 22 nese začátek pravidla; u 10 pravidel ho nesou všechna jejich místa. Místo nemá 21 pravidel (hlavně slova na `ch` po `-n`, `-r`, `-s`, `-o`, slova s jádrem na `l` a `r` po `-n`, `-r`, `-l`, a `qo`).
- **Které skupiny u A nesedí:** `o d` `okeeod` (po `-d` před `k`: `qo` 44 %, `o` 30 %) a `sh` `kedar`. Čtyři skupiny mají v textu míň než pět dvojic a nepočítají se (`o d` `soefchees`, `sh` `ofol`, `k` `eeety`, `x` `deeodal`).

Co z toho plyne pro teorii: prstence 1 a 3 jdou číst jako seznam zápisů „konec toho, co už stojí“ a „další slovo v podobě, jakou po tom konci dostane“; začátek slova je pak lepidlo mezi dvěma slovy. Šest dvojic značek je samo dvojicí ze švu, ale pořadí na kole není pořadí ve švu (tři v pořadí, tři obráceně); v každé je jeden znak z `o`, `y`, `a` a jeden z ostatních. To poslední je výklad, ne měření.

Meze: osmnáct skupin a žádná nula ani zasazená kontrola, takže síla závěru je „slabé“; nejčastější začátek „nic“ sedí snadno (u slov na `ch` má „nic“ přes 90 % po jakémkoli konci), nesnadné jsou jen případy s `o` a `d` (šest skupin, pět sedí); kolo je naše čtení (`vs`, `ar`, `yf`, `vo` jako značky; `saly`, `dydas`, `saiin` jako slova) a prstence jsou ve skriptu opsané ze stránky analýzy kola, ne čtené z `f57v_reading.joined`; volné tvary sloučené i na kole. Předtím jsem zkusila 5 794 čtení „znak proti znaku“ (krok po prstenci a každé dva prstence proti sobě při každém natočení po půl stupni) a žádné tabulku nevyrobilo; bralo ale z položky jen první znak, takže `ch` uvnitř slov kola nenabízelo (upozornění RemoteFox), a výsledkem to není. Bez recenze.

**Soubory:** `scripts/f57v_mark_readings.py`, `data/f57v_mark_readings_run.txt`, tabulka švu `scripts/seam_table_figure.py`, `data/seam_table_figure_run.txt`, `images/teorie/sev_jako_tabulka.png`, FAKTA I90

### Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?

Jednotlivý znak jako slovo je v odstavcovém textu každé třicáté slovo (1 125 z 34 390) a polovina z nich má mezeru zapsanou jako nejistou. Na f57v stojí značky třikrát až šestkrát dál od sousedů než znaky uvnitř slova. Jsou-li osamělé znaky textu značky téhož druhu, mají být mezery kolem nich na skenech široké jako mezery mezi slovy; jsou-li to kusy slov odtržené pochybnou mezerou, úzké jako mezery uvnitř slov. Měřeno na skenech: v každém řádku s obrysem (68 stránek, 1 256 řádků vcelku) se inkoust uvnitř obrysu sečte po sloupcích a běhy prázdných sloupců jsou mezery, v jednotkách rozteče řádků stránky. Řádek se zarovná jen podle mezer, které přepis vede jako jisté (tolik nejširších mezer, kolik je jistých); uvnitř každého úseku mezi dvěma jistými mezerami se nejširší zbylé mezery vezmou za jeho nejisté mezery a další nejširší je nejširší mezera uvnitř slova.

**Výsledek:** **zčásti (po recenzi zúženo z „ne“). Dvě třetiny osamělých znaků visí na sousedním slově mezerou, kterou přepis vede jako nejistou a která je na skenu úzká jako mezera uvnitř slova. Třetina má obě mezery jisté a stojí od sousedů asi třikrát dál než znaky uvnitř slova (0,34 proti 0,11 rozteče), o něco těsněji než obyčejné slovo. Na kole f57v stojí značky proti slovům stejně ([zápis níž](#stoji-znacky-na-kole-f57v-dal-od-sousedu-nez-slova-na-kole), I60), takže odstup sám značku od krátkého slova neodliší.**

| mezera | kolik | šířka (medián, v roztečích řádku) |
|---|---|---|
| jistá, mezi slovy | 7 876 | 0,41 |
| jistá, vedle osamělého znaku | 341 | 0,34 |
| nejistá, mezi slovy | 535 | 0,13 |
| nejistá, vedle osamělého znaku | 228 | 0,11 |
| nejširší mezera uvnitř slova | 8 346 | 0,11 |

- **Metoda se ověřila sama:** mezery, které přepis značí jako nejisté, vycházejí třikrát užší než jisté (0,13 proti 0,41) a jen o vlas širší než nejširší mezera uvnitř slova (0,11). Nejistá mezera je tedy na pergamenu skoro žádná mezera. (Po recenzi: „ověřila se sama“ je zčásti dané stavbou, jistým mezerám se přidělují nejširší mezery řádku a nejistým zbytek. Informace je jen v tom, že zbytek je úzký jako mezera uvnitř slova, tedy že v řádku nezbyla další široká mezera.)
- **Osamělý znak uvnitř řádku stojí zvlášť z obou stran v 9 % případů** (263 znaků; obě mezery aspoň tak široké jako střední jistá mezera řádku). Obyčejné slovo ve 25 %. Z žádné strany nestojí zvlášť 49 % osamělých znaků proti 21 % slov. U všech tří rukou stejně (4 až 10 % proti 24 až 26 %). **Po recenzi:** tenhle rozdíl je hlavně značení přepisu, ne měření skenu. Obě mezery jisté má v korpusu 33 % osamělých znaků uvnitř řádku (311 z 934) a 83 % delších slov (21 528 z 25 907), a práh „zvlášť“ splní z definice jen asi polovina jistých mezer (56 % mezi slovy, 50 % vedle osamělého znaku). Devět procent proti pětadvaceti vyjde už z toho.
- **Ke které straně se tiskne, vyrovnané není:** častěji je znak přilepený ke slovu za sebou (24 % stojí zvlášť jen od slova před sebou, 18 % jen od slova za sebou).
- **Co z toho plyne (po recenzi):** dvě třetiny osamělých znaků běžného textu jsou kusy sousedních slov odtržené nejistou mezerou, jak je projekt bral dosud. Třetina stojí mezi jistými mezerami, na skenu jen o něco užšími než mezi slovy (0,34 proti 0,41), tedy zvlášť jako slovo. Původní závěr „v textu takový odstup není“ byl silnější než první čísla; doplněné měření jen té třetiny je v další odrážce.
- **Doplněno po recenzi: osamělý znak mezi dvěma jistými mezerami stojí o něco těsněji než slovo a asi třikrát dál než znaky uvnitř slova.** Jen znaky a slova, která mají v přepisu obě mezery jisté: osamělých znaků je na měřených stránkách 107 a zvlášť z obou stran jich stojí 21 %, slov o dvou a víc znacích 7 171 a zvlášť stojí 29 %. Bez prahu: užší z obou mezer má u osamělého znaku 0,75 střední jisté mezery řádku, u slova 0,82 (dolní čtvrtina 0,62 a 0,65). Osamělý znak tedy stojí od sousedů o něco těsněji než obyčejné slovo. **Po druhé recenzi (`docs/pozorovani/recenze_2026-10-07_b.md`, nález 2) z toho ale neplyne, co jsem napsala nejdřív („zvláštní odstup jako na kole nemá“).** O kole spis říká, že značky stojí třikrát až šestkrát dál než znaky uvnitř slova; stejným metrem má osamělý znak textu s jistými mezerami 0,34 proti 0,11 rozteče, tedy 3,1krát, uvnitř téhož rozmezí. Aby šlo říct, že na kole je odstup zvláštní, muselo by být změřeno, že značky na f57v stojí dál než slova na f57v, a to změřeno není. Metoda navíc jistým mezerám přiděluje nejširší mezery řádku, takže přilepený znak by nepoznala, a podle recenze u 51 ze 107 znaků přidělila mezery, mezi nimiž je víc inkoustu než u dvouznakového slova (posunuté pořadí mezer); u zbylých 56 stojí zvlášť z obou stran 12 % proti 29 % slov.

Meze: nejistá mezera nemůže vyjít širší než nejužší jistá mezera svého řádku (vybírá se ze zbylých mezer); jen řádky bez kresby a stránky, kde se povedlo najít obrysy řádků; „zvlášť“ je práh podle střední mezery řádku; šířky jsou z inkoustu po sloupcích, takže šikmé tahy mezeru zužují. Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nález 4).

**Soubory:** `scripts/glyph_gaps.py`, `data/glyph_gaps_run.txt`, FAKTA I45

### Stojí značky na kole f57v dál od sousedů než slova na kole?

Otázka, která po dvou recenzích zbyla u zápisu výš (I45): osamělý znak běžného textu s oběma mezerami jistými stojí o něco těsněji než slovo. Jestli je to „jako značky na kole“, záleží na tom, jak stojí značky na kole proti slovům na kole. (Průměry mezer na kole má už pozorování z 2. 10., [`docs/pozorovani/f57v_kotouc.md`](docs/pozorovani/f57v_kotouc.md), oddíl (a): „mezery kolem jednotlivých znaků jsou stejné jako mezery mezi slovy“; tady je totéž stejným metrem jako v textu a rozdělené podle sousedů.) Mezery mezi sousedními položkami prstenců z úhlů v `data/f57v_prstence.tsv` (okraje inkoustu každé položky, měřeno na skenu), podle toho, co stojí po stranách: slovo a slovo, značka a slovo, značka a značka. Značka je položka o jednom znaku. Prstence 1 a 3 mají slova a značky vedle sebe. A jako v textu: užší z obou mezer položky dělená střední mezerou mezi dvěma slovy téhož prstence.

**Výsledek:** **nestojí dál. Značka na kole má od sousedního slova stejnou mezeru jako slovo od slova, dvě značky vedle sebe stojí těsněji, a značka stojí stejně jako krátké slovo. Odstup tedy značku od krátkého slova neodliší.** (Po recenzi zúženo z „stojí stejně jako slova“: v prvním prstenci stojí značky těsněji než dlouhá slova.)

| prstenec | slovo a slovo | značka a slovo | značka a značka |
|---|---|---|---|
| 1 (33 slov, 21 značek) | 2,00° (1,22 šířky znaku), 21 mezer | 2,07° (1,26), 24 mezer | 1,40° (0,85), 9 mezer |
| 3 (20 slov, 11 značek) | 2,83° (1,07), 12 mezer | 3,37° (1,27), 16 mezer | 2,25° (0,85), 3 mezery |
| 4 (7 slov, 28 značek) | 4,85° (1,34), 4 mezery | 3,68° (1,01), 6 mezer | 2,95° (0,81), 25 mezer |
| 2 (řada, 68 značek) | | | 2,10° (0,65), 68 mezer |

Užší z obou mezer položky, v jednotkách střední mezery mezi slovy (v závorce počet položek):

| | značky / osamělé znaky | slova o dvou a třech znacích | slova o čtyřech znacích a víc |
|---|---|---|---|
| kolo, prstenec 1 | 0,68 (21) | 0,70 (12) | 0,95 (21) |
| kolo, prstenec 3 | 0,90 (11) | 0,88 (5) | 0,88 (15) |
| běžný text, jen s oběma mezerami jistými (I45) | 0,75 (107) | slova dohromady 0,82 (7 171) | |

- **Na kole značka nemá zvláštní odstup.** Mezera mezi značkou a slovem je stejná jako mezi dvěma slovy (2,07° proti 2,00° v prstenci 1; 3,37° proti 2,83° v prstenci 3). Mezi dvěma značkami je menší, necelá šířka znaku. „Třikrát až šestkrát dál než znaky uvnitř slova“ platí stejně pro slova: je to mezera mezi položkami.
- **Značka stojí jako krátké slovo, těsněji než dlouhé.** V prvním prstenci má značka užší mezeru 0,68, krátké slovo 0,70 a dlouhé 0,95; aspoň tak širokou mezeru, jako je střední mezera mezi slovy, má 10 % značek proti 30 % slov. Podle recenze takový rozdíl značek proti všem slovům vyjde přeházením v 7 % případů. Ve třetím prstenci rozdíl není.
- **V textu vychází podobně:** osamělý znak s jistými mezerami 0,75, slova 0,82. Je to shoda uvnitř širokého rozmezí (značek na kole je 21 a 11), ne přesná rovnost. A srovnání není úplně souměrné: na kole se berou všechny značky, v textu jen třetina osamělých znaků, která má obě mezery jisté; zbylé dvě třetiny visí na sousedním slově, kdežto na kole má podle recenze obě mezery širší než mezery uvnitř slova 28 značek z 32.
- **Co z toho plyne:** otázka „stojí osamělé znaky v textu zvlášť jako značky na kole“ odstupem rozhodnout nejde. Značky na kole nestojí jinak než krátká slova. Rozdíl mezi kolem a textem je v tom, kolik osamělých znaků vůbec stojí zvlášť: na kole skoro všechny, v textu třetina. To, co zápis [o značce a slově za ní](#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri) (I38) bral jako úmyslný odstup značek, je tedy obyčejná mezera mezi položkami.

Meze: úhly jsou z jednoho měření skenu a mezera v úhlech je na vnitřních prstencích kratší oblouk (proto se srovnává uvnitř prstence; šířka znaku se mezi prstenci srovnávat nedá); značek je málo; položka se vzácným znakem přepisu (`@169;v`) a `ch'` se počítá jako jedna značka (první běh je počítal jako slova, výpis `data/f57v_mark_gaps_run_first.txt`). Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07_c.md`, nálezy 3, 4 a 7).

**Soubory:** `scripts/f57v_mark_gaps.py`, `data/f57v_mark_gaps_run.txt`, FAKTA I60

### Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?

První krok teorie: na začátku řádku si písař vymyslí znak, jiný než má řádek nad ním. Opora byla E20 (stejný první znak pod sebou 267krát místo 492), počítaná na syrovém přepisu, kde je první znak řádku jednou znak přidaný navíc a jindy obyčejný začátek slova. Spis měl jako první úkol přeměřit to na korpusu, se znakem navíc sejmutým i nesejmutým. Dvojice řádků pod sebou uvnitř odstavce (vynechány dvojice, kde odstavec otvírá spodní řádek; viz Meze); počet dvojic se stejnou hodnotou proti hodnotám rozdaným znovu mezi řádky stránky (tisíckrát). Hodnoty: celý první znak řádku; první znak prvního slova po sejmutí znaku navíc; první znak jen u dvojic řádků, které znak navíc nemají; znak navíc jen u dvojic, které ho mají oba; a jestli řádek znak navíc vůbec má. Zasazená kontrola: písař, který se znaku nad sebou vyhýbá, a prosté rozdání.

**Výsledek:** **vyhýbání platí, u všech tří rukou a silně, ale patří prvnímu znaku řádku jako takovému, ne znaku navíc.** Všechny ruce, volné tvary nesloučené:

| co se porovnává | dvojic | stejných | čekáno | odchylek |
|---|---|---|---|---|
| celý první znak řádku | 3 150 | 230 (7,3 %) | 434 | −11,4 |
| první znak slova po sejmutí znaku navíc | 3 150 | 309 (9,8 %) | 445 | −7,7 |
| první znak, oba řádky bez znaku navíc | 1 717 | 125 (7,3 %) | 264 | −10,5 |
| znak navíc, oba řádky ho mají | 204 | 38 (18,6 %) | 50 | −2,1 |
| má řádek znak navíc? | 3 150 | 1 921 (61,0 %) | 1 917 | +0,2 |

- **Po rukou:** celý první znak −8,2 / −6,8 / −4,5 odchylky (ruce 1 / 2 / 3); u ruky 1 je stejný znak pod sebou jen v 5,0 % dvojic. Řádky bez znaku navíc −7,9 / −6,0 / −3,2. Se sloučenými volnými tvary stejně (−12,2 dohromady).
- **O dva řádky níž se znak naopak vrací** o něco častěji, než by měl (393 proti 345, +3,1 odchylky): střídání, ne jen vyhýbání.
- **Znak navíc sám se vyhýbá jen slabě** (38 proti 50; rozdání znovu dá tak málo v 1,9 % případů) a po rukou zvlášť to průkazné není. A to, jestli řádek znak navíc má, se pod sebou nestřídá vůbec.
- **Kontroly:** prosté rozdání +0,7, zasazené vyhýbání −23,0.
- **Co z toho plyne pro teorii:** první krok drží v podobě „řádek nezačíná stejným znakem jako řádek nad ním“. Nedrží v podobě, kterou jsme mu dávaly my: že tím vymyšleným znakem je znak, který korpus odděluje jako přidaný navíc. Písař se vyhýbá opakování i tam, kde řádek začíná obyčejným slovem. Jestli je první znak řádku nastavení, je jím první znak řádku celý, ať je to znak navíc, nebo začátek slova; dělení korpusu na „znak navíc“ a „slovo“ tuhle věc nesleduje.

Meze: nula rozdává hodnoty uvnitř stránky, takže drží oblibu stránky, ale ne polohu v odstavci. Vyřazené jsou jen dvojice, kde odstavec otvírá spodní řádek; první řádek odstavce jako horní řádek dvojice zůstal (711 z 3 150 dvojic) a jeho znak se rozdává s ostatními. Bez prvních řádků odstavců úplně vychází podle recenze 215 stejných z 2 495 dvojic při čekaných 412 (12,1 odchylky pod náhodou), závěr tedy drží. Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nález 12).

**Soubory:** `scripts/line_start_under.py`, `data/line_start_under_run.txt`, FAKTA I46

### Chybí začátek slova tam, kde by zdvojil znak před sebou?

Tvrzení RemoteFox (6. 10. 2026): „Na začátcích slov jsou random znaky, někdy, ale když tam nejsou, tak protože by zdvojovaly začátek.“ Bod 7 z [Co by rozhodlo](analyza_kola_co_by_rozhodlo_2026-10-07.md#co-by-teorii-kola-rozhodlo). Hrubý počet z noci na 6. 10. šel správným směrem, ale nešel odlišit od švu, který konec slova se začátkem dalšího váže tak jako tak. Míra: sousední slova uvnitř řádku; každé slovo je začátek (`qo`, `o`, `q`, `d`, `y`, `s`, nebo nic) a zbytek. Pro začátek p a poslední znak x slova před ním: šance, že zbytek stojí se začátkem p, a ne holý, po x, proti téže šanci po jakémkoli jiném konci, sdruženě přes zbytky, které se píšou obojím způsobem. Pod 1 znamená, že se po x začátek p vynechává. Tvrzení se týká dvojic, kde by začátek opakoval znak před sebou (`o` po `-o`, `y` po `-y`, `d` po `-d`, `s` po `-s`): mají být nejnižší svého začátku a hluboko pod 1. Ostatní dvojice ukazují, co dělá šev bez zdvojení. Rozptyl z dvou set převzorkování řádků. Zasazená kontrola: začátky rozdané znovu mezi slova se stejným zbytkem (vše má vyjít kolem 1), a totéž s pravidlem „zdvojující začátek se v polovině případů vynechá“. Šest podob textu, ruce 2 a 3 dohromady a ruka 1.

**Výsledek:** **platí pro `o` a `s`, u všech rukou a ve všech podobách textu; pro `y` jen u ruky 1; pro `d` nestále. A není to celé pravidlo švu: stejně silná vyhýbání jsou i tam, kde o zdvojení nejde.**

| začátek | po stejném znaku, ruce 2 a 3 | po stejném znaku, ruka 1 | nejnižší ve svém řádku? |
|---|---|---|---|
| `o` po `-o` | 0,10 (šest podob: 0,09 až 0,14) | 0,09 (0,08 až 0,12) | ano, vždy |
| `s` po `-s` | 0,03 (0,00 až 0,10) | 0,00 (0,00 až 0,14) | ano, skoro vždy |
| `y` po `-y` | 0,70 (0,67 až 1,62) | 0,27 (0,24 až 0,39) | u ruky 1 ano, u rukou 2 a 3 ne |
| `d` po `-d` | 0,34 (0,04 až 0,34) | 0,73 (0,04 až 0,92) | někdy; po `-s` a `-r` je stejně nízko |

- **`o` po slově na `-o` stojí čtyřikrát řidčeji než po jiných koncích** (ruce 2 a 3: 28krát z 227 místo čekaných 117; ruka 1: 29 z 229 místo 126). Číslo 0,10 v tabulce je poměr šancí, ne četností; kde je začátek sám častý, padá poměr šancí rychleji (zasazené pravidlo „vynech v polovině případů“ dá 0,26, ne 0,5). `s` po `-s`: 1 ze 157 místo 17. `y` po `-y`: 167 z 1 192 místo 217 u rukou 2 a 3, 74 z 585 místo 182 u ruky 1. Je to nejsilnější vyhýbání začátku `o` vůbec (další je po `-l` a `-y`, kolem 0,5). To je tvrzení RemoteFox přesně.
- **Vedle toho je šev plný vyhýbání, která se zdvojením nesouvisejí:** `d` po `-r` 0,07 a po `-s` 0,01, `s` po `-r` 0,07, `qo` po `-o` 0,13 a po `-l` 0,18, `y` po `-l` 0,19 (ruce 2 a 3, text, jak je psán). A silných přitahování: `d` po `-y` 11,7krát, `o` po `-n` 7,2krát.
- **Šev má dvě skupiny začátků:** `o` a `y` stojí po `-n`, `-r`, `-s` a vyhýbají se `-y`, `-l`, `-o`; `d` a `s` stojí po `-y` a vyhýbají se `-r`, `-s`, `-n`. Zdvojení je uvnitř toho jeden případ.
- **Kontroly:** bez pravidla 0,85 až 1,42 (ruce 2 a 3, text, jak je psán; přes všechny čtyři kontrolní běhy 0,55 až 2,54, u řídkých dvojic rozptyl nedrží), se zasazeným pravidlem 0,26 / 0,46 / 0,38 (`s` má málo případů: 0,80).

Co z toho plyne pro teorii: „kde začátek chybí, zdvojil by“ je pravda pro `o` a `s`, tedy pro dva ze čtyř znaků, a u `o` je to to nejsilnější, co šev pro ten začátek dělá. Jako vysvětlení celého švu to nestačí; ten vypadá jako tabulka „po tomhle konci tyhle začátky“, ve které je zdvojení jedno z políček.

Meze: jen začátky podle dělení slova v projektu a jen zbytky, které se píšou se začátkem i bez; `d` a `s` po `-d` a `-s` mají málo případů a široký rozptyl. Bez recenze.

Počty v četnostech (28 z 227 a další) jsou z přepočtu při recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nález 2), ověřeného znovu; skript je netiskne.

**Soubory:** `scripts/doubled_start.py`, `data/doubled_start_run.txt`, FAKTA I47

### Je začátek slova plně daný koncem předchozího slova a zbytkem slova?

Bod 5 z [Co by rozhodlo](analyza_kola_co_by_rozhodlo_2026-10-07.md#co-by-teorii-kola-rozhodlo), tedy krok 2 teorie: jednotka textu dá zbytek slova a začátek se na něj nasadí podle stavu, který se čte z konce právě napsaného slova. Pak začátek sám nic nenese: kdo zná zbytek slova a poslední znak slova před ním, začátek určí. Šev je známý (D6); neznámé bylo, kolik ze začátku rozhoduje. Míra je prostá: sousední slova uvnitř řádku, každé slovo je začátek (`qo`, `o`, `q`, `d`, `y`, `s`, nebo nic) a zbytek. Začátek se hádá na řádcích, ze kterých se neučilo (ob řádek, oběma směry), jako nejčastější začátek viděný v naučených řádcích: (a) vůbec, (c) u toho zbytku, (d) u toho zbytku po tom posledním znaku předchozího slova. Kontroly: začátky každého zbytku rozdané znovu mezi jeho slova (po vazbě na předchozí slovo nezbyde nic; (d) nesmí být nad (c)), a zasazené pravidlo, kde každý zbytek po každém posledním znaku dostane jeden začátek, ve všech slovech (strop, kam hádání při tomhle množství textu dosáhne) a v polovině slov. Šest podob textu, ruce 2 a 3 dohromady a ruka 1.

**Výsledek:** **ne. U rukou 2 a 3 rozhoduje konec předchozího slova o začátku zčásti: rukopis je 7,5 bodu nad textem bez vazby, plné pravidlo 33 bodů (od vlastního zbytku +6 proti +16); po řezech je na úrovni pravidla v polovině slov. U ruky 1 je vazba slabší, ne žádná. Víc o začátku říká zbytek slova sám.** Podíl správně uhodnutých začátků:

| | jen nejčastější začátek | podle zbytku slova | podle zbytku a konce předchozího slova |
|---|---|---|---|
| **rukopis, ruce 2 a 3,** jak je psán | 47,5 % | 62,7 % | 68,7 % |
| začátky rozdané znovu (nic k nalezení) | 47,5 % | 62,7 % | 61,2 % |
| zasazené pravidlo ve všech slovech (strop) | 49,1 % | 78,0 % | 94,0 % |
| zasazené pravidlo v polovině slov | 49,8 % | 66,7 % | 72,7 % |
| **rukopis, ruka 1,** jak je psán | 53,5 % | 68,5 % | 68,8 % |
| ruka 1, začátky rozdané znovu | 53,5 % | 68,3 % | 67,3 % |
| ruka 1, zasazené pravidlo ve všech slovech | 55,4 % | 75,7 % | 90,5 % |

Ostatní podoby textu, podle zbytku → podle zbytku a konce (očištěný / opatrný řez / volný řez / samostatná slova / bucket): ruce 2 a 3 62,6 → 68,6 / 62,6 → 72,2 / 60,4 → 71,4 / 63,1 → 70,3 / 64,0 → 69,7 %; ruka 1 68,3 → 68,5 / 69,8 → 72,1 / 69,2 → 70,0 / 70,8 → 70,7 / 67,5 → 67,0 %.

- **Ruce 2 a 3: konec předchozího slova přidá 6 až 11 bodů** k tomu, co říká zbytek slova (15 bodů nad prosté hádání). Plné pravidlo by přidalo 16 bodů a dostalo se na 94 %; rukopis končí na 69 až 72 %. Proti textu bez vazby (61,2 %) je rukopis o 7,5 bodu výš, plné pravidlo o 33. Kolika slov se vazba týká, z toho říct nejde: srovnání stejným postupem ([zápis níž](#ktery-stav-rika-neco-o-zacatku-a-o-koncovce-slova)) dává rukopisu +7,2 a pravidlu zasazenému do poloviny slov +4,8, protože skutečný šev je soustavný (tentýž začátek po tomtéž konci u mnoha zbytků), kdežto zasazené pravidlo losuje pro každý zbytek zvlášť.
- **Ruka 1: vazba je slabší, ale je.** „68,5 → 68,8 %“ v tabulce je bez opravy na řídké počty; proti textu s částmi rozdanými znovu (68,3 → 67,3 %) je rukopis ruky 1 o 1,5 bodu výš a zápis níž (I57) měří totéž pořádně: +2 až +6 bodů podle podoby textu (ruce 2 a 3 +7 až +15), při držené stránce +1,6 až +4,2. První znění téhle odrážky říkalo „neříká skoro nic“ a „krok 2 u ruky, která psala kolo, nemá oporu“; to bylo špatně (druhá recenze).
- **Co to pro teorii znamená:** začátek slova není jen ozdoba nasazená podle stavu z předchozího slova. Z větší části patří ke slovu: zbytek ho určuje víc než soused, a ani oba dohromady ho neurčí celý. Zůstává možnost, že stav je širší než poslední znak (nastavení řádku, stránky), a tu tenhle test nevidí.

Meze: hádá se nejčastější začátek, takže míra je hrubá (správně nebo špatně, ne pravděpodobnost); stav je jen poslední znak předchozího slova (šest nejčastějších a „ostatní“); začátek je přihrádka podle `word_parts`, ne první glyf; zasazené pravidlo losuje ze začátků, které zbytek skutečně má; první slova řádků se neměří. Bez recenze.

**Soubory:** `scripts/start_given_state.py`, `data/start_given_state_run.txt`, FAKTA I55

### Je koncovka slova daná zbytkem slova a stavem?

Druhá půlka bodu 5, vedle [začátku](#je-zacatek-slova-plne-dany-koncem-predchoziho-slova-a-zbytkem-slova). V teorii koncovku vyrábí pravidlo z kořene (jeho ukázka se čte z třetího prstence kola, `o d okeeod`, `l o lkeeol`); stav z předchozího slova nastavuje začátek, ne koncovku. Známé je, že jádro říká o koncovce 0,83 až 0,87 bitu z 2,2 (G10) a předchozí slovo ji neřídí (G2). Tady totéž stejnou prostou mírou jako u začátku, aby čísla stála vedle sebe: koncovka (jedna ze šestnácti, nebo žádná) se hádá na řádcích, ze kterých se neučilo, (a) jako nejčastější, (c) podle slova bez koncovky (začátek a jádro), (d) podle něj a posledního znaku předchozího slova. Kontroly stejné: koncovky rozdané znovu mezi slova se stejným zbytkem a zasazené pravidlo ve všech slovech a v polovině. Šest podob textu, ruce 2 a 3 dohromady a ruka 1.

**Výsledek:** **koncovku neurčuje ani zbytek slova, ani konec předchozího slova. Ze slova bez koncovky jde uhodnout třetina koncovek; předchozí slovo nepřidá nic, u žádné ruky a v žádné podobě textu.**

| | jen nejčastější koncovka | podle slova bez koncovky | k tomu konec předchozího slova |
|---|---|---|---|
| **rukopis, ruce 2 a 3,** jak je psán | 14,4 % | 35,3 % | 33,7 % |
| koncovky rozdané znovu | 14,4 % | 34,9 % | 33,5 % |
| zasazené pravidlo ve všech slovech | 13,4 % | 57,7 % | 90,4 % |
| zasazené pravidlo v polovině slov | 13,2 % | 42,5 % | 55,5 % |
| **rukopis, ruka 1,** jak je psán | 18,4 % | 40,3 % | 38,3 % |
| ruka 1, koncovky rozdané znovu | 18,4 % | 41,1 % | 38,5 % |

Ostatní podoby, podle slova bez koncovky → s koncem předchozího slova (očištěný / opatrný řez / volný řez / samostatná slova / bucket): ruce 2 a 3 35,2 → 33,6 / 40,7 → 40,0 / 41,1 → 41,3 / 37,3 → 35,9 / 36,3 → 34,6 %; ruka 1 40,3 → 38,5 / 44,6 → 43,2 / 42,5 → 41,5 / 42,2 → 40,5 / 40,5 → 38,5 %.

- **Stav z předchozího slova koncovku nenastavuje.** Rukopis vychází stejně jako text, kde jsou koncovky rozdané znovu (33,7 proti 33,5 %); pravidlo v polovině slov by dalo 55,5 %. To souhlasí s teorií (stav nastavuje začátek) i s G2.
- **Slovo bez koncovky určuje koncovku jen z třetiny** (35 až 41 % správně, prosté hádání 11 až 24 %). Pravidlo, které by z kořene dělalo jednu koncovku, by dalo skoro všechno. Týž kořen tedy bere víc koncovek a co mezi nimi vybírá, v sousedním slově není.
- **Vedle sebe:** začátek jde ze zbytku slova uhodnout v 63 %, koncovka ve 35 %. Konec předchozího slova přidá k začátku 6 bodů (ruce 2 a 3), ke koncovce nic. Volba koncovky je to nejméně určené místo slova, a jestli nese zprávu, nebo je to písařova volba (G10, „návod pro písaře“), tohle měření neříká.

Meze: jako u začátku (hádá se nejčastější, stav je jen poslední znak předchozího slova, přihrádky podle `word_parts`). Stav daný něčím jiným (místo v řádku, řádek, stránka) test nevidí; že koncovka závisí na místě v řádku, je známé (D16). Bez recenze.

**Soubory:** `scripts/ending_given_state.py`, `data/ending_given_state_run.txt`, FAKTA I56

### Který stav říká něco o začátku a o koncovce slova?

Navazuje na dva zápisy výš (I55, I56): poslední znak předchozího slova rozhoduje o začátku jen zčásti a o koncovce vůbec. Teorie kola má ale víc stavů (znak vymyšlený na začátku řádku, stránka, arch). Tady totéž prosté hádání pro každý stav, který jde z textu přečíst, aby stály vedle sebe: část slova (začátek, nebo koncovka) se hádá na řádcích, ze kterých se neučilo, jako nejčastější u toho zbytku slova v tom stavu. Protože přidaný stav řídí počty a hádání tím samo o sobě kolísá, srovnává se s týmž hádáním na textu, kde jsou části rozdané znovu mezi slova se stejným zbytkem (pětkrát); rozdíl v bodech je to, co stav říká. Stavy: z předchozího slova jeho poslední znak, koncovka a začátek; z místa pořadí slova v řádku, první znak řádku, líc nebo rub, stránka, arch, složka. Pět podob textu (bez bucket korpusu), ruce 2 a 3 dohromady a ruka 1; první řádky odstavců a první slova řádků se neměří.

**Výsledek:** **o začátku slova říká něco předchozí slovo (+7 bodů, při držené stránce +5), o koncovce stránka; u začátku dělá rozdíl mezi stránkami hlavně ruka a oddíl. První znak řádku, místo v řádku a líc nebo rub u rukou 2 a 3 neříkají nic (neřídí čtvrtinu slov a víc; pravidlo v desetině slov by míra neviděla). U ruky 1 má první znak řádku u začátků slov slabou stopu, kterou míra nerozhodne.** (Po druhé recenzi zúženo a doměřeno.) Rozdíl hádání se stavem proti témuž hádání na textu s částmi rozdanými znovu, v bodech (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova). Není to zisk hádání: u stavu s mnoha hodnotami (stránka) se hádá stejně nebo hůř než ze zbytku slova samého (začátek 63,6 → 63,7 %, koncovka 35,8 → 33,9 %) a číslo říká, že stav nese něco, co vyváží řídké počty:

| stav | začátek, ruce 2 a 3 | koncovka, ruce 2 a 3 | začátek, ruka 1 | koncovka, ruka 1 |
|---|---|---|---|---|
| poslední znak předchozího slova | +7,2 / +7,3 / +11,5 / +14,9 / +9,0 | −0,3 / −0,6 / +0,5 / +1,4 / +0,5 | +2,9 / +2,1 / +5,8 / +5,9 / +3,2 | +0,4 / +0,4 / +0,8 / +1,0 / +0,9 |
| koncovka předchozího slova | +7,1 / +7,2 / +10,9 / +12,3 / +8,3 | +0,4 / +0,6 / +0,9 / +1,3 / +0,6 | +1,7 / +1,3 / +3,3 / +3,4 / +1,9 | −0,1 / +0,5 / +0,8 / +1,4 / +1,3 |
| začátek předchozího slova | +1,1 / +1,4 / +0,8 / +2,1 / +1,1 | +0,4 / +0,4 / +0,3 / −0,3 / 0,0 | −0,3 / +0,1 / +0,6 / +0,3 / +0,7 | −0,2 / −0,9 / −0,1 / 0,0 / +0,2 |
| místo slova v řádku | +0,3 / +0,2 / +0,7 / +0,8 / +0,3 | +0,1 / +0,4 / +0,2 / +0,1 / +0,2 | 0,0 / +0,4 / 0,0 / 0,0 / 0,0 | +0,4 / +0,3 / +0,6 / +0,4 / +0,6 |
| **první znak řádku** | +0,6 / +0,3 / −0,1 / 0,0 / +0,3 | +0,2 / +0,2 / 0,0 / −0,3 / +0,2 | +0,8 / −0,1 / +0,8 / +0,9 / +0,8 | +0,9 / +0,6 / +0,3 / +0,3 / +0,6 |
| líc nebo rub | +0,2 / +0,3 / +0,2 / +0,3 / +0,3 | +0,4 / +0,5 / +0,4 / +0,1 / +0,5 | −0,4 / −0,6 / −0,2 / +0,1 / −0,1 | −0,2 / +0,2 / −0,1 / −0,4 / +0,3 |
| stránka | +3,5 / +3,7 / +4,1 / +4,9 / +4,1 | +3,9 / +4,0 / +4,0 / +4,4 / +4,5 | +1,1 / +1,3 / +1,7 / +0,8 / +1,5 | +3,1 / +3,3 / +2,8 / +3,8 / +3,4 |
| arch | +3,2 / +3,2 / +3,8 / +4,4 / +4,2 | +1,7 / +1,6 / +2,4 / +2,5 / +2,6 | +1,1 / +0,6 / +1,0 / +0,6 / +1,3 | +1,9 / +1,9 / +2,0 / +2,4 / +2,0 |
| složka | +3,3 / +3,1 / +2,9 / +3,4 / +3,3 | +1,2 / +1,0 / +1,6 / +1,4 / +1,4 | 0,0 / −0,1 / −0,3 / −0,3 / +0,1 | +1,6 / +2,0 / +1,6 / +1,9 / +1,6 |

Ze zbytku slova samého jde uhodnout 64 % začátků a 36 % koncovek u rukou 2 a 3 (ruka 1: 68 a 41 %).

**Při držené stránce** (doplněno po druhé recenzi, `docs/pozorovani/recenze_2026-10-07_b.md`, nálezy 3 a 4). Nula „části rozdané znovu přes celý text“ ruší všechno kromě vazby zbytku slova na jeho část, tedy i oblibu stránky, a každý stav tak dostane k dobru, co má se stránkou společného. Druhá nula proto části rozdává jen uvnitř stránky. Začátek slova (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| stav | ruce 2 a 3 | ruka 1 |
|---|---|---|
| poslední znak předchozího slova | +5,3 / +5,4 / +10,6 / +13,7 / +7,6 | +1,8 / +1,6 / +4,1 / +4,2 / +2,4 |
| první znak řádku | −0,1 / −0,2 / +0,1 / −0,5 / +0,1 | +0,8 / +0,5 / +0,7 / +0,7 / +1,1 |
| místo slova v řádku | +0,3 / +0,2 / +0,4 / +0,4 / +0,1 | 0,0 / +0,1 / +0,1 / +0,3 / 0,0 |

U koncovky je při držené stránce všechno do +1,1 (první znak řádku −0,2 až +0,4 u obou skupin rukou). Ruka jako stav (jen u rukou 2 a 3 měřených dohromady) dává u začátku +2,2 / +2,0 / +2,0 / +2,1 / +2,3 a u koncovky −0,1 až +0,4.

- **První znak řádku: u rukou 2 a 3 opravdu nic,** a při držené stránce ještě čistěji (−0,5 až +0,1). Je to třetí měření téhož jinou cestou (po A24 a I42), tentokrát bez tabulek a bez předpokladu o tom, co má stav měnit.
- **U ruky 1 má první znak řádku u začátků slov slabou stopu:** +0,5 až +1,1 bodu i při držené stránce, ve všech pěti podobách; podle recenze 2 až 3 odchylky nuly. Je to tolik, kolik v jejích řádcích dává zasazené pravidlo ve čtvrtině slov (+0,9). U koncovek nic. Stopa, ne nález: měřily se dvě ruce, dvě části slova a pět podob, a první znak řádku je zároveň první znak prvního slova, jehož konec řídí začátek druhého slova, což může dělat část. Je to ale ruka, která psala kolo, a už druhé místo, kde u ní znak řádku něco naznačuje (v I42 +3,6 v textu, jak je psán).
- **Předchozí slovo řídí začátek, a je jedno, jestli se čte jeho poslední znak, nebo celá koncovka** (+7,2 a +7,1; při držené stránce +5,3 a +5,4): stav je v posledním znaku. Začátek předchozího slova nepřidá skoro nic (+1). Stav se tedy slovem nenese dál než o jedno slovo.
- **Stránka: u koncovky je to stránka, u začátku hlavně ruka a oddíl.** Rozdíl +3 až +5 bodů u stránky není zisk hádání (viz nad tabulkou). U začátků ho z větší části dělá to, že ruce 2 a 3 píšou jinak (ruka sama +2,2; podle recenze stránka nad arch jen +0,9); u koncovek je to opravdu stránka (podle recenze nad arch +1,3, a u každé ruky zvlášť +3). To je obliba stránky a archu, známá (H17). Sousední řádky si přitom bližší nejsou než dva náhodné řádky téže stránky (proti nule uvnitř stránky 0,0); podle recenze ale mezi horní a dolní půlkou stránky zbude jen +2,0 a +2,8, obliba se tedy mění i uvnitř stránky.
- **Ruka 1 má vazbu na předchozí slovo slabší:** +2 až +6 bodů u začátku (při držené stránce +1,6 až +4,2), stránka u koncovky +3.

Co to pro teorii znamená: z kroků, které jdou takhle vidět, v textu stojí jen dva. Poslední znak slova nastavuje začátek dalšího, a stránka posouvá, které tvary se píšou. Znak vymyšlený na začátku řádku jako nastavení, které by řídilo tvar aspoň čtvrtiny slov řádku, u rukou 2 a 3 v textu stopu nemá; u ruky 1 je u začátků slov slabá stopa.

**Zasazená kontrola** (doplněna po prvním zápisu). Do textu s částmi rozdanými znovu je v desetině, čtvrtině a polovině slov zasazené pravidlo „jedna část pro každý zbytek slova a stav“; kolik bodů hádání uvidí (ruce 2 a 3, text, jak je psán; začátek / koncovka):

| pravidlo podle | v 10 % slov | ve 25 % slov | v 50 % slov |
|---|---|---|---|
| prvního znaku řádku | +0,1 / 0,0 | +2,2 / +4,2 | +9,1 / +18,7 |
| místa v řádku | +0,5 / −0,1 | +0,7 / +2,7 | +5,6 / +13,2 |
| posledního znaku předchozího slova | +0,2 / +0,3 | +1,5 / +3,7 | +4,8 / +16,0 |
| stránky | +0,3 / +0,5 | +2,3 / +3,5 | +8,3 / +18,8 |

Míra tedy nevidí pravidlo, které řídí desetinu slov, čtvrtinu vidí slabě a polovinu jasně; u ruky 1 je to podobné (polovina: +5,3 / +16,1 u znaku řádku). „Neříká nic“ u prvního znaku řádku (−0,3 až +0,6 u rukou 2 a 3) proto znamená jen tolik, že neřídí čtvrtinu slov a víc. V řádcích ruky 1 dává pravidlo ve čtvrtině slov u začátku jen +0,9, tedy tolik, kolik tam dává rukopis; u ruky 1 proto „nic“ říct nejde. A obráceně: +7,2 bodu, které u začátku dává poslední znak předchozího slova, je víc než zasazené pravidlo v polovině slov (+4,8); šev je tedy v tvarech slov silný, i když začátek neurčuje celý.

Meze: hádá se nejčastější tvar, takže stav, který by mezi dvěma skoro stejně častými tvary jen přesouval váhu, se projeví málo; stav, který by měnil význam slova a tvary nechal, tahle míra nevidí vůbec (to je věc I42, I50 a I51); první slovo řádku, kde by měl být vliv znaku řádku největší, se neměří. Bez recenze.

**Soubory:** `scripts/parts_given_states.py`, `data/parts_given_states_run.txt`, FAKTA I57

### Sahá první znak řádku přes celý řádek, nebo jen k sousednímu slovu?

V zápisu výš (I57) měl první znak řádku u ruky 1 slabou stopu u začátků slov řádku (+0,5 až +1,1 bodu při držené stránce). První znak řádku je ale i první znak prvního slova, a konec toho slova řídí začátek druhého slova (šev). Nastavení řádku by o každém slově řádku říkalo stejně; řetěz přes první slovo by říkal o druhém slově a dál by slábl. Stejná míra jako v I57 (začátek slova hádaný se stavem „první znak řádku“), se čtyřiceti rozdáními, a tři nuly: začátky rozdané znovu uvnitř stránky (jako v I57); uvnitř stránky a místa slova v řádku, pro druhé slovo, třetí, a čtvrté a další zvlášť; a uvnitř stránky a posledního znaku předchozího slova, což je řetěz zkoušený přímo: co první znak řádku říká i při drženém švu, šev není. Zasazená kontrola: pravidlo podle prvního znaku řádku ve čtvrtině slov všech míst. Pět podob textu, ruka 1 a pro srovnání ruce 2 a 3.

**Výsledek:** **u ruky 1 otevřené. Stopa přes všechna slova řádku je mimo náhodu a šev ji vysvětlí jen zčásti; je velká asi jako pravidlo řádku zasazené do čtvrtiny slov. Kde v řádku sedí, říct nejde. U rukou 2 a 3 není nic a nastavení řádku ve čtvrtině slov tam padá spolehlivě.** První znění téhle věty („sedí na druhém slově, je to řetěz přes první slovo, ne nastavení řádku“) stálo na nule, která nebyla fér, a je stažené (`docs/pozorovani/recenze_2026-10-07_c.md`, nález 1).

Body nad začátky rozdané znovu, v závorce v odchylkách nuly a kolik ze čtyřiceti rozdání vyšlo stejně vysoko (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| | ruka 1 | ruce 2 a 3 |
|---|---|---|
| všechna slova kromě prvního, drží se stránka | +0,65 (+2,5; 0) / +0,51 (+2,4; 0) / +0,68 (+2,6; 0) / +0,72 (+2,8; 0) / +0,94 (+3,2; 0) | −0,06 / −0,11 / −0,42 / −0,53 / +0,09 |
| totéž, drží se stránka a šev | +0,42 (+2,9; 0) / +0,37 (+2,5; 0) / +0,43 (+1,9; 3) / +0,15 (+1,0; 10) / +0,54 (+3,3; 0) | −0,16 / −0,18 / −0,10 / −0,08 / −0,04 |
| druhé slovo, drží se stránka a místo | +0,08 / +0,29 / +0,06 / +0,09 / −0,41 | −0,87 / −1,24 / +0,33 / +1,71 / −0,35 |
| třetí slovo, drží se stránka a místo | −0,42 / 0,00 / +0,43 / 0,00 / −0,12 | +0,49 / +0,51 / +0,32 / −0,36 / +0,51 |
| čtvrté slovo a další, drží se stránka a místo | +0,02 / +0,28 / −0,16 / +0,51 / −0,02 | −0,45 / −0,38 / −0,63 / −0,79 / −0,08 |
| **zasazené pravidlo řádku ve čtvrtině slov,** všechna slova, drží se stránka (jak je psán; samostatná slova) | +0,27 (+0,9); +0,89 (+3,4) | +2,12 (+7,6); +3,23 (+11,1) |

- **U ruky 1 je stopa přes všechna slova řádku mimo náhodu:** +0,5 až +0,9 bodu, 2,4 až 3,2 odchylky, žádné ze čtyřiceti rozdání tak vysoko, ve všech pěti podobách.
- **Šev ji vysvětlí jen zčásti.** Když se drží poslední znak předchozího slova, zbude +0,15 až +0,54; ve čtyřech podobách z pěti je to pořád mimo náhodu (1,9 až 3,3 odchylky), ve volném řezu ne. Řetěz přes první slovo tedy celé vysvětlení není.
- **Kde v řádku stopa sedí, říct nejde.** S nulou, která drží i místo slova, nevyčnívá druhé slovo (−0,4 až +0,3), třetí ani čtvrté a další. V prvním běhu vyšlo druhé slovo +1,3 až +2,0, ale jen proto, že nula rozdávala začátky přes všechna místa a druhé slovo má začátky jiné než zbytek řádku. Po místech nemá míra sílu ani pro zasazené pravidlo.
- **Stopa je velká asi jako pravidlo řádku ve čtvrtině slov:** zasazené do řádků ruky 1 dává +0,27 a +0,89 (jedno rozdání každé), rukopis +0,5 až +0,9. U ruky 1 tedy nastavení řádku, které by řídilo začátky čtvrtiny slov, vyloučit nejde; čísla s ním souhlasí.
- **U rukou 2 a 3 nic:** −0,5 až +0,1 přes řádek, a zasazené pravidlo ve čtvrtině slov by dalo +2,1 a +3,2 (7,6 a 11,1 odchylky). Tam padá spolehlivě. Jednotlivá čísla po místech kolísají (třetí slovo při drženém švu +1,4 až +2,0, čtvrté a další pod nulou); je jich čtyřicet a žádný průběh přes podoby v nich není.

Co z toho plyne pro teorii: ruka 1 je jediná, u které má první znak řádku v tvarech slov stopu, a je to už třetí místo, kde u ní stav řádku něco naznačuje (začátek řádku jako stav tabulky v I42, +3,6 v textu, jak je psán; cyklus tří řádků v I51). Každé z nich je samo slabé a žádné není nález. Dohromady je to nejkonkrétnější stopa, kterou noc pro krok „na začátku řádku se nastaví kolo“ dala, a je u ruky, která psala kolo i sloupec na f49v. Rozhodnout ji tímhle měřením nejde: ruka 1 má 1 250 řádků.

Meze: rozdíly jsou zlomky bodu a stojí na čtyřiceti rozdáních; zasazené pravidlo má jedno rozdání a u ruky 1 samo kolísá (+0,27 a +0,89); v řezaných podobách je „druhé slovo“ v 9 až 21 % řádků kus prvního psaného slova; měřilo se víc stavů a podob, než kolik jich vyčnívá; první slovo řádku se nehádá. Výpis prvního běhu s nefér nulou je uložen jako `data/line_glyph_reach_run_first.txt`. Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07_c.md`).

**Soubory:** `scripts/line_glyph_reach.py`, `data/line_glyph_reach_run.txt`, FAKTA I59

### Krátké řádky a zbytky popisků: dvě měření ke znaku na začátku

Dva dluhy z `TODO.md` (bod 2, z 5. 10.), oba k teorii. (1) Mají znak navíc i řádky o jednom a dvou slovech? Podíl řádků se znakem navíc podle počtu slov v řádku. (2) Sázka RemoteFox: první znak popisku je klíč ke zbytku slova. Pak by si zbytky popisků pod stejným prvním znakem na jedné stránce měly být podobnější než pod různým. Míra: pro každou dvojici popisků stránky podobnost toho, co zbyde po prvním znaku (1 minus editační vzdálenost dělená delší délkou), a zvlášť shoda posledních dvou znaků; rozdíl mezi dvojicemi se stejným a s různým prvním znakem, proti prvním znakům rozdaným znovu mezi popisky stránky. Zasazená kontrola: u poloviny popisků je poslední znak daný prvním. A druhá kontrola, bez které by výsledek klamal: totéž na obyčejných slovech zevnitř řádků, dosazených na místa popisků (čtyřicetkrát), protože první znak slova se zbytkem souvisí už stavbou slov. 966 popisků na 42 stránkách.

**Výsledek:** **(1) řádek o jednom slově má znak navíc stejně často jako delší řádky (první výsledek „skoro nemá“ byla chyba měření, opraveno po recenzi). (2) První znak popisku klíčem ke konci slova není, a podobnost zbytků je stavba slov, ne klíč.**

| řádek uvnitř odstavce | řádků | se znakem navíc |
|---|---|---|
| 1 slovo | 29 | 34 % (10 řádků) týmž pravidlem; sloupec korpusu značí jeden, viz oprava |
| 2 slova | 59 | 27,1 % |
| 3 slova | 140 | 23,6 % |
| 4 až 6 slov | 831 | 22,7 % |
| 7 a víc slov | 2 330 | 24,1 % |

| popisky, dvojice na téže stránce | rozdíl stejný minus různý první znak | odchylek nad rozdáním |
|---|---|---|
| podobnost zbytků, rukopis | +0,077 | +7,8 |
| podobnost zbytků, obyčejná slova na místě popisků | +0,136 (+0,116 až +0,159) | +24 (+18 až +29) |
| shoda posledních dvou znaků, rukopis | +0,010 | +0,1 |
| shoda posledních dvou znaků, zasazené pravidlo | +0,043 | +6,0 |
| shoda posledních dvou znaků, obyčejná slova | +0,014 | +1,9 (−0,3 až +4,6) |

- **Oprava po recenzi: řádek o jednom slově znak navíc má.** První běh četl sloupec korpusu, a ten znak navíc přiděluje jen řádkům o víc než jednom slově (`corpus.mark_letters`); 25 z 29 jednoslovných řádků ho tedy dostat nemohlo a „1 z 29“ nebylo měření. Totéž pravidlo použité i na ně sejme znak u 10 z 29 (34 %: `dchaiin`, `sorain`, `dorain`, `ydam`, `ychty`, `ychckhy`, `dshedy`, `solchey`, `ycthy`, `ycheod`), u řádků o dvou a víc slovech u 801 z 3 319 (24 %). Závěr „znak navíc patří začátku kusu textu, ne začátku psaní“ stahuji; devětadvacet řádků na nic silnějšího nestačí. Že ho nemají popisky (I34), platí dál.
- **Zbytky popisků pod stejným prvním znakem si podobnější jsou (+7,8 odchylky), ale obyčejná slova taky.** Číslo +0,136 v tabulce je nadsazené tím, že se častá slova na „stránce“ opakují; bez opakování vychází podle recenze +0,088 (+0,076 až +0,101), tedy stejně jako popisky (+0,077), ne víc. Je to tím, že první znak slova jde se zbytkem už stavbou slov (`o` stojí před `k` a `t`). Bez druhé kontroly by to vypadalo jako nález pro sázku; s ní je to nic.
- **Pravidlo „první znak popisku určuje jeho konec“ není:** zasazené by test viděl se šesti odchylkami, rukopis má 0,1.

Meze: klíč, který mění celý zbytek slova k nepoznání, tenhle test nevidí; měří jen podobnost tvarů. Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nálezy 1 a 11).

**Soubory:** `scripts/label_first_glyph_key.py`, `data/label_first_glyph_key_run.txt`, FAKTA I48

### Která slova kola stojí i jinde v knize, a kde stojí `dairal`?

Otázky RemoteFox (7. a 8. 10. 2026): spojit na kole stejná slova, ukázat slova schovaná v delších, ověřit, jestli `dairal` vně kruhu znamená začátek, a co ostatní slova kola. Slovo kola je položka prstenců 1, 3 a 4, kterou RemoteFox nečte jako značku, slovo nápisu středu a `dairal`. Hledá se v celém přepisu mimo f57v, nic se neslučuje.

**Výsledek:** **z 60 různých slov kola stojí 24 jen tady, 11 jinde nejvýš pětkrát a 25 je běžných. `dairal` odstavec ani stránku neotvírá; na začátku řádku je to nejspíš `airal` se znakem navíc. Vzácná slova kola se scházejí na stránkách s kruhy, ne tam, kde stojí `dairal`.**

| kde na kole | slova |
|---|---|
| prstenec 1 | `soeos`, `soefchees`, `defo`, `rkedam`, `ofol`, `ddal`, `dkals`, `pchchy`, `shkeal`, `dydas`, `sher` |
| prstenec 3 | `okeeod`, `dkedar`, `aros`, `eeety`, `deeodal`, `daro` |
| střed | `otodaram`, `oparairdly`, `otardaly`, `aralarar`, `okeely`, `ocfhor`, `arkaldy` |

| slovo | kde na kole | kolikrát jinde | kde |
|---|---|---|---|
| `sa` | prstenec 1 | 3 | f45v.9, f77r.30, f112v.38 |
| `sos` | prstenec 1 | 4 | f20v.2, f25v.1, f30v.7, f70v2.1 |
| `dshdy` | prstenec 1 | 3 | f39r.11, f76r.53, f79r.11 |
| `karody` | prstenec 1 | 1 | f105v.29 |
| `ofchey` | prstenec 3 | 3 | f8r.9, f44r.8, f107r.38 |
| `lkeeol` | prstenec 3 | 2 | f107r.35, f111r.8 |
| `kedar` | prstenec 3 | 3 | f43r.7, f105v.8, f108v.17 |
| `teodar` | prstenec 4 | 2 | f87r.12, f96v.6 |
| `otodal` | prstenec 4 | 2 | f70v1.12, f107r.13 |
| `olkeedal` | střed | 1 | f77v.3 |
| `dairal` | vně kruhu | 4 | f66r.68, f67v1.27, f86v6.36, f115v.39 |

- **Běžná slova s podobou z okraje řádku:** první v řádku stojí `tchor` v 57 %, `saiin` ve 46 %, `sar` ve 43 % a `daiir` ve 41 % výskytů v běžném textu (všechna slova 12 %); `daram` stojí poslední v 71 %. Celá tabulka je ve výpisu.
- **Na kole samém se opakuje šest slov, každé dvakrát:**

| slovo | kde stojí | o kolik stupňů od sebe |
|---|---|---|
| `ar` | prstenec 1, 1. čtvrtina, 340°; prstenec 4, 2. čtvrtina, 90° | 110° |
| `otey` | prstenec 1, 2. čtvrtina, 117°; prstenec 3, 1. čtvrtina, 321° | 156° |
| `dal` | prstenec 1, 3. čtvrtina, 179°; prstenec 3, 4. čtvrtina, 227° | 48° |
| `okal` | prstenec 1, 4. čtvrtina, 236°; prstenec 1, 4. čtvrtina, 244° | 8° |
| `daiin` | prstenec 3, 1. čtvrtina, 310°; prstenec 3, 4. čtvrtina, 248° | 62° |
| `aiin` | prstenec 3, 4. čtvrtina, 260°; prstenec 4, 1. čtvrtina, 343° | 82° |

- **Osm slov kola leží i uvnitř delších slov kola,** dohromady 37 dvojic, z toho 16 na `ar`. Řetězy: `ar` v `dar`, `dar` v `kedar` a `daram`, `kedar` v `dkedar`, `daram` v `otodaram`; `aiin` v `daiin`, `daiin` v `chedaiin`. Tabulka je ve výpisu.
- **Kde stojí `dairal`:**

| kde | druh textu | poloha v řádku | začíná tím řádkem odstavec? |
|---|---|---|---|
| f57v | slovo vně kola | samo | – |
| f66r.68 | běžný text | 10. slovo z 12 | ne |
| f67v1.27 | text po paprsku | 3. slovo z 3 | ne |
| f86v6.36 | běžný text | 1. slovo z 10 | ne |
| f115v.39 | běžný text | 1. slovo z 9 | ne |

| slovo | v běžném textu | první v řádku |
|---|---|---|
| `air` | 64 | 0 (0 %) |
| `dair` | 93 | 26 (28 %) |
| `sair` | 26 | 12 (46 %) |
| `airal` | 2 | 0 (0 %) |
| `dairal` | 3 | 2 (67 %) |

- **`air` řádek nezačíná nikdy, `dair` a `sair` často.** Slovo u kola je tedy napsané v podobě ze začátku řádku, s `d` vpředu; popisky jinak začínají na `o`. Na f66r stojí hned před `dairal` skoro totéž s mezerou: `cheody dair aly dairal dolarshy dor`.
- **Stránky, kde je vzácných slov kola (jinde nejvýš dvacetkrát; je jich 17) víc, než odpovídá délce stránky, a pod nimi stránky s `dairal`:**

| stránka | oddíl | vzácná slova kola na ní | kolikrát | čekalo by se | tolik nebo víc náhodou |
|---|---|---|---|---|---|
| f68v1 | astronomie | `shes` 5× | 5 | 0,3 | 0,0 % |
| f85r2 | kosmologie | `opaiin` 2×, `okees` 2× | 4 | 0,4 | 0,1 % |
| f70v1 | zodiak | `oteeody`, `shes`, `otodal` | 3 | 0,2 | 0,2 % |
| f73r | zodiak | `opaiin` 2×, `okees` | 3 | 0,3 | 0,2 % |
| f70v2 | zodiak | `oteeody`, `sos`, `okees` | 3 | 0,3 | 0,5 % |
| f68r1 | astronomie | `daram`, `okear` | 2 | 0,2 | 1,3 % |
| f66r | text | `shes`, `dairal`, `okees` | 3 | 0,9 | 6,5 % |
| f67v1 | astronomie | `dairal` | 1 | 0,2 | 17,5 % |
| f115v | recepty | `dairal` | 1 | 1,1 | 65,9 % |
| f86v6 | text | `dairal` | 1 | 1,3 | 72,4 % |

- **f85r2** je kruh se čtyřmi postavami kolem středu, čtyřmi paprsky a textem ve čtyřech výsečích (`images/teorie/f85r2_kruh.jpg`).

Meze: bez zasazené kontroly a bez recenze. Stránky s kruhy nesou jiný druh textu (popisky, prstence) než odstavce, a kolo je taky kruhový text; shluk tedy může říkat jen „kruhové texty sdílejí slovník“, ne nic o kole zvlášť. Správná nula je jiný kruhový text knihy na místě kola; neměřeno. Pravděpodobnosti jsou z Poissonova počtu, opakování téhož slova se počítá pokaždé (f68v1 stojí na jednom slově) a stránek je přes dvě stě. U `dairal` jsou to tři výskyty v běžném textu. Polohu na skenu jsem ověřila jen u f57v; snímek pro f86v6 je určen podle odstavců.

**Soubory:** `scripts/f57v_words.py`, `data/f57v_words_run.txt`, `scripts/theory_page_figures.py`, `data/theory_page_figures_run.txt`, `scripts/f57v_contained_words.py`, `data/f57v_contained_words_run.txt`, `images/teorie/f57v_kolo_stejna_slova.jpg`, `images/teorie/f57v_kolo_slova_v_slovech.jpg`, FAKTA I64, I65, I66

### Je první čtvrtina třetího prstence zápis přepisovacího pravidla se dvěma příklady?

Hypotéza 4 RemoteFox ze [stránky analýzy](remotefox_analyza_kola.md#hypotheses-to-verify): `o d` `okeeod` a `l o` `lkeeol` jsou dva příklady jednoho pravidla, tedy `o` + `kee` + `od` a `l` + `kee` + `ol`. Starší měření (I31, I37, I38 a [zápis o těch dvou slovech](remotefox_analyza_kola.md#two-examples-of-the-rule)) stála na starším čtení položek a zčásti na rychlých počtech bez skriptu. Tady je to celé znovu s dnešním čtením kola a skriptem, na třech místech: na kole, ve slovech knihy a u volných znaků před slovem v běžném textu. Kniha se bere v šesti podobách textu, jen odstavce.

Předpověď zapsaná před prvním během: celý rám sedí jen u dvou známých položek a dva rámy vyjdou při rozdání hluboko pod 1 %; v knize takových slov není víc než náhodou; `o…od` a `l…ol` nesdílejí skoro žádný střed; volné dvojice své slovo neoblékají. **Vyšla ve třech bodech ze čtyř; středy sdílejí.**

**Výsledek:** **dva příklady jsou na kole jediné; pravidlo „značky oblékají slovo za sebou“ neplatí u žádné jiné skupiny na kole a v textu knihy vidět není. Slabé: čtení jako zápis pravidla to nevyvrací ani nepotvrzuje.** Po [recenzi](docs/pozorovani/spojeni_recenze.md) (nález 6): „nejsou náhoda“ (0,51 %) platí jen při rámu, který bere obě pořadí značek a byl ušitý na oba příklady; s jedním pořadím je příklad jeden (25,17 % a 9,29 %). Dvojčata v knize mají jen po sloučení `k`/`t`, přidaném po prvním běhu (2 %; jinak 22 %).

**Na kole.** Každá skupina značek se slovem před sebou a za sebou (značka o dvou glyfech se počítá jako dvě značky):

| prstenec | slovo před | značky | slovo za | slovo za začíná první značkou | končí oběma |
|---|---|---|---|---|---|
| 1 | `saiin` | `v` | `sa` | ne | – |
| 1 | `sa` | `l` `y` | `soeos` | ne | ne |
| 1 | `soeos` | `v` `s` `a` `r` | `okees` | ne | ne |
| 1 | `okees` | `o` `d` | `soefchees` | ne | ne |
| 1 | `soefchees` | `l` `g` | `sos` | ne | ne |
| 1 | `defo` | `f` `o` | `rkedam` | ne | ne |
| 1 | `rkedam` | `sh` | `ofol` | ne | – |
| 1 | `yty` | `s` `y` | `daiir` | ne | ne |
| 1 | `pchchy` | `a` `r` | `opaiin` | ne | ne |
| 1 | `karody` | `v` `r` | `okeey` | ne | ne |
| 1 | `okal` | `d` `o` `l` | `shkeal` | ne | ne |
| 1 | `dydas` | `o` `k` | `sher` | ne | ne |
| 3 | `shes` | `o` `d` | `okeeod` | ano | v pořadí |
| 3 | `okeeod` | `l` `o` | `lkeeol` | ano | obráceně |
| 3 | `dkedar` | `y` `f` | `aros` | ne | ne |
| 3 | `aros` | `s` `y` | `chedaiin` | ne | ne |
| 3 | `chedaiin` | `k` | `eeety` | ne | – |
| 3 | `eeety` | `x` | `deeodal` | ne | – |
| 3 | `deeodal` | `v` `o` | `tchor` | ne | ne |
| 3 | `tchor` | `sh` | `kedar` | ne | – |
| 3 | `dal` | `172` | `daiin` | ne | – |
| 3 | `daro` | `v` | `daiin` | ne | – |

Proti tomu tatáž slova rozdaná znovu mezi skupiny, stotisíckrát:

| co | skupin | sedí | které | při novém rozdání slov v průměru | tolik nebo víc |
|---|---|---|---|---|---|
| slovo začíná první značkou | 22 | 2 | `o` `d` `okeeod`, `l` `o` `lkeeol` | 1,64 | 50,53 % |
| slovo končí poslední značkou | 22 | 2 | `d` `o` `l` `shkeal`, `o` `d` `okeeod` | 1,09 | 30,09 % |
| slovo končí oběma značkami v pořadí | 15 | 1 | `o` `d` `okeeod` | 0,28 | 25,17 % |
| slovo končí oběma značkami obráceně | 15 | 1 | `l` `o` `lkeeol` | 0,09 | 9,29 % |
| celý rám: začíná první a končí oběma | 15 | 2 | `o` `d` `okeeod`, `l` `o` `lkeeol` | 0,14 | 0,51 % |

- **Celý rám (slovo začíná první značkou a končí oběma) sedí u 2 skupin z 15 a jsou to ty dvě známé.** Při novém rozdání vyjdou dva rámy v 0,51 % případů. K tomu stojí hned za sebou a mají týž střed, což rozdání nepočítá.
- **Žádná z ostatních 13 skupin slovo za sebou neobléká,** ani zčásti: první značkou začínají jen ta dvě slova (2 z 22, rozdání dá 1,64).
- **Pořadí na konci slova dělá písmo, ne značky:** `o d` končí `-od` v pořadí, `l o` končí `-ol` obráceně; `-lo` rukopis skoro nepíše (zápis I38).

Slovo před skupinou:

| co | skupin | sedí | které | při novém rozdání slov v průměru | tolik nebo víc |
|---|---|---|---|---|---|
| slovo začíná první značkou | 22 | 1 | `o` `d` `okees` | 1,28 | 75,15 % |
| slovo končí poslední značkou | 22 | 3 | `f` `o` `defo`, `s` `y` `yty`, `d` `o` `l` `okal` | 1,32 | 13,39 % |
| slovo končí oběma značkami v pořadí | 15 | 1 | `f` `o` `defo` | 0,23 | 21,07 % |
| slovo končí oběma značkami obráceně | 15 | 0 | – | 0,00 | 100,00 % |
| celý rám: začíná první a končí oběma | 15 | 0 | – | 0,09 | 100,00 % |

- **Slovo před skupinou končí její poslední značkou třikrát** (`defo` `f o`, `yty` `s y`, `okal` `d o l`); rozdání dá tolik ve 13 %. Totéž našlo I31.

**V knize.** Kdyby rám byl pravidlo písma, mělo by slov, která začínají glyfem ze svého konce, být víc, než dá náhoda:

| podoba textu | slov | první glyf je jeden z posledních dvou | při novém rozdání | odchylek | `o…od` / rozdání | `l…ol` / rozdání | středů, které nosí obojí |
|---|---|---|---|---|---|---|---|
| jak je psán | 24300 | 2090 (8,6 %) | 2204 | -4,1 (jedna je 27 slov) | 21 / 28,8 | 37 / 80,1 | 3 z 16 a 20 |
| očištěný | 23613 | 1937 (8,2 %) | 1991 | -1,9 (jedna je 29 slov) | 21 / 29,1 | 37 / 74,5 | 3 z 16 a 20 |
| opatrný řez | 20647 | 1485 (7,2 %) | 1560 | -3,1 (jedna je 24 slov) | 30 / 33,6 | 4 / 7,5 | 1 z 13 a 4 |
| volný řez | 20416 | 1646 (8,1 %) | 1699 | -2,1 (jedna je 25 slov) | 58 / 71,2 | 10 / 11,7 | 0 z 18 a 10 |
| samostatná slova | 22028 | 1631 (7,4 %) | 1706 | -3,3 (jedna je 23 slov) | 18 / 22,4 | 4 / 48,5 | 0 z 13 a 4 |
| bucket | 23392 | 2141 (9,2 %) | 2202 | -2,2 (jedna je 28 slov) | 23 / 31,2 | 47 / 85,1 | 2 z 18 a 19 |

- **Je jich o něco míň, ve všech šesti podobách** (o 1,9 až 4,1 odchylky). Rám tedy písmo obecně nepěstuje, spíš se mu vyhýbá. Jedna odchylka je 23 až 29 slov, takže zasazených asi 80 slov s rámem (0,35 % textu) by vidět bylo.
- **Oba rámy z kola jsou v textu vzácnější, než dá rozdání** (`o…od` 21 proti 28,8, `l…ol` 37 proti 80,1 v textu, jak je psán).

Sdílejí ty dva rámy středy víc než jiné dvojice rámů?

| podoba textu | volné tvary | středů `o…od` | středů `l…ol` | společných | podíl | dvojic rámů | se stejným nebo větším podílem |
|---|---|---|---|---|---|---|---|
| jak je psán | jak jsou | 16 | 20 | 3 | 19 % | 9970 | 22 % |
| jak je psán | sloučené | 12 | 18 | 6 | 50 % | 6620 | 2 % |
| očištěný | jak jsou | 16 | 20 | 3 | 19 % | 8409 | 21 % |
| očištěný | sloučené | 12 | 18 | 6 | 50 % | 6094 | 2 % |
| opatrný řez | jak jsou | 13 | 4 | 1 | 25 % | 3628 | 15 % |
| opatrný řez | sloučené | 9 | 4 | 1 | 25 % | 2530 | 17 % |
| volný řez | jak jsou | 18 | 10 | 0 | 0 % | 1359 | 100 % |
| volný řez | sloučené | 12 | 10 | 0 | 0 % | 1020 | 100 % |
| samostatná slova | jak jsou | 13 | 4 | 0 | 0 % | 2535 | 100 % |
| samostatná slova | sloučené | 9 | 4 | 1 | 25 % | 1478 | 21 % |
| bucket | jak jsou | 18 | 19 | 2 | 11 % | 6282 | 35 % |
| bucket | sloučené | 14 | 17 | 5 | 36 % | 4367 | 8 % |

Text, jak je psán, volné tvary jak jsou:

- `o…od`: `otod` 2, `oteod` 2, `oteeod` 2, `otchod` 2, `okod` 2, `otalod` 1, `opolkod` 1, `opod` 1, `opchod` 1, `olsheod` 1, `olchod` 1, `okeod` 1, `okechod` 1, `okchod` 1, `okcheod` 1, `ofshod` 1
- `l…ol`: `lcheol` 8, `lkeol` 5, `lkol` 3, `lchol` 3, `lkeeol` 2, `ldol` 2, `lshol` 1, `lsheol` 1, `lpychol` 1, `lolol` 1, `lolkeol` 1, `lkodol` 1, `lklcheol` 1, `lkeopol` 1, `lkeedol` 1, `lkcheol` 1, `lkalol` 1, `lfol` 1, `lchdol` 1, `larorol` 1
- společné středy: `k`, `kche`, `ke`

Text, jak je psán, volné tvary sloučené:

- `o…od`: `okod` 4, `okeod` 3, `okchod` 3, `opchod` 2, `okeeod` 2, `opolkod` 1, `opod` 1, `olchod` 1, `olcheod` 1, `okechod` 1, `okcheod` 1, `okalod` 1
- `l…ol`: `lcheol` 9, `lkeol` 5, `lchol` 4, `lkol` 3, `lkeeol` 2, `ldol` 2, `lpychol` 1, `lpol` 1, `lolol` 1, `lolkeol` 1, `lkodol` 1, `lklcheol` 1, `lkeopol` 1, `lkeedol` 1, `lkcheol` 1, `lkalol` 1, `lchdol` 1, `larorol` 1
- společné středy: `k`, `kal`, `kche`, `ke`, `kee`, `p`

- **V textu, jak je psán, a po sloučení volných tvarů mají oba rámy společných 6 středů z 12 a 18,** mezi nimi `kee` z kola: `okeeod` (psáno `oteeod`) stojí v odstavcích dvakrát a `lkeeol` dvakrát. Tolik sdílí jen 2 % srovnatelných dvojic rámů. Bez sloučení jsou společné 3 středy a je to běžné (22 %).
- **V podobách, které slova řežou, rám `l…ol` skoro mizí** (4 druhy slov): řez bere `l` na začátku jako zvlášť stojící znak. Dvojče tedy stojí na tom, že `lkeol` je jedno slovo.
- **Co to říká:** dvojice `okeeod`, `lkeeol` na kole je kus rodiny, kterou kniha má (`okod` a `lkol`, `okeod` a `lkeol`, `okcheod` a `lkcheol`), vždy kolem středu s vysokým znakem.

**Volné znaky v textu.** Dva jednotlivé znaky před slovem v řádku, tak jak stojí značky na kole:

| podoba textu | dvojic se slovem za nimi | slovo začíná prvním znakem / rozdání | slovo končí oběma / rozdání | celý rám / rozdání | celý rám tolik nebo víc |
|---|---|---|---|---|---|
| jak je psán | 64 | 8 / 6,3 | 2 / 2,0 | 0 / 0,7 | 100,0 % |
| očištěný | 64 | 8 / 6,4 | 2 / 2,0 | 0 / 0,7 | 100,0 % |
| opatrný řez | 187 | 18 / 13,4 | 7 / 5,3 | 1 / 2,2 | 90,9 % |
| volný řez | 191 | 17 / 17,9 | 7 / 5,7 | 1 / 2,3 | 92,1 % |
| samostatná slova | 251 | 29 / 21,5 | 5 / 5,8 | 0 / 1,1 | 100,0 % |
| bucket | 12 | 2 / 1,8 | 0 / 0,0 | 0 / 0,0 | 100,0 % |

- **Slovo za dvěma volnými znaky jimi oblečené není** v žádné podobě: celý rám 0 až 1krát, rozdání dá 0,7 až 2,3. Nahrazuje rychlý počet ze 6. 10. (57 dvojic); podle I45 navíc většina volných znaků přepisu na skenu visí na sousedním slově.

Meze: jeden list a dva příklady. Nula na kole bere slova, jak na kole jsou, takže říká jen, jak vzácné je, že dvě slova s rámem stojí právě za svými značkami, ne jak vzácné je, že taková slova na kole vůbec jsou. Sloučení `k` a `t` u středů jsem přidala až poté, co jsem ve výpisu viděla `oteeod`; 2 % je podíl mezi dvojicemi rámů, ne zkouška s nulou, a řádků v té tabulce je dvanáct. V podobách s řezem dvojče není. Pravidlo, které slovo změní k nepoznání nebo platí jen v některém stavu, tyhle počty nevidí. Bez recenze.

**Soubory:** `scripts/f57v_rewrite_rule.py`, `data/f57v_rewrite_rule_run.txt`, `images/znacky/f57v_dvojice_tvary.jpg` (kreslí `scripts/f57v_pair_shapes_figure.py`, od 10. 10. 2026 s `l m` místo `l g`), FAKTA I68

### Čtou se prstence 1 a 3 zprava doleva?

Hypotéza 3 RemoteFox ze [stránky analýzy](remotefox_analyza_kola.md#hypotheses-to-verify): „Text prstenců 1 a 3 se možná čte zprava doleva.“ Změřil agent (8. 10. 2026), výpis jsem prošla a čísla jsou z něj. „Zprava doleva“ může znamenat dvě věci a měří se zvlášť: písmena uvnitř slov jdou pozpátku, nebo jdou pozpátku položky za sebou (proti směru hodinových ručiček) a slova zůstávají, jak jsou. Text knihy se bere v šesti podobách, jen odstavce, se sloučenými volnými tvary. Vztah značek k okrajům slov sem nepatří (I68).

**Výsledek:** **ne. Písmena ve slovech pozpátku nejdou (platí). Pořadí položek proti směru hodinových ručiček šev textu nemá; že prstence nejsou text čtený pozpátku, platí, že mají pořadí po směru, je slabé.**

**Písmena pozpátku.** 48 slov obou prstenců, každé popředu a s glyfy v obráceném pořadí; buňky „popředu / pozpátku“, text, jak je psán:

| prstenec | slov | stojí v textu odstavců | má koncovku | platný tvar | pravděpodobnější popředu | bitů na slovo, popředu − pozpátku |
|---|---|---|---|---|---|---|
| 1 | 30 | 22 / 4 | 22 / 2 | 19 / 1 | 25 z 30 | +15,95 |
| 3 | 18 | 13 / 0 | 14 / 1 | 12 / 0 | 18 z 18 | +22,38 |
| 1 a 3 | 48 | 35 / 4 | 36 / 3 | 31 / 1 | 43 z 48 | +18,36 |

- **Pozpátku z nich nezbyde skoro nic:** v textu odstavců stojí 35 slov popředu a 4 pozpátku, koncovku má 36 a 3, platný tvar 31 a 1. Přes šest podob 29 až 35 / 4 až 5 a 30 až 31 / 1.
- **Model sousedních glyfů dává přednost čtení popředu u 42 až 43 slov ze 48,** o +18,36 až +20,56 bitu na slovo. Slova, která popředu nevyhrají, jsou tři palindromy (`soeos`, `sos`, `yty`) a `sa` a `defo`.
- **Kontrola se známou odpovědí:** za každé slovo kola stejně dlouhé slovo z kruhů a paprsků jiných stránek nebo z popisků, 2 000 vzorků, popředu a pozpátku. Všechny míry poznaly směr ve 100,0 % vzorků ve všech podobách, i při 18 slovech třetího prstence. Kolo leží uvnitř vzorků čtených popředu; mezi vzorky psanými pozpátku na ně nedosáhne žádný.

**Položky proti směru.** Šev mezi slovy (poslední glyf dřívějšího slova proti prvnímu glyfu pozdějšího, jak moc častěji než obvykle to tak text má; stroj z I38), po směru a proti směru. Oba prstence, rozsah přes šest podob:

| co se počítá | švů | po směru | proti směru | rozdíl | rozdíl aspoň tak velký při novém rozdání slov |
|---|---|---|---|---|---|
| slova vedle sebe | 26 | −0,20 až −0,02 | −0,37 až −0,27 | +0,17 až +0,26 | 27,0 až 55,1 % |
| slova oddělená značkami | 19 až 20 | +0,01 až +0,18 | −0,79 až −0,41 | +0,57 až +0,88 | 2,0 až 5,0 % |
| obojí dohromady | 45 až 46 | −0,07 až +0,06 | −0,55 až −0,34 | +0,37 až +0,48 | 1,4 až 3,5 % |

- **Po směru je šev kolem nuly, proti směru záporný;** rozdíl je kladný ve všech podobách a ve všech třech počítáních.
- **Nenese to pár švů:** v textu, jak je psán, je šev po směru vyšší u 26 švů ze 45, proti směru u 15, a bez kteréhokoli jednoho švu zůstává rozdíl +0,33 až +0,44.
- **U slov, která stojí hned vedle sebe, se kolo od slov rozdaných znovu neliší;** rozdíl dělají dvojice slov přes skupinu značek. To je sousedství I31 a I38, ne nezávislý důkaz pořadí.

Kontrola se stejným počtem švů: úseky jiného textu čtené popředu a pozpátku, 2 000 vzorků, a tatáž kontrola na textu se zamíchanými slovy:

| co se počítá | odkud | rozdíl pozná směr | kolo leží mezi vzorky čtenými popředu (podíl s rozdílem jako kolo nebo menším) | vzorek čtený pozpátku dá rozdíl jako kolo nebo větší | zamíchaný text „pozná směr“ |
|---|---|---|---|---|---|
| slova vedle sebe | kruhy jiných stránek | 90,2 až 91,5 % | 28,9 až 47,1 % | 0,4 až 1,6 % | 45,5 až 51,0 % |
| slova vedle sebe | řádky odstavců | 95,0 až 96,2 % | 17,8 až 32,4 % | 0,1 až 0,7 % | 51,9 až 54,0 % |
| slova oddělená značkami | kruhy jiných stránek | 86,5 až 88,9 % | 85,1 až 96,8 % | 0,0 až 0,1 % | 47,5 až 52,0 % |
| slova oddělená značkami | řádky odstavců | 92,0 až 93,6 % | 78,0 až 95,7 % | 0,0 % | 48,4 až 53,0 % |
| obojí dohromady | kruhy jiných stránek | 95,5 až 96,8 % | 68,2 až 80,6 % | 0,0 % | 45,1 až 49,4 % |
| obojí dohromady | řádky odstavců | 98,9 až 99,2 % | 47,0 až 69,1 % | 0,0 % | 51,6 až 58,3 % |

- **Kontrola prošla:** při tolika švech pozná směr v 86 až 99 % vzorků a na zamíchaném textu nepozná nic (45 až 58 %).
- **Text čtený pozpátku dá rozdíl jako kolo nejvýš v 1,6 % vzorků.** Prstence tedy nejsou text psaný proti směru.

**Okraje prstenců** (pozorování): první prstenec končí po směru slovem `saiin`, které v řádcích stojí první ve 38 až 49 % výskytů; to sedí na čtení proti směru stejně jako na smyčku se třetím prstencem (I67). Směr z okrajů neplyne.

Meze: jeden list, 48 slov, 26 a 20 švů. Obrácení je po glyfech, zrcadlení tahů se nezkouší. Šev se učí na odstavcích, kolo je jiný druh textu a jeho šev po směru je v absolutní hodnotě kolem nuly, pod mediánem kontroly. Třetí prstenec má málo míst, mezi která jde slova rozdat. O značkách to neříká nic. Předpověď agenta zapsaná před během: čtení 1 vyšlo; u čtení 2 čekal „nerozhodnuto“ a kontrolu na 60 až 80 %, kontrola vyšla silnější. Dělení švů na „vedle sebe“ a „přes značky“ a kontrolu na zamíchaném textu přidal po prvním běhu. Bez nezávislé recenze.

**Soubory:** `scripts/f57v_reading_direction.py`, `data/f57v_reading_direction_run.txt`, FAKTA I69

### Co dělá znak před řádkem s textem řádku na f66r a f49v?

Teorie 1 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md) (zadání RemoteFox 8. 10. 2026: rozkládat slova na začátek, jádro a koncovku a hledat, co znak s řádkem dělá). Změřil agent; výpis jsem prošla. Listy f66r (32 řádků) a f49v (26 řádků) mají před každým řádkem samostatný znak. Hledalo se, které části slov v řádcích u daného znaku chybějí nebo přebývají, jestli se u některého znaku jedna hodnota nahrazuje jinou, jestli řádky téhož znaku sdílejí slova, co dělá znak sám ve slovech svého řádku a řádku pod sebou a nad sebou, a na f66r totéž pro položku čtvrtého prstence, která patří slovu sloupce (I70). Nula: znaky rozdané znovu mezi řádky listu, položky mezi bloky. Šest podob textu. Kandidáti z listů se zkoušeli i na řádcích knihy s prvním glyfem řádku místo znaku.

**Výsledek:** **slabé. Tabulka „znak → co se stane“ z těch dvou listů nevychází: ze 147 měr vyšlo pod 5 % dvanáct (náhodou asi 7,4), pod 1 % jedna (náhodou asi 1,5), a nejvzácnější (0,96 %) po vynásobení počtem měr nezbyde.**

- **Kontrola říká, co by vidět bylo:** pravidlo, které u znaku se čtyřmi řádky mění koncovku všech slov, postup najde v 97 až 100 % běhů, v polovině slov ve 24 až 74 %; znak přidaný před čtvrtinu slov ve 100 %. U znaku s jedním řádkem (devět ze šestnácti znaků f66r, včetně všech číslovaných) nenajde nic nikdy. Prázdné běhy dávají 1 až 8 %.
- **Slov, která končí položkou čtvrtého prstence svého bloku, je 16 tam, kde rozdání položek mezi bloky dá 27,7** (tak málo ve 3,7 %, z obou stran 7,4 %; přes podoby 2,7 až 7,0 %). Zčásti to stojí na položce `y` u bloku `saly` (bez ní 12 proti 17,4; 15,5 %), a celé na zarovnání z I70, které neobstálo (I79). Počet „pod 5 % dvanáct ze 147“ je z oboustranných podílů, čísla u jednotlivých měr z bližšího konce; tahle míra mezi těmi dvanácti není (recenze, nález 8).
- **Řádky téhož znaku si na f66r nejsou podobnější, ale méně podobné než náhodné:** dvojic slov se stejným jádrem ve dvou řádcích téhož znaku je 50 proti 79,4 (1,3 %). Opakované znaky stojí u zvláštních řádků (`y` u řádků 1, 5, 14, 17), jednorázové u běžných řádků posledního odstavce. Čtení „znak je stav šifry“ by čekalo opak. Na f49v je to obráceně (70 proti 42,8).
- **Stejné znaky nedělají na obou listech totéž.** Slova v řádku pod znakem jím na f66r začínají častěji (25 proti 15,6; 3,4 %), na f49v nikdy (0 proti 3,5; 1,7 %). Slov končících znakem svého řádku je na f66r 18 proti 25,2 (6,6 %), na f49v 11 proti 11,7.
- **Na řádcích knihy se žádný kandidát neukázal** (patnáct kandidátů, všechno do 2,3 rozptylu, největší odchylka opačným směrem než list).
- **Stopa jen na f49v:** řádky u `r` končí na `y` všechny tři, řádky u `y` nikdy.

Meze: 32 a 26 řádků; jen sedm znaků na listu má aspoň dva řádky. Na f49v je sloupec pevná řada, takže rozdání znaků tam není úplně fér nula. První běh měl chybu v jedné míře (prázdné běhy „viděly pravidlo“ v 65 %), chytila ji kontrola; výpis je uložen jako `_run_first.txt`. Bez nezávislé recenze.

**Soubory:** `scripts/f66r_line_parts.py`, `data/f66r_line_parts_run.txt`, `data/f66r_line_parts_run_first.txt`, [poznámky](docs/pozorovani/spojeni_radky.md), FAKTA I72

### Jdou přechody v textu téhož písaře najít na kole?

Hypotéza 7 RemoteFox ze [stránky analýzy](remotefox_analyza_kola.md#hypotheses-to-verify): „sjet výstup stejného písaře a udělat statistiku přechodů, pak to zkusit najít v těch kolech … až uvidím všechny začátky slova, všechny kořeny, všechny koncovky.“ Agent udělal podklad k dívání: pro ruce 1, 2, 3 a 5 všechny začátky, jádra a koncovky s počty, přechody uvnitř slova a mezi slovy jako teplotní mapy (kolikrát častěji dvojice stojí, než dá součin četností), a tytéž mapy s osami v pořadí řady sedmnácti a v pořadí čtvrtého prstence. Stránka s obrázky: [přechody vedle kola](docs/pozorovani/spojeni_prechody.md) (86 obrázků v `images/spojeni/`).

**Výsledek:** **podklad je hotový; úhlopříčka v pořadí řady v přechodech není (slabé vyloučení, test je jen doprovod k obrázkům). U čtvrtého prstence test zasazené pravidlo nevidí ani v polovině dvojic (14,3 %), takže tam je to otevřené.**

![Ruka 1, šev a koncovka proti začátku dalšího slova](images/spojeni/mezi_r1_psan.png)

- **Kdyby šev byl „o stálý počet míst dál po kole“, ležel by přebytek na posunuté úhlopříčce.** U švu ruky 1 v pořadí řady leží na nejlepší úhlopříčce 20,5 % přebytku; tytéž znaky rozdané po řadě náhodně dají 21,7 % a tolik nebo víc v 54,6 % rozdání. V pořadí čtvrtého prstence 7,7 % proti 8,6 % (64,8 %). Ze 64 kombinací ruky, tabulky a podoby není žádná vzácnější než 11,8 %.
- **Mezi znaky řady leží jen 46 % přebytku švu ruky 1** (u rukou 2 a 3 jen 22 a 28 %): nejsilnější dvojice švu mají znak, který na řadě není (`q`, `ch`, `n`, `s`, `a`).
- **Mez testu:** zasazené pravidlo „o čtyři místa dál“ odliší číslo u řady od náhodného pořadí až od pětiny dvojic (4,4 %), u čtvrtého prstence ani při polovině.
- **Sousedé na čtvrtém prstenci jsou zčásti sousedé v písmu, ale ne u ruky, která kolo psala:** nejvýš jedno místo od úhlopříčky leží u ruky 2 14,7 % přebytku švu proti 7,2 % při náhodném pořadí (3,5 %); nesou to `r`→`a` (37,9 % pásu), `y`→`l` (16,3 %) a `l`→`k` (10,8 %); výčet, který tu stál dřív, s výpisem neseděl ([recenze](docs/pozorovani/spojeni_recenze.md), nález 5). U ruky 1 to není (45 %). Deset čísel pod 5 % z 64, nejsou nezávislá.
- **Dvojice značek vypadají jako kusy běžného písma:** uvnitř slov ruky 1 jsou asi třikrát častější, než dá součin četností (`od` 712 proti 231, `ol` 1 586 proti 460, `ar` 400 proti 146, `ok` 1 080 proti 349); na švu vyčnívají jen `o`→`l` (39 proti 4,1) a `o`→`k` (70 proti 23,8).
- **Ze 65 slov kola má 22 jádro, které ruka 1 v 8 646 slovech nepíše ani jednou** (sedm z devíti slov středu a patnáct slov prstenců 1 a 3); začátky a koncovky mají všechna běžné.

Meze: text jsou odstavce bez f57v, f66r a bez prvního řádku odstavce; ruka 5 má jen 476 slov; číslo k úhlopříčce váží políčko jeho příspěvkem k vazbě (změněno po prvním běhu, výsledek stejný). Vazby sedí na známá čísla (začátek a jádro 0,595 bitu proti D19; šev ruky 1 0,149, ruky 2 0,270). Bez nezávislé recenze.

**Soubory:** `scripts/scribe_transitions.py`, `data/scribe_transitions_run.txt`, `docs/pozorovani/spojeni_prechody.md`, `images/spojeni/`, FAKTA I74

### Jsou slova kola psaná jako odstavce, jako popisky, nebo jako texty stránek s kruhy?

Otázka RemoteFox (9. 10. 2026 večer): „pokud je celý text šifrovaný; čím je šifrovaná šifrovací pomůcka? možná ty slova na ní nejsou šifrované? nebo jsou šifrované stejně jako popisky?“ Slova kola jsou naše čtení: 65 slov (60 různých), 30 v prvním prstenci, 18 ve třetím, 7 ve čtvrtém, 9 ve středu a `dairal`. Měřila hledačka a po ní oponent. (1) Jsou to vůbec slova knihy: jak čekaný je znak po znaku před ním, podíl slov ve vzorci a podíl slov stojících jinde, proti kusům knihy o stejném počtu slov ze sedmi tříd (odstavce rukou 1, 2 a 3, popisky rukou 1 a 4, kruhy a paprsky ruky 4), proti slovům se zamíchanými znaky a proti slovům cizích jazyků psaným znaky rukopisu. (2) Kterému druhu textu jsou nejblíž: čtenář naučený na třídách knihy (nad všemi rysy slova, zvlášť nad tvarem, nad dvojicemi znaků a nad slovníkem), ve všech pěti podobách korpusu, list f57v vyňatý. Nuly: třída rozdělená napůl po stránkách a kus namíchaný ze všech tříd. Kontroly: zasazená čtvrtina a desetina neslov, kusy tříd nechané mimo učení. Oponent pustil všech devět skriptů znovu (výpisy do znaku stejné), přidal odstavce rukou 4 a 5, nulu z kusů se stejně vzácnými slovy a druhou cestu přes slova, která kniha píše jednou. Šest předpovědí je v poznámkách hledačky z doby před prvním měřením.

**Výsledek:** **platí s výhradou: slova kola jsou stavěná jako slova knihy a nejsou psaná jako odstavce rukou 1, 2, 3 a 5. Od textů ruky 4, tedy od toho, čím se v knize píše na stránky s kruhy, je odlišit nejde, a tři prstence se čtou nejčastěji jako její odstavce. „Jako popisky“ platí jen pro devět nápisů středu.**

- **Stavba slov.** 41 slov z 65 jsou přímo slova knihy. Zbylých 24 má věrohodnost dvojic znaků −3,322; stejně velké sady slov psaných jednou mají u odstavců ruky 1 −3,286 (kolo leží na 43 % jejich rozdělení), u popisků ruky 1 −3,337 (57 %), u popisků ruky 4 −3,191 (24 %); táž slova se zamíchanými znaky −5,7 až −6,3, cizí slova −7,125. Žádné z 24 slov neleží pod prahem 2,5 % slov knihy téže délky psaných jednou (nejníž `defo`, 5,9 %). Kontrola: šest zamíchaných slov z 24 pozná test v 61 až 100 %, dvě z 24 v 6 až 68 %. Celé kusy po 65 slovech: kolo −2,636 bitu, třídy knihy −2,943 až −2,120, zamíchaná −5,829, cizí −6,835; zasazená čtvrtina neslov poznána ve 100 %, desetina v 64 až 92 %.
- **Odstavce rukou 1, 2, 3 a 5.** Čtenář nad všemi rysy: kolo leží od odstavců 1,06 až 1,72 bitu na slovo a tak daleko neleží žádný z 300 kusů odstavců ruky 1, 2 ani 3 v žádné z pěti podob. Drží to i proti kusům se stejně vzácnými slovy (24 nikde jinde, 11 jinde jednou až pětkrát, 11 šestkrát až padesátkrát, 19 častěji): 0,0 % ve všech pěti podobách, u tří prstenců bez středu nejvýš 1,0 %. Odstavce ruky 5 (874 slov, z toho 495 na f57r, f66r a f66v, tedy na zbytku archu s kolem): 0,0 %. Druh textu pozná čtenář u 65 slov v 95 / 90 / 93 / 91 / 93 % (jak je psán / opatrný / volný / samostatná slova / bucket).
- **Odstavce ruky 4.** Hledačka je mezi třídami neměla (544 slov na 10 stránkách s kruhy). Když se přidají, jsou tři prstence (55 slov) řečeny jako ony: čtenář nad všemi rysy ve 3 podobách z 5, čtenář tvaru ve 4, čtenář dvojic znaků v 5. Se všemi třídami zmenšenými na 283 slov vyjde totéž v psané podobě ve 30 výběrech ze 30, v bucket podobě ve 21, v samostatných slovech v 17; v opatrném a volném řezu vyhrávají popisky ruky 4 (18 a 15 ze 30). Z 11 prostých podílů prstenců leží v rozsahu odstavců ruky 4 všech 11, popisků ruky 4 jen 8 až 9. Celé kolo od odstavců ruky 4 odlišit nejde: tak daleko leží 22,3 / 12,0 / 0,0 / 20,0 / 21,3 % jejich kusů se stejnou vzácností.
- **Strana popisku.** V kontrastu popisek proti odstavci naučeném na ruce 1 a na ruce 2 leží celé kolo dál než kterýkoli kus odstavců té ruky (0,0 % ve všech podobách, i při stejné vzácnosti). Dělá to střed: v kontrastu ruky 1 má celek náskok 53 bitů a střed sám 73, kdežto tři prstence padají v psané podobě na stranu odstavce. „Popisek“ v tom kontrastu není druh textu: stejně čte kontrast kruhový text ruky 4 se vzácností kola (86 / 71 / 67 / 56 / 62 %).
- **Po částech.** Střed (9 slov): sedm začíná na `o`, žádné nemá lavici; odstavce jsou vyloučené i při stejné vzácnosti (0,0 až 0,3 % v psané podobě, nejvýš 3,7 % v ostatních), kruh ne (5,0 / 8,0 / 0,0 / 4,3 / 9,7 %). První prstenec leží mezi odstavci a paprsky ruky 4, třetí je nejblíž jejím kruhům (odstavce ruky 4 u něj vyloučit nejde, 13 až 41 %), u čtvrtého není vyloučeno skoro nic.
- **Řetízky ve středu.** Čtyři z devíti nápisů se rozpadnou na tři a víc slov, která kniha píše samostatně. Devítice stejně dlouhých slov knihy to mají v 30,8 % (popisky ruky 1), 17,2 % (popisky ruky 4), 4,0 % (odstavce ruky 1) a 3,5 % (kruhy). Slovo losované znak po znaku je při 8 / 9 / 10 znacích řetízkem ve 20 / 28 / 36 %, takže složení z krátkých slov z toho neplyne.
- **Znak navíc.** Pravidlo korpusu pro znak navíc na začátku řádku zabere u 4 slov kola z 65 (`sos`, `ddal`, `dshdy`, `tchor`). Sady prvních slov řádků se stejnou vzácností a stejným podílem takových začátků dají 13,8 % (6,2 až 21,5 %) a tak málo jako kolo jich má 3,3 %; slova zevnitř řádků dají 7,7 %. Kolo vypadá spíš jako slova zevnitř řádků, sbírku začátků řádků test nevylučuje.
- **Co padlo.** „Popisek proti odstavci je vlastnost druhu a ruka se mezi druhy nepřenáší“: ruka se z popisků na odstavce přenáší (čtenář tvaru 72 až 81 %). „Slova kola mají tvar posledního slova řádku“: čtenář místa čte jako poslední i 37 až 54 % kusů běžného textu ruky 4.
- **Vedlejší nález o korpusu.** Kus `d` opatrného řezu existuje jen díky listu f57v: čtyřikrát stojí `l` a `d` vedle sebe v řadě sedmnácti a jednou `okal` `d` v prvním prstenci. Bez f57v je jinak řezáno 119 řádků z 38 540; 118 dělá kus `d` a jeden (`vor` na f3r) to, že znak `v` stojí jako slovo jen na kole.

Předpovědi hledačky: vyšlo, že kolo leží na všech mírách mezi slovy knihy a daleko od neslov, že nejbližší jsou texty ruky 4 a ne odstavce ruky 1 a že střed vyjde jako popisky. Nevyšlo, že u 7 a 9 slov test nepozná kus z poloviny z neslov (pozná v 92 až 100 %), a že první prstenec má tvar prvního slova řádku. Oponent čekal, že rozdíl proti odstavcům zmizí, když se srovná vzácnost slov; nezmizel.

Meze: test vidí tvar slova, ne jeho úlohu; slova losovaná znak po znaku podle dvojic znaků knihy projdou všemi mírami, takže ani otevřený text psaný soustavou, která ta pravidla drží, by nerozeznal. Čtyři čtenáři a pět podob čtou tatáž slova a nejsou to nezávislá potvrzení. Kruhy, paprsky i jejich popisky psala skoro jen ruka 4: z kusů knihy řečených „odstavce ruky 4“ je odstavci jen 51 až 73 %, rukou 4 je 65 až 89 %, čte se tedy hlavně ruka, a jestli za tím je písař, nebo oddíl knihy, test nerozliší. Že kolo psala ruka 1, je z hlavičky přepisu a ověřené to není. Slova kola jsou naše čtení (značky nejsou slova). Chyby v kódu hledačky, které oponent našel a které výsledek nemění: kontroly složené z řádků knihy vynechávají z počtů jen první stránku kusu, takže sloupec „stojí jinde“ u zasazených kusů ve výpisu `b_not_words_run.txt` je špatně; práh poplachu „neslovo“ je práh popisků ruky 1. Obrázek hledačky `druh/kolo_druh.png` nemá třídu odstavců ruky 4 a na stránku nepatří.

**Soubory:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/` (`wheel_kind.py`, `b_not_words.py`, `c_kind.py`, `d_contrasts.py`, `e_rates.py`, `f_position.py`, `h_check.py`, `i_transliteration.py`, `j_rings.py` s výpisy, `poznamky.txt`), oponent `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/druh/oponent/` (`o1_rarity.py` až `o13_first_page.py` s výpisy, `poznamky.txt`), obojí shrnuté v `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/vysledek.json`, FAKTA I88

### Z čeho jsou slova, která stojí jen na kole, a kde na kole stojí?

Druhá půlka téže otázky RemoteFox (9. 10. 2026): jestli jsou slova, která stojí jen na kole (24 z 60 různých), otevřený text psaný jinak, a jestli kolo nenese vedle sebe dvojice „otevřený tvar a zašifrovaný tvar“. Měřila hledačka a po ní oponent. (1) Stavba: podíl slov ve vzorci, model sousedních glyfů v bitech na krok a skládání slova z jednotek knihy, proti stejně dlouhým slovům, která kniha píše jednou (odstavce, popisky, kruhy, odstavce ruky 1). (2) Místa: po prstencích, po čtvrtinách, střídání s běžnými slovy a místo u skupin značek; nula jsou tatáž slova rozdaná po prstenci znovu. (3) Sousední dvojice slov: pořadí tříd znaků, posun po řadě sedmnácti, značky mezi slovy jako záměna nebo posun, podoba v glyfech. Kontroly: příměs slov s přeházenými glyfy, příklady zasazené do čtvrtiny dvojic, zasazený tah ke značkám. Oponent pustil všech šest skriptů znovu (stejné výpisy až na pět řádků), napsal model glyfů podruhé, přidal latinu psanou znak za znak, nulu, která drží délku slova, čtení přepisu místo našeho a opravu na počet zkoušených pohledů. Předpovědi jsou v poznámkách hledačky z doby před prvním během; dvě z nich slepé nebyly.

**Výsledek:** **platí: slova, která jsou jen na kole, se pořadím glyfů neliší od slov, která kniha píše jednou, a otevřený text psaný znak za znak to není. Slabé: tahle slova stojí na prstencích 1 a 3 u skupin značek, a stojí to na čtení `vs`, `yf` a `vo` jako značek. Dvojice „otevřený tvar a zašifrovaný tvar“ nevyšla: sousední slova nemají žádný ze tří zkoušených stálých vztahů.**

- **Stavba.** Do vzorce slova sedí 6 z 24 (0,250; stejně dlouhá slova odstavců psaná jednou mají medián 0,250). Model sousedních glyfů: kolo 3,390 bitu na krok; stejně nebo výš leží 11,9 % losů odstavců, 66,9 % popisků, 32,2 % kruhů a 39,9 % odstavců ruky 1; se dvěma glyfy zpět 7,2 / 52,9 / 23,4 / 24,9 %. Ke kterému druhu textu mají nejblíž, z 24 slov říct nejde.
- **Kontrola.** Čtvrtinovou příměs slov s glyfy v náhodném pořadí pozná test v 91 až 95 %. Slova, která latinský herbář (Egerton 747) píše jednou, psaná znaky knihy znak za znak, mají 7,26 bitu na krok a test je hlásí už místo desetiny slov (dvě tři z 24) v 62 až 66 % případů, místo čtvrtiny v 96 až 98 %.
- **Písmo.** Z řady sedmnácti je 58,9 % glyfů 60 slov kola, zbytek dělají `a`, `e`, `s`, `ch` a `ii`. Losy 65 jednotek dají u odstavců ruky 1 52,3 až 63,5 % (medián 58,0), u kruhů 52,8 až 62,5 % (57,6), u popisků 61,9 až 70,6 % (66,4). Že v žádném slově nestojí znak, kterým kniha nepíše, je dáno čtením: `vs` a `vo` čteme jako značky.
- **Podíl slov, která nestojí nikde jinde.** Prstence 17 z 50 (34,0 %); odstavce medián 14,6 % (ruka 1 17,0 %), kruhy jiných stránek 24,0 až 25,5 % (stejně nebo víc 4 z 36 oken), popisky 38,5 % (ruka 1 45,2 %, ruka 4 40,0 %, ruka 2 24,6 %). V textu, jak je psán, je to překryv; po řezu na samostatná slova (21,8 % proti nejvýš 17,3 % u 33 oken) a v bucket podobě (28,3 % proti 26,5 %) leží prstence nad kruhy. Celé kolo (24 z 60) nad kruhy vynáší deset dlouhých slov středu: okno kruhů s deseti stejně dlouhými jednotkami dosáhne 40,0 % ve 4,2 až 7,8 % případů.
- **Tvar slov prstenců.** Začátek `o` a vysoký znak 27,1 % (popisky 31 až 58 %), konec `-y` 25,0 % (29 až 56 %), konec `-ey` 10,4 % (0 až 10 %), znaky řady 55,3 % (61 až 72 %); uvnitř kruhů leží prstence na všech pěti mírách. Tvarem jsou to slova kruhů, ne popisky.
- **Střed.** Ze 7 nápisů, které jsou jen na kole, sedí 2 do vzorce (`okeely`, `ocfhor`) a 5 jde rozložit na slova stojící samostatně (`ot odar am`, `opar air dl y`, `otar daly`, `aral ar ar`, `ar kal dy`). Stejně dlouhá slova knihy psaná jednou jdou tak rozložit v 59 až 68 %; 7 ze 7 má 3,2 až 5,5 % losů a se čtením přepisu (`otodara[g:m]`, `ara?arar`) je to 5 ze 6. „Sedm vlastních slov z deseti“ dělá délka: tolik má 50,3 % losů stejně dlouhých popisků.
- **Tvary, které se složit nedají.** Ze 17 slov prstenců, která jsou jen na kole, se 7 nedá složit z nejvýš tří jednotek, které kniha píše aspoň dvakrát (`soeos`, `soefchees`, `defo`, `rkedam`, `pchchy`, `eeety`, `deeodal`; stejně nebo víc 0 až 4 % losů). Stojí to na tom prahu: když článkem smí být každá jednotka knihy, zbydou 3 ze 17 a tolik má 22 až 40 % losů.
- **Místa.** První prstenec 11 z 30, třetí 6 z 18, čtvrtý 0 ze 7, střed 7 z 9, vně 0 z 1. Je to hlavně délka slov: slova o sedmi a více glyfech jsou vlastní 7 z 9, ať stojí kde chtějí, a mezi stejně dlouhými slovy vyjde táž nerovnost v 6,0 % rozdání. Po čtvrtinách nic (4 ze 14, 5 z 12, 4 z 15, 4 ze 14; 88,7 %), střídání s běžnými slovy taky ne (změn 22 proti 22,9).
- **U skupin značek.** Slovo, které kniha nemá, stojí hned před skupinou značek 12krát z 21 (rozdání 7,35; 0,5 %; rozdání jen uvnitř čtvrtiny 2,4 %; nejmenší z šestnácti zkoušených pohledů má rozdané kolo tak malý ve 3,5 %), hned za ní 9krát z 21 (24,6 %), aspoň z jedné strany má značky 15 takových slov ze 17 (rozdání 11,65; 2,7 %). Rozdíl „před“ minus „za“ dá rozdání v 15,1 %. S `vs`, `ar`, `yf` a `vo` jako slovy je před značkami 9 z 18 (17,4 %), v dělení přepisu 9 z 20 (23,0 %). Tah ke značkám s poměrem šancí 6 by test viděl v 94,2 %, s poměrem 3 v 59,8 %.
- **Sousední dvojice.** Mezi 31 dvojicemi vedle sebe, 21 přes značky a 9 nad sebou má stejné pořadí tříd znaků jen `okal` `okal`; stálý posun po řadě nemá žádná; značky jako záměna nebo posun slovo před nimi slovu za nimi nepřiblíží (−1, −2, −5 proti rozdání −0,39, −0,56, −4,00). Příklady zasazené do čtvrtiny dvojic test pozná v 79 až 100 %. Dvojic „slovo, které kniha nemá, vedle slova, které má“ není víc než po rozdání (11 z 31 proti 12,9; 11 z 21 proti 10,0; 2 z 9 proti 4,1).
- **Podoba sousedů.** Sousední slova prstenců 1 a 3 jsou si v glyfech podobnější než táž slova rozdaná (48 sousedství 11,34 proti 8,73; 2,0 %; po opravě na 48 pohledů 4,3 %), ať mezi nimi značky stojí, nebo ne (přes značky 2,7 %, vedle sebe 17,8 %). Stejně malého podílu dosáhnou 4 z 57 kruhových textů knihy.
- **Osamělý znak, kterým kniha nepíše.** Ze čtyř míst (`v` dvakrát, `x`, 172) mají tři na obou stranách slova se stejnými prvními dvěma glyfy (rozdání 0,03 %, uvnitř čtvrtiny 0,33 %). Dvě z nich jsou spoj prstenců přes čáru začátku, dvě leží v jednom hloučku slov na `da-`, a v dělení přepisu zbydou 2 ze 4.
- **Staženo.** Čtení hledačky, že úsek slov mezi dvěma skupinami značek je řádek knihy: oporu nemá, vyvrácené není (okraj kola je silnější než okraj řádku knihy jen s `vs`, `ar`, `yf`, `vo` jako značkami).
- **Korpus.** `unglued.manuscript_cutter()` se učí ze všech lokusů přepisu včetně f57v. Koncové `d` je kusem jen díky pěti místům kola: zvlášť za týmž zbytkem stojí s kolem 9krát z 98 (9,2 %), bez kola 4krát z 93 (4,3 %), práh je 5 %. Bez f57v má řez 101 kusů místo 102 a 115 řádků z 37 975 řeže jinak.

Předpovědi hledačky: vyšlo, že vlastní slova leží uvnitř rozsahu slov psaných jednou, že střed jsou řetězy a prstence krátké tvary, že po čtvrtinách nic není a že sousední dvojice stálý vztah nemají. Nevyšla síla testů (podíl ve vzorci je slabší míra, model glyfů silnější, než čekala) a nepředpověděla slovo před značkami.

Meze: 24 slov na jednom listu. Čtení kola vstupuje do měr, které mají pravidelnost slov teprve zjistit: `aralarar` je zvoleno podle toho, co písmo píše častěji, `saly` a `saiin` jsou spojená, protože stojí jinde v knize, a `vs`, `yf`, `vo` jsou značky z rozhodnutí čtení. Padly jen tři tvary vztahu mezi sousedy, zasazené přesně a od čtvrtiny dvojic výš; dvě tři dvojice (`okeeod` a `lkeeol`) a převod, který změní délku i třídy znaků, test nevidí. Chyby v kódu, které oponent našel, žádné číslo nemění (pořadí shodných sousedů ve výpisu není opakovatelné; meze u 16 až 46 úseků jsou nejmenší a největší hodnota; „smíšená dvojice“ má ve výpisu dva významy).

**Soubory:** `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/` (`structure.py`, `places.py`, `pairs.py`, `line_edges.py`, `endings_at_edges.py`, `material.py`, `figure.py` s výpisy, `poznamky.txt`), oponent `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/stavba/oponent/` (`build_check.py`, `context_check.py`, `own_share_check.py`, `labels_check.py`, `places_check.py`, `pairs_check.py`, `rest_check.py` s výpisy, `poznamky.txt`), obrázek `images/teorie/f57v_vlastni_slova_u_znacek.jpg`, FAKTA I89

### Je sloupec slov na f66r latina přepsaná znak za písmeno?
Otázka RemoteFox (12. 10. 2026): kdyby list byl ukázka, jak se šifruje, stála by vlevo otevřená slova nějakého jazyka v latince, jen přepsaná do písma knihy. Sudoku: patnáct slov sloupce (14 různých znaků, glyfy podle `lines.GLYPHS`), záměna znak → písmeno jedna ku jedné, každé slovo musí být ve slovníku jazyka (texty skupiny v `data/period`, četnost aspoň 2; u latiny `u` = `v`, `i` = `j`), nejvýš dvě slova mimo slovník. Řešič bere vždy slovo s nejmíň kandidáty při současném přiřazení, takže řešení najde v sekundách a neexistenci vyvrátí vyčerpáním. Nula: 19 patnáctic různých slov odstavců stejných délek. Kontrola: 9 až 10 patnáctic slov slovníku pod náhodnou záměnou. 19 jazyků: latina, stará francouzština (`ofr`, doplněná 12. 10. odpoledne), střední francouzština, francouzsko-italská, okcitánština, stará čeština, středohornoněmčina, raná nová němčina, středověká i pozdější italština, benátština, severoitalština, lombardština, kastilština, aragonština, katalánština, portugalština, střední angličtina, střední nizozemština.

**Výsledek:** **ne.** V sedmnácti jazycích nedá žádná záměna 13 a víc slov z 15; v kastilštině a aragonštině (největší slovníky, 51 a 33 tisíc slov) sloupec 13 z 15 dá (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), dvěma záměnami, které se neshodují skoro v ničem. Nula: 0 z 19 ve všech jazycích, u kastilštiny 1 ze 150 a u aragonštiny 0 ze 150 ve větším běhu. Kontrola: 15 z 15 ve všech patnácticích všech jazyků. Meze: jen záměna jedna ku jedné (ne zkratky, ne víc znaků za písmeno, ne homofony), stará francouzština v korpusu není, čtení sloupce podle přepisu ZL. První běh (12. 10. ráno) měl řešič s pevným pořadím slov a stropem uzlů, který se v nule a kontrole hlásil jako nález; čísla tady jsou z opraveného běhu.

**Soubory:** `scripts/f66r_column_latin.py`, `data/f66r_column_latin_run.txt`, `scripts/f66r_column_languages.py`, `data/f66r_column_languages_run.txt`, `data/f66r_column_languages_ofr_run.txt`, `data/f66r_column_bignull_castilian_run.txt`, `data/f66r_column_bignull_aragonese_run.txt`, FAKTA I92

### Je řada abeceda po pořádku a zobáček prstence 4 nastavení?
Tři čtení kola jako Albertiho kotouče (RemoteFox, 12. 10.): (1) řada je latinská abeceda po pořádku s libovolným začátkem (23 písmen), prstenec 4 jsou znaky šifry a znak se čte jako písmeno řady nad ním, pro každé natočení vnitřního kola (720 po půl stupni) a každý začátek; sady slov: sloupec f66r, první prstenec ve dvou půlkách, třetí prstenec, čtvrtý se středem (rodina `a` jako znak, `p` = `f`); míra: kolik slov sady je ve slovníku (latina, stará čeština, středohornoněmčina, středověká italština, kastilština). (2) Po každém slově se zobáček `v` prstence 4 postaví pod poslední znak slova (`aiin`/`ain` = 169, `ar` = `r`) a další slovo se čte jako místa řady nad jeho znaky; míra: index koincidence výstupu proti nastavení náhodným slovem téže stránky, čtyři kopie řady a „nejbližší“, mapování po úhlech i políčko proti políčku, políčka z prstence 4 i z prstenců 3 a 4; kontrola: text zašifrovaný tímtéž strojem. (3) `v` pod písmeno v řadě a `vo` prstence 3 ukazuje na prstenec 1: co se píše, je celá položka, její kraje, nebo značka; míra: pokrytí slov f66r a knihy proti ostatním kruhovým textům knihy jako prstenci 1.

**Výsledek:** **ne, ve všech třech.** (1) Sloupec nejvýš 5 až 6 z 15, kusy kola 2 až 8 (nula 1 až 6, kontrola 11 až 15); a 9 slov sloupce z 15 se přes prstenec 4 přečíst nedá, protože na něm nestojí `al`, holé `a`, `q`, `ch`, `sh`. (2) Index koincidence rukopisu je na nule na tři desetinná místa (f66r 0,090 až 0,124 proti nule 0,086 až 0,135; ruka 1 10 481 slov 0,079 až 0,114 proti 0,078 až 0,121), kontrola 0,15 až 0,24; čitelných 78 až 85 % znaků. (3) Celá položka pokryje 3,4 % slov listu, kraje 37 %, jiné kruhy knihy jako prstenec 1 dají medián 5,4 % a 41 %; prstenec 1 je v knize poslední z 26. Meze: nastavovalo se jen `v` prstence 4; prohození `v` a `vo` mění jen, které písmeno trefí kterou položku, bez otevřeného textu nerozlišitelné; znak s víc místy na prstenci 4 čten pevně jako nejnižší místo.

**Soubory:** `scripts/f66r_wheel_alphabet.py`, `data/f66r_wheel_alphabet_run.txt`, `scripts/f57v_index_setting.py`, `data/f57v_index_setting_run.txt`, `data/f57v_index_setting_34_run.txt`, FAKTA I93

### Jsou páry značek záměna, kterou je vidět ve slovníku?
RemoteFox: značky jsou rewrite rules, pravidlo je pár a nahrazená strana v textu není. Pro dvojici znaků na kraji slova (první znak, poslední znak) se vzaly zbytky slov, se kterými každý kraj v knize stojí, a překryv obou množin proti tomu, co dá nezávislost (z-skóre), pro všech 153 dvojic z 18 nejčastějších krajových znaků; odstavce všech rukou, 7 003 různých slov, bez slučování. Dva podpisy: překryv pod očekáváním = kraje se nikdy nepotkají na témže zbytku (úplná náhrada, jako `b` a `n`); nad očekáváním = oba kraje na týchž zbytcích (stavová záměna, jako `okeey lkeey`). Rychlý test na f66r: u každého slova listu tvar s druhým krajem páru a jestli ho kniha má.

**Výsledek:** **páry z kola jsou dvojího druhu, a nejsilnější komplementární dvojice z kola nejsou.** Vpředu: `o d` (3. nejkomplementárnější ze 153, z −7,0) a `o k` (8., −4,8) se na zbytcích nepotkávají; `l o` (+5,5) a `y f` (+5,8) se střídají. Vzadu: `l m` (+15,9, 143. ze 153) a `o d` (+15,0) se střídají nejsilněji (`dal`/`dam` 84×, `al`/`am` 73×, `cheo`/`ched` 17×), `s y` a `l o` slabě komplementární. Nejkomplementárnější v knize vůbec: `o`/`q` vpředu (−17,7, jen `qo`) a `y` proti `n`, `r`, `l`, `m` vzadu (−32 až −15, koncovka na `y` proti rodině `a`). Na f66r: `l o` má protějšek v knize u 29 slov ze 41 (`lkeedy`→`okeedy` 105×), `o d` u 17 z 53 a vzácný, `l m` vzadu u 21 z 30. Meze: míra nerozliší náhradu od stavby slova (po `o` stojí vysoký znak, po `d` rodina `a`); `v`, 169 až 172 mezi krajové znaky nepatří.

**Soubory:** `scripts/mark_pairs_inverse.py`, `data/mark_pairs_inverse_run.txt`, FAKTA I94

### Jde čtvrtina kola po řádku dopředu?
RemoteFox (12. 10. 2026): stav pomůcky není políčko, ale čtvrtina; v jedné čtvrtině se bere cokoli, co tam leží. Na prstencích 1 a 3 stojí za čárou začátku slova s `e` a před ní slova s `a` (pokus 27, hypotéza 7). Každé slovo knihy dostalo třídu: E (glyf `e`, bez rodiny `a`), EA (obojí), A (rodina `a` bez `e`), N (nic, vynecháno); pořadí E < EA < A jako prstence od čáry dokola. Uvnitř řádku (bez prvního a posledního slova) podíl kroků dopředu nebo na místě a zvlášť čistě dopředu proti čistě zpět; nula: slova přeházená uvnitř řádku, a nula držící šev (prohození jen mezi místy se stejným prvním a posledním glyfem); kontrola: řádky z chůze E → EA → A s pětinou šumu. Pak rozhodnutí místo, nebo stav: nula, která drží místo slova v řádku (prohození mezi řádky jen na stejné pozici).

**Výsledek:** **slabě ano, ale je to místo v řádku, ne stav.** Z kroků, kde se třída mění, jde dopředu 53,4 % (nula 50,0 ± 0,3 %, z +11; ruka 1 56 %, ruka 2 52,5 %, ruka 3 53 %, z +5 až +7), v obou půlkách řádku i bez posledních tří slov, i proti nule držící šev (z +13,5); kontrola 92 %. Podíl slov s `a` roste po řádku plynule od druhého slova (A 33 % na místě 1, 52 % na předposledním; E 60 % → 43 %). S nulou, která drží místo v řádku, náklon zmizí (z −2,0 až +0,9 u všech rukou, od začátku i od konce): třída slova závisí na jeho místě v řádku, ne na slovech před ním. Čtvrtina se tedy, je-li to kolo, posouvá počtem slov (jedno cvaknutí na slovo, návrat na začátku řádku), ne obsahem; od zvyku ruky při plnění řádku to tahle míra nerozliší. Meze: třídy jsou hrubé (rodina `a` a glyf `e`), stání na místě nese ozvěnu sousedů (z +5), varianta s lavicí jako `e` dává totéž.

**Soubory:** `scripts/quarter_walk.py`, `data/quarter_walk_run.txt`, `scripts/quarter_walk_position.py`, `data/quarter_walk_position_run.txt`, FAKTA I95

### Jde s místem v řádku i počet `e` a smyčka vysokého znaku?
Když je čtvrtina místo v řádku (I95), má s ním jít i to, co třetí prstenec ukazuje jako řadu: počet `e` (3 3 2 2 1 0) a smyčka vysokého znaku (`k`, `f` jedna, `t`, `p` dvě; na prstencích jde `k` první a `t` druhé). Pro každé místo v řádku od začátku (1 až 8, první slovo vynecháno) a od konce (−2 až −9) průměrný počet `e` ve slovech, která `e` mají, a podíl dvou smyček mezi slovy s vysokým znakem; nula slova přeházená uvnitř řádku, z-skóre po místech a spád mezi prvními a posledními třemi místy. Řádky s devíti a více slovy, ruce 1, 2, 3. Kontrola: jen `k` proti `t`, bez `p`/`f`, bez prvních řádků odstavců, a zvlášť uvnitř slov s `e` a uvnitř slov s `a`.

**Výsledek:** **počet `e` ne, smyčka ano.** Počet `e` po řádku skoro neklesá (1,42 → 1,37, spád z +2,2; s lavicí za dvě `e` z +5,5, hlavně druhé slovo řádku). Podíl dvou smyček roste od 30 % na druhém slově k 44 až 45 % u konce (spád z −9,9 od začátku, +8,3 od konce), u všech rukou (ruka 1 z −3,7, ruka 2 −3,9, ruka 3 −10,3). Kontrola drží: jen `k` proti `t`, bez `p`/`f` a bez prvních řádků: `t` 27 % na místech 1 až 3 a 38 % na 6 až 8 (z −8,9), uvnitř slov s `e` 24 → 34 % (z −6,5), uvnitř slov s `a` 25 → 38 % (z −5,3). Volba `k`/`t`, kterou B2 vedla jako volnou (rám slova, sousedé ani písař ji nepředpoví), tedy jde s místem slova v řádku, nezávisle na třídě slova. Sedí to na pořadí smyček na prstencích (třetí prstenec poprvé s `k`, podruhé s `t`; `t`/`p` v prvním prstenci v jednom oblouku) líp než spád `e` → `a`. Meze: míra je spád po místech, ne tvar řady; jestli jde o kolo cvakané po slovech, nebo o zvyk ruky, to neodliší; `p`/`f` vyloučeny jen v kontrole.

**Soubory:** `scripts/line_position_profile.py`, `data/line_position_profile_run.txt`, FAKTA I96

### Jsou slova na prstencích kola jazyk přepsaný znak za písmeno?

Totéž sudoku jako u sloupce (RemoteFox 12. 10.: „to samé pro slova z kola, s tím, že dovolujeme nějakou chybovost“), pět sad: sloupec f66r (15), prstenec 1 v půlkách (15 a 14), prstenec 3 (17), prstenec 4 se středem a `dairal` (17); čtyři čtení znaků (jak je psáno; `sh` = `ch`; rodina `a` jeden znak; lavice `ch` = `ee`, `sh` = `eye`); deset jazyků včetně staré francouzštiny; nejvýš pětina sady mimo slovník. Nula: 10 sad různých slov knihy stejných délek v glyfech (slabší než nula středu, která drží délky po přečtení).

**Výsledek:** **ne.** Prstenec 3 a prstenec 4 se středem nedají 14 ze 17 v žádném jazyce a čtení (80 kombinací). Prstenec 1 jen druhá půlka, čtrnáct krátkých slov (`ddal yty daiir otey dal okal`): 11 až 13 ze 14 ve staré češtině, mhg, enhg, italštině, okcitánštině, `frm` a kastilštině, a nula to dá ve 2 až 8 sadách z 10 (`frm` 0 z 10, kastilština 1 z 10). Sloupec pod čtením „rodina `a` jeden znak“ viz [střed](#je-osm-napisu-ve-stredu-kola-jazyk-prepsany-znak-za-pismeno); u `ofr` ho dá i nula s délkami po přečtení ve 3 sadách ze 100.

**Soubory:** `scripts/f66r_wheel_languages.py`, `data/f66r_wheel_languages_run.txt`, `data/f66r_wheel_languages_ofr_run.txt`, FAKTA I98

### Je osm nápisů ve středu kola jazyk přepsaný znak za písmeno?

RemoteFox (12. 10. odpoledne): slova na prstencích můžou být šifrovací slova beze smyslu, ale střed může být návod. Osm nápisů přechodového grafu (`otodaram`, `oparairdly`, `otardaly`, `aralarar`, `okeely`, `ocfhor`, `arkaldy`, `olkeedal`) zvlášť, šest čtení znaků (jak je psáno; `sh` = `ch`; rodina `a` jeden znak bez a s `sh` = `ch`; lavice `ch` = `ee`, `sh` = `eye` bez a s rodinou `a`), deset jazyků včetně staré francouzštiny, sudoku jako u sloupce, nejvýš dva nápisy mimo slovník. Nula: 100 osmic různých slov knihy se stejnými délkami **po přečtení** (slovo bohaté na rodinu `a` se tím čtením zkrátí a krátká slova sedí na každý slovník). Kontrola: 10 osmic slov jazyka pod náhodnou záměnou.

**Výsledek:** **ne.** V žádné z 60 kombinací jazyk × čtení nedá záměna 6 z 8. Nula 0 ze 100 ve 49 kombinacích, nejvýš 15 ze 100; kontrola 10 z 10 všude. Vedlejší zjištění ze sloupce f66r pod čtením „rodina `a` jeden znak“: 12 z 15 ve všech jazycích (latina, stará čeština, italianmed, `frm`, `ofr`; italština a mhg 14, enhg 15), ve staré francouzštině 17 záměn ve čtyřech nesouvisejících rodinách (`lot mal pot dit` i `met ara som vet`), a nikdy nesedí `ykeol`, `qotesy`, `sals`: krátká slova z krajů (`o a ar al r s y l d q f`) sedí na každý slovník, slova s `k`, `t`, `e` ne. Není to jazyk, je to délka slov po tom čtení.

**Soubory:** `scripts/f57v_centre_languages.py`, `data/f57v_centre_languages_run.txt`, `data/f66r_wheel_languages_ofr_run.txt`, FAKTA I97

### Je písmeno navíc na začátku řádku totéž co poslední znak slova před?

RemoteFox 12. 10.: na f49v a f76r je znak před řádkem napsaný zvlášť, v textu je přilepený na první slovo, a je tam proto, aby bylo čím nastavit kolo. Když ano, má o prvním znaku základu říkat totéž, co poslední znak slova před říká o slovu dalším uvnitř řádku. Tabulka švu (poslední glyf → první glyf dalšího slova, uvnitř řádků) naučená na textu a vyzkoušená na dvojicích (písmeno navíc, první glyf základu); bity ušetřené na dvojici (`part_attention.gain`). Stropy: tabulka z půlky dvojic navíc na druhé půlce, šev z půlky na půlce. Nula: písmena navíc přeházená, 200×. Po jazycích A a B. Totéž pro výslovné znaky f49v (20 dvojic) a f76r (9).

**Výsledek:** **zčásti.** Šev na dvojicích navíc ušetří 0,24 bitu (A) a 0,36 (B), nula −0,11 a −0,09, strop z písmen navíc samých 0,51 a 0,62. Směr je stejný (po `s` přijde `a` nebo `o`, po `o` `l`, po `d` v B `a`), ale tabulka navíc je ostřejší a **po písmenu navíc nikdy nestojí `q`** (šev po `-y` dává `q` v 33 %, navíc `y` v 0 %; `y` navíc stojí před `ch`, `k`, `t`). Obráceně šev z písmen navíc předpovědět nejde (−0,32 a −1,21). Na f49v znak před řádkem první znak řádku nepředpovídá vůbec (−0,13, nula −0,12; 20 dvojic), na f76r slabě (0,08, nula −0,6; 9 dvojic). Sloupec f66r se takhle spárovat nedá (znaky 16 až 40 nestojí po jednom před řádky).

**Soubory:** `scripts/line_start_seam.py`, `data/line_start_seam_run.txt`, FAKTA I99

### Vyrábí některé nastavení kola podle znaku slovo vedle něj?

RemoteFox 12. 10.: constraint solver nad páry (znak, slovo vedle), který vyřazuje teorie nastavení. Páry: f49v (20), f76r (9), f66r (32, čtení RemoteFox), kolo (poslední značka skupiny a slovo za ní, 19), z knihy písmeno navíc a základ (A 751, B 1456) a vzorek švu (2 × 800). Teorie = kde A stojí (opis řady 1 až 4, prstenec 4) × proti čemu B (`v4`, `vo`, čára začátku, bez otočení) × co se čte (prstenec 1 pod `v4`/`vo`/`v3`, prstenec 3 pod čárou nebo pod A, proti A) × geometrie (nejbližší, okno ±12°, čtvrtina) × rys slova (první glyf, poslední, začátek, koncovka, první glyf jádra); 825 konzistentních. Trefa = rys slova se shoduje s rysem čtené položky; nula slova přeházená mezi znaky zdroje (100×); kontrola páry vyrobené jednou teorií. Druhá nula pro teorie, které na knize vyšly: položky čteného prstence přeházené po místech (100×).

**Výsledek:** **ne.** Kontrola: zasazená teorie první, 60 z 60, z +14; ale 76 teorií má na kontrole z ≥ 3, protože „otoč B na A a čti pod B“ je totéž co „čti, co stojí proti A“, prostor je zdegenerovaný. Listy a kolo: nejlepší z f49v +3,4, f76r +3,4, f66r +3,2, kolo +3,8 při 825 teoriích (trefy 3 z 19, 1 z 5, 4 z 25, 4 z 15), tedy náhoda. (První běh měl tři z pěti rysů mrtvé, `word_parts.parts` chce tuple glyfů; opraveno a přepočítáno, obraz stejný.) Kniha: písmena navíc dávají z až +12 (prstenec 4, čára, prstenec 1 pod `v4`: 247 tref z 1320 proti 143), ale proti kolu s přeházenými položkami jen z +1,3 až +3,0 s rozptylem ±30 až 85: trefy dělá `s` → `okal` a `d` → `aiin`, tedy tabulka písmene navíc (E14), kterou vyrobí kterákoli položka se správným prvním glyfem. Nastavení kola v tomhle prostoru slovo vedle znaku nevyrábí.

**Soubory:** `scripts/wheel_pair_solver.py`, `data/wheel_pair_solver_run.txt`, `scripts/wheel_pair_solver_null.py`, `data/wheel_pair_solver_null_run.txt`, FAKTA I100

### Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?

RemoteFox 12. 10.: „možná to skáče po čtvrtinách a zároveň po úhlech otáček“; původní teorie Mealyho stroj. Stav slova = třída podle obsahu čtvrtin (E, EA, A, N jako cyklus), krok mezi sousedními slovy = stání, k sousedovi dopředu, naproti, zpět. (1) Podíly druhů kroků proti řádkům s přeházenými slovy (100×). (2) Mealy nebo Moore: bity na slovo při předpovědi prvního glyfu slova z vlastní třídy (Moore), z třídy a třídy slova před (Mealy), z posledního glyfu slova před (šev), z třídy a švu, ze všeho; půlky řádků. (3) Jemný posun: podíl `t` proti `k` podle místa v řádku a podle místa v běhu stejné třídy, a obojí naráz. Ruky 1, 2, 3 a všechny.

**Výsledek:** **ne.** (1) Druhy kroků se od nuly liší o 1 až 2 body (stání z +4,5 až +4,9, dopředu z −2 až −6, naproti ruka 2 +4,7 a ruka 3 −4,8): žádná sada skoků z nápisů, rukou ani pohledů. (2) Třída 0,19 až 0,24 bitu, šev 0,11 až 0,23, třída + šev 0,28 až 0,46, se třídou slova před navíc 0,27 až 0,44: třída slova před nepřidá nic nad šev; co vypadá jako Mealy, je šev. Slovo je výstup stavu a posledního znaku slova před, ne přechodu. (3) `t` roste s místem v řádku (všechny ruky 0,29 → 0,39), s místem v běhu třídy ne (0,35, 0,34, 0,35, 0,38) a při pevném místě v řádku běh nic nemění: posun se při změně třídy nenuluje, hrubý stav a jemný posun jsou nezávislé.

**Soubory:** `scripts/quarter_graph_walk.py`, `data/quarter_graph_walk_run.txt`, FAKTA I101

### Je některý text stranou jen jazyk přepsaný znak za písmeno, bez šifry?

RemoteFox 12. 10.: „naděje, že nějaký random nápis nezašifrovali, jen přepsali latinku do voynichštiny“. 126 jednotek s 60 a více glyfy: každý kruh a paprsek zvlášť, popisky stránky dohromady, kruhy stránky dohromady, odstavce f66r, celé f57v. Pro každou jednotku a 20 jazyků se žíháním hledá záměna znak → písmeno jedna ku jedné (6000 tahů × 2 starty), při které mají trigramy jazyka nejmíň bitů na písmeno. Bity samy nerozhodují (glyfy mají strmé četnosti a tuhý řád, takže jednotka vyjde pod svou přeházenou verzí v každém jazyce); rozhoduje slovník: proud po nejlepší záměně rozsekaný slovníkem jazyka bez mezer a podíl písmen uvnitř slovníkových slov o 4 a víc písmenech, proti témuž podílu pro přeházenou jednotku po jejím vlastním výstupu (3 tahy). Kontrola: 3 kusy zádržného textu každého jazyka o 153 písmenech pod náhodným klíčem, totéž.

**Výsledek:** **ne.** Kontrola: jazyk pod klíčem se vrátí na bity čistého textu a 19 z 19 písmen; rozdíl podíl − přeházené medián 0,42 (−0,06 až 0,68, 15 ze 60 kusů pod 0,25). Jednotky: medián rozdílu 0,20; 5 ze 126 má 0,35 a víc, všechny do 181 glyfů; všech 22 jednotek nad 300 glyfů má rozdíl do 0,29 a nejdelší (odstavce f66r 1356 glyfů, kruhy rozet 1419, popisky rozet 775) 0,14 až 0,24. Vítězný jazyk je v 58 jednotkách stará čeština, pak raná nová němčina, mhg a střední angličtina: největší slovníky, ne jazyk. Slova po záměně jsou krátká a bez souvislosti (`lot mal pot dit`, `rador rias cauas dent`, `nebo iiti iesli neni usti amen`) a slovníková slova sedí napříč hranicemi voynichských slov. Mez: na kusech pod 120 glyfů s málo znaky test nerozliší jazyk od šumu ani u kontroly.

**Soubory:** `scripts/substitution_climb.py`, `data/substitution_climb_run.txt`, `scripts/language_model.py`, FAKTA I102

### Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?

RemoteFox 12. 10.: stav = (čtvrtina řádku, poslední znak slova před); dva testy. (1) Typy slov s 8 a více výskyty uvnitř řádků: podíl výskytů v nejčastějším stavu typu, zvlášť pro celý stav, jen čtvrtinu a jen konec slova před; nula přeházené řádky (50×). (2) Pro každý rys slova (první glyf, začátek, první glyf jádra, koncovka, poslední glyf, počet `e`, smyčka vysokého znaku, délka) vzájemná informace s místem v řádku (čtyři díly) a s posledním glyfem slova před, minus totéž na přeházených řádcích. Vnitřní slova řádků 5+ slov, ruky 1, 2, 3 a všechny.

**Výsledek:** (1) **opakovaná slova se stavu drží, ale skoro jen švem:** všechny ruky celý stav 0,193 proti nule 0,172 (z +11,6), jen konec slova před 0,464 proti 0,420 (z +16,4), jen čtvrtina 0,385 proti 0,371 (z +6,9). Stejné slovo má stejný začátek a ten vybírá konec slova před; čtvrtina přidá málo. (2) **Klíč je začátek a vysoký znak, obsah spíš konec:** bity s koncem slova před: první glyf 0,194, začátek 0,081, první glyf jádra 0,076, délka 0,051, smyčka 0,037, koncovka 0,023, poslední glyf 0,009, počet `e` 0,006; s místem v řádku: první glyf 0,016, první glyf jádra 0,014, koncovka 0,007, začátek 0,006, smyčka 0,005, počet `e` 0,004, poslední glyf 0,003, délka 0,0005. Nejmíň vázané jsou poslední glyf, počet `e` a koncovka; délka slova jde se švem (0,05), ne s místem.

Nad přepisem bez znaků, které znaky nejsou (`data/ZL3b-n_normalized.txt`, [Abeceda](remotefox_abeceda.md)), totéž na tři desetinná místa (`data/state_key_content_normalized_run.txt`).

**Soubory:** `scripts/state_key_content.py`, `data/state_key_content_run.txt`, FAKTA I103

### Říká znak před řádkem na f49v, f76r a f66r něco o celém řádku?

Po solveru, který z prvního slova nic nečetl: řádky se stejným znakem proti řádkům s jiným znakem, vzdálenost profilů řádku (rozdělení prvních glyfů, koncovek, podíl slov s `e`, podíl `t` mezi `k`/`t`), mezi minus uvnitř, nula znaky přeházené mezi řádky listu (1000×).

**Výsledek:** **ne.** f49v (20 řádků, 21 dvojic se stejným znakem): podíl slov s `e` p 0,014, koncovky p 0,028, ostatní nic; f76r (9 řádků, 3 dvojice) nic; f66r (32 řádků) nic, první glyfy spíš opačně (z −1,8). Dvě hodnoty pod 0,05 z dvanácti testů jsou náhoda.

**Soubory:** `scripts/leaf_sign_line.py`, `data/leaf_sign_line_run.txt`, FAKTA I104

### Chová se některý glyf jako mezera?

RemoteFox 12. 10.: znak na kole, který se nikdy nepíše, by mohla být mezera; pak by viditelné mezery byly kroky stroje a hranice slov plaintextu ležely uvnitř psaných slov. Pro každý glyf g (a pro viditelnou mezeru jako glyf) kolik bitů dostane glyf za g od glyfu před g, minus nula s přeházenými glyfy za g (30×), a jaký podíl entropie glyfu za g to je (glyf, po kterém jde skoro vždycky totéž, jako `n`, `q`, `ii`, nemá co předpovídat a vypadne). Přes skutečnou hranici má být paměť krátká. Předpověď: mezera nejníž. Ruky 1, 2, 3 a všechny.

**Výsledek:** **předpověď nevyšla: vysoké znaky a lavice přerušují paměť víc než mezera.** Všechny ruky: přes mezeru si glyf za ní drží 5,8 % své entropie (0,20 bitu, to je šev); přes `a` 2,2 %, `sh` 3,4 %, `t` 3,7 %, `k` 4,3 %, `p` 5,4 %, `ch` 5,6 %, a to jsou časté glyfy (`a` ve 35 % slov, `ch` 28 %, `k` 26 %). Naopak `o`, `d`, `y`, `s`, `e` paměť nesou (10 až 37 %). V každé ruce zvlášť jsou `a`, `sh`, `t`, `k` pod mezerou, `ch` v rukách 2 a 3. Čtení: co stojí před vysokým znakem a co za ním, je skoro nezávislé, víc než přes mezeru; jestli je to skrytá hranice, nebo jen stavba slova (začátek, jádro, koncovka volené zvlášť), tahle míra nerozliší.

Nad přepisem bez znaků, které znaky nejsou, totéž: `t` 2,1 %, `a` 2,2 %, `k` 3,1 %, `sh` 3,5 %, `p` 5,2 %, `ch` 5,7 %, mezera 5,8 % (`data/hidden_space_normalized_run.txt`).

**Soubory:** `scripts/hidden_space.py`, `data/hidden_space_run.txt`, FAKTA I105

### Je vysoký znak v lavici `e` + vysoký znak + `e`?

RemoteFox 12. 10.: holé `c` neexistuje, je to `e`, kterému ruka protáhla hlavičku do vysokého znaku vedle; čtení `c` na kole jako `e` stojí na téže úvaze, takže má rozhodnout text. Tři skupiny slov: E (s `e`, bez vysokého), G (holý vysoký, bez `e`), B (vysoký v lavici `ckh`, `cth`, `cph`, `cfh`). Když je B `e` + vysoký + `e`, má mít od každého něco. (1) Místo v řádku (podíl délky, vnitřní slova), nula přeházené řádky; (2) první glyf slova za slovem, vzdálenost B k E a ke G; (3) drift I96: podíl dvou smyček po řádku zvlášť pro holé a pro lavicové vysoké znaky. Ruky 1, 2, 3 a všechny.

**Výsledek:** **sedí se složeninou.** (1) E vpředu 0,459 (z −12,6), G vzadu 0,532 (z +13,2), B mezi 0,489 (z −1,9), v každé ruce stejně. (2) B stejně daleko od E jako od G (0,22 a 0,22; E–G 0,32), za B směs obou profilů. (3) Vysoký v lavici driftuje jako holý: `cth`/`cph` proti `ckh`/`cfh` 0,42 → 0,53 (ruka 1 0,58 → 0,66, ruka 3 0,34 → 0,53), holý 0,30 → 0,42. Vysoký znak v lavici je tedy pořád vysoký znak a slovo kolem něj má k tomu vlastnosti slova s `e`; jako jeden cizí glyf se nechová. (4) Pořadí (RemoteFox: může být i `eek`, `kee`): `ckh` rozepsané v každém slově a zda rozepsané slovo v knize je: `eke` 41 typů z 605 (648 výskytů z 2001), `eek` 26 (440), `kee` 113 (1082), `ke` 162 (1245), holé `k` 241 (1494); s `ch` → `ee` `kee` 237, `eke` 56, `eek` 73. Psaní skoro nedává `e` před vysoký znak, takže `eke` takhle ověřit nejde; co z toho plyne, je, že tři čtvrtiny výskytů mají v knize dvojče s holým vysokým (`chckhy` ↔ `chky`, `cthol` ↔ `tol`) a `e` v lavici, pokud tam je, sedí spíš za vysokým než před ním.

**Soubory:** `scripts/bench_gallows_as_e.py`, `data/bench_gallows_as_e_run.txt`, FAKTA I106

### Jsou lavice `ch` a `sh` běhy `e`?

Totéž co u vysokého znaku v lavici: dvojčata (slovo s lavicí rozepsané, `ch` → `ee`, `e`, `eee`, `eye`; `sh` → `eye`, `ee`, `ey`, `ye`, `se`, `e`, a zda rozepsané slovo v knize je), místo v řádku a šev za slovem pro E (`e` bez lavic), C (`ch` bez `e` a `sh`), S (`sh` bez `e` a `ch`).

**Výsledek:** `ch` → `ee` dvojče u 253 typů z 2412 (3762 výskytů z 9186), `ch` → `e` 394 (3889), `eee` 75, `eye` 0; `sh` → `eye` 0 z 1072 (`eye` se nepíše), `sh` → `ee` 156 (1786 z 3934), `sh` → `e` 233 (1915), `se` 8 (436), `ey` 11, `ye` 3. Místo v řádku E 0,489 (z −2,8), C 0,506 (z +1,2), S 0,431 (z −9,0). Šev E–C 0,222, E–S 0,215, C–S 0,172. `ch` se chová jako `ee` nebo `e`; `sh` jako `ee` nebo `e` s něčím navíc, co se jako `y` nepíše a co táhne slovo k začátku řádku. Co je v lavici `sh` vepsané (RemoteFox: vypadá jako `y`, možná `a` nebo `n`), z textu nejde určit: dvojčata `e X e` má jen `s` (79) a `d` (16), chováním se žádný glyf k `sh`-slovům nepřibližuje (místo v řádku nejblíž `e` 0,489 a `k` 0,497 proti 0,433; šev nejblíž `d` 0,146 a `y` 0,150). Kudrlinka je značka s vlastním účinkem, ne psaný glyf.

**Soubory:** `scripts/benches_as_e.py`, `data/benches_as_e_run.txt`, FAKTA I107

### Nese nevázaná část slova jazyk, jedno písmeno na slovo?

RemoteFox 12. 10.: když je klíčem slova začátek a vysoký znak (I103), je plaintext v tom, co stav neváže. Z textu proud, kde za každé slovo stojí jen jeho poslední glyf, nebo koncovka, nebo počet `e` (lavice za dvě, vysoký v lavici za vysoký a dvě), a pro kontrolu první glyf jádra (klíčová část, nemá vyjít); po rukách 1, 2, 3 a všech, okno 3000 slov. Na proud stejný lamač jako na texty stranou (I102): žíhání záměny symbol → písmeno s trigramy, slovník jako rozhodčí, 8 jazyků, nula přeházený proud (2×), kontrola jazyk pod klíčem. Druhé kolo (RemoteFox: šifra se mění po řádcích, vzít řádky se stejným prvním znakem): řádky seskupené podle prvního glyfu prvního slova, 15 skupin od 150 řádků, proudy koncovek a posledních glyfů.

**Výsledek:** **ne.** Ve všech 16 proudech jsou bity po nejlepší záměně rovné přeházenému proudu (rozdíl do 0,05; např. ruka 1 poslední glyf 3,30 proti 3,29, všechny ruky koncovka 3,47 proti 3,43), slovníkový podíl 2 až 8 bodů nad přeházeným, u jádra totéž; kontrola jazyk pod klíčem se vrací na bity čistého textu. Skupiny podle prvního znaku (30 proudů): bity po záměně od přeházených nejvýš o 0,08; jediný velký rozdíl slovníkového podílu (0,58 proti 0,10, řádky na `q`, poslední glyf, `frm`) je artefakt: proud je skoro samé `y`, záměna z něj udělá `i` a slovník střední francouzštiny má římské číslice `iii`, `iiii` jako slova. Proud „jedno písmeno na slovo“ nemá v pořadí slov žádnou stavbu, ať se ze slova vezme kterákoli část; obsah tedy není jedno písmeno na slovo v pořadí slov, ani pod pevným klíčem, ani po skupinách řádků.

**Soubory:** `scripts/content_stream_climb.py`, `data/content_stream_climb_run.txt`, `data/content_stream_climb_skupiny_run.txt`, FAKTA I108

### Čte řada jako abeceda po pořádku s některým otáčením list f66r?

RemoteFox 12. 10. ráno: „vzít jednu větu a projet to všemi iteracemi kola s detektory“. Pole hypotéz jako součin funkcí: řada sedmnácti jako abeceda po pořádku (latinská 23 nebo italská 21 písmen, start 0 až 22, po směru nebo proti) × otáčení před slovem (staticky; podle místa posledního glyfu slova před v řadě; o jedno místo na slovo; o jedno na čtvrtinu řádku; podle písmene navíc na začátku řádku) × co se ze slova čte (vše; jen znaky s místem v řadě; jen koncovka; jen jádro) × čtení znaků (jak je psáno; lavice `ee`/`eye`; vysoký v lavici `k` + `ee`; rodina `a` jeden znak): 7040 hypotéz, každá udělá z f66r (294 slov) proud písmen, skóre bity trigramů v 8 jazycích a slovníkový podíl. Nula je pole samo (medián a rozptyl špatných hypotéz). Kontrola: stará francouzština zašifrovaná jednou hypotézou pole do znaků řady; totéž nad prvními 3000 slovy ruky 1.

**Výsledek:** **ne.** Kontrola: zasazená hypotéza na 4. místě z 5280 (tři nad ní jsou na tom textu rovnocenné). f66r: nejlepší 3,80 bitu (+6,4 sd nad mediánem pole 5,41), „staticky, jen koncovka, italská abeceda od 18 pozpátku“, čte `dert sese dsee sese erde sese sere`; všech 15 nejlepších je statických a skoro všechny jen z koncovek, žádné otáčení podle švu, místa ani písmene navíc. Ruka 1: táž špička, `errer rere errer deut deut`, 3,76 bitu. Jazyk by měl 3,0 až 3,3 bitu a slova; tohle je přejmenování koncovek `y`/`dy`.

**Soubory:** `scripts/wheel_brute.py`, `data/wheel_brute_run.txt`, `data/wheel_brute_ruka1_run.txt`, FAKTA I109

### Má obsah slov v pořadí po řádku stavbu, bez jazyka?

RemoteFox 12. 10. večer: kolo není generátor; obsah může nést jádro jako celek; „možná se to nemění každé slovo, ale každý řádek“. Pro každý způsob, jak ze slova vzít obsah (poslední glyf, koncovka, první glyf, začátek, první glyf jádra, jádro jako typ, smyčky, počet `e`, smyčky × počet `e`, délka, třída, celé slovo), vzájemná informace mezi slovem a slovem před ním (a dvě před), vnitřek řádků 5+ slov, proti třem nulám: přeházené řádky; nula držící šev (prohazuje slova jen mezi místy se stejným prvním a posledním glyfem, napříč řádky); nula držící šev i místo v řádku (jen stejné místo 1..8 nebo −1..−3, stejný první a poslední glyf). Co zbyde nad třetí nulou, je vazba mezi sousedy nad šev a drift. Pak profil po vzdálenostech 1 až 6 a podíl rozptylu počtu `e` a smyček mezi řádky proti slovům přeházeným napříč řádky (`content_distance_profile.py`).

**Výsledek:** **ano, malá a robustní.** Nad nulou držící šev i místo, vzdálenost 1, ruky 1/2/3: smyčky × počet `e` 0,042/0,038/0,050 bitu (z +12/+10/+17), koncovka 0,029/0,051/0,038 (z +11/+19/+16), jádro 0,030/0,047/0,046, počet `e` 0,019/0,016/0,011, délka 0,015/0,019/0,021; na vzdálenost 2 u smyček × `e` ještě 0,032/0,024/0,024. Poslední glyf, první glyf a začátek nad touto nulou 0 (drží je z konstrukce). Profil po vzdálenostech 1 až 6 (smyčky × `e`, nad nulou uvnitř řádku | nad nulou míchající řádky): ruka 1 0,024|0,043, 0,010|0,031, 0,015|0,034, 0,019|0,040, 0,002|0,017, −0,015|0,001, tedy plocho do čtyř slov; ruka 2 0,050|0,037, 0,016|0,026, 0,000|0,010, pak nic; ruka 3 0,053|0,050, 0,013|0,023, 0,000|0,013, pak nic: dvě slova a padá. Řádek má vlastní barvu ve všech rukách: podíl rozptylu smyček mezi řádky 0,188/0,194/0,174 proti nule 0,140/0,126/0,117 (z +7,0/+11,4/+13,3), počtu `e` 0,179/0,140/0,148 proti 0,142/0,126/0,116 (z +5,4/+3,0/+6,5). Čtení: něco se nastavuje po řádcích a něco drží uvnitř řádku dvě až čtyři slova; jádro jako číslo to nese, po jednom slově se nemění všechno. Všechny ruky dohromady dávají víc (koncovka 0,062), ale ta nula míchá ruky a oddíly, proto platí čísla po rukách.

**Soubory:** `scripts/content_sequence_mi.py`, `data/content_sequence_mi_run.txt`, `scripts/content_distance_profile.py`, `data/content_distance_profile_run.txt`, FAKTA I110

### Je holé `c` přepisu `e`?

RemoteFox 12. 10.: holé `c` jako písmeno neexistuje, je to `e`, kterému ruka protáhla hlavičku do vysokého znaku vedle; `c` na kole se čte jako `e` na téže úvaze. Pro holé `c` (ne část `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh`) a pro každý glyf od 150 výskytů profil: co stojí před ním, co za ním, místo ve slově (první, uvnitř, poslední); vzdálenost profilu `c` od profilu každého glyfu (total variation, průměr tří). Nula: 110 výskytů je málo, proto vzdálenost `c` od `e` proti vzdálenosti náhodného vzorku 110 výskytů samotného `e` od `e` (200×).

**Výsledek:** **`c` není `e` na místě `e`, je to načatá lavice.** Holé `c` v odstavcích: 110 výskytů, 48 % na začátku slova, 64 % těsně před `t` (37 %) nebo `k` (27 %), před ním mezera (49 %) nebo `o` (16 %). Nejblíž je profil `cth` (0,32), pak `o` (0,36), `cph` (0,36), `ch` (0,39); `e` je daleko (0,65, vzorek `e` od `e` 0,07 ± 0,02, z +39). Úvaha o tahu sedí: je to první tah lavice kolem vysokého znaku bez druhého tahu, `ct…` je načaté `cth`; jako samostatné písmeno `c` neexistuje. Čtení `c` na kole jako `e` tím není podepřené ani vyvrácené; drží jen nepřímo přes to, že lavice se chovají jako běhy `e` (I107).

**Soubory:** `scripts/bare_c_as_e.py`, `data/bare_c_as_e_run.txt`, FAKTA I111

### Odkud se bere barva řádku: z řádku, nebo ze stránky?

Po I110 (řádky se liší v podílu dvou smyček a počtu `e`). Barva řádku = podíl dvou smyček mezi vysokými, průměr počtu `e` (lavice za dvě), podíl slov třídy A, přes vnitřní slova řádku. Kandidáti: první glyf řádku, délka řádku, místo řádku v odstavci, odstavec, stránka, oddíl; míra R² (podíl rozptylu barvy mezi skupinami kandidáta) minus totéž s přeházenými hodnotami kandidáta (200×). Řádek nad ním: korelace barev sousedních řádků v odstavci, a totéž po odečtení průměru stránky.

**Výsledek:** **barva je stránky.** Všechny ruky: stránka R² 0,22 / 0,26 / 0,27 (smyčky / `e` / A) proti nule 0,06; odstavec totéž (0,23 / 0,27 / 0,28); oddíl 0,05 / 0,01 / 0,07; místo v odstavci 0,045 u smyček (první řádky mají `p`/`f`); první glyf 0,047 / 0,014 / 0,010; délka 0,01 / 0,02 / 0,02. Řádek nad ním koreluje r +0,25 / +0,30 / +0,30 (z +14 až +18), ale po odečtení průměru stránky zbyde r +0,04 / +0,05 (z +2), v ruce 1 nic (−0,05, −0,03), v ruce 2 u smyček +0,15, v ruce 3 u `e` +0,13. Tedy to, co I110 četl jako barvu řádku (nula tam míchala řádky napříč stránkami), je barva stránky nebo odstavce; řádek sám k ní přidá skoro nic. Nastavení se mění po stránkách, ne po řádcích; uvnitř řádku zůstává vazba na dvě až čtyři slova (I110).

**Soubory:** `scripts/line_colour_sources.py`, `data/line_colour_sources_run.txt`, FAKTA I112

## Pokusy se stroji a koly

Pomůcky postavené podle f57v a sloupců a to, co napíšou.

### Jsou háčky čtvrtého prstence, které přepis čte r a s, jeden tvar?

Na tom stojí [shoda sloupce slov f66r se čtvrtým prstencem](#jdou-sloupce-listu-f66r-po-nekterem-prstenci-kola) (I70): dvě z osmi shod potřebují, aby se háček na 70° četl `r` a háček na 24° `s`. Tři pohledy okem (můj, dvou recenzí) řekly „jeden tvar“, při čtvrtém jsem u 24° viděla dole očko jako u `s`; okem to tedy rozhodnuté nebylo a [recenze](docs/pozorovani/spojeni_recenze.md) chtěla tvar změřený. Postup jako u [středu kola očima pěti čtenářů](#stred-f57v-ocima-peti-ctenaru-naslepo-z-ktere-strany-je-ktera-postava-a-kdo-na-koho-ukazuje): arch 24 znaků vyříznutých nastojato v jednom měřítku, v náhodném pořadí pod písmeny A až X: šest položek čtvrtého prstence čtených `r` nebo `s`; deset `r`, jejichž čtení sporné není (osm z řady, dvě značky prvního prstence); osm `s` (značky prvního a třetího prstence a první glyf šesti slov prvního prstence na `s`). Čtyři čtenáři (běhy modelu, každý zvlášť) viděli jen arch a otázku na spodek znaku: ocásek šikmo doleva, který končí volně, nebo miska stočená zpět a otevřená doprava. Odkud která dlaždice je, nevěděli.

**Výsledek:** **jeden tvar: všech šest háčků čtvrtého prstence, i ty tři, které přepis čte `s` (24°, 137°, 282°), mají podle všech čtyř čtenářů ocásek. Jestli je ten tvar `r`, nebo `s`, arch nerozhodl: `r` řady mají ocásek a `s` na začátku slov prvního prstence misku, ale ze dvou samostatně stojících `s` má jedno misku a druhé ocásek.**

![Arch, který čtenáři dostali: 24 znaků kola v náhodném pořadí](images/teorie/f57v_hacky_naslepo.jpg)

| co to je | dlaždic | ocásek | miska | nejde říct |
|---|---|---|---|---|
| háček čtvrtého prstence | 6 | 6 | 0 | 0 |
| `r` se známým čtením | 10 | 9 | 0 | 1 |
| `s` se známým čtením | 8 | 1 | 7 | 0 |

- **Čtenáři se shodli na všech 24 dlaždicích.**
- **Háčky čtvrtého prstence na archu:** J (323°), S (24°), R (70°), M (106°), U (137°), E (282°). Čtení přepisu `r`, `s`, `r`, `r`, `s`, `s`; čtenáři šestkrát ocásek.
- **Dvě známá čtení, která nevyšla podle přepisu:** značka `s` třetího prstence na 92° (dlaždice A) má podle všech čtyř ocásek s malým háčkem dole; značka `r` prvního prstence na 163° (G) je vybledlá a nejde říct. Že je skupina `s y` třetího prstence ve skutečnosti `r y`, z toho neplyne: stejně dobře to říká, že samostatné `s` na kole má ocásek a háčky čtvrtého prstence můžou být všechny `s` ([druhá recenze](docs/pozorovani/spojeni_recenze_2.md), nález 2).
- **Co otázka neměřila:** rys „ocásek, nebo miska“ odděluje `s` na začátku slova (šest ze sedmi misek, napojené na další znak) od znaků, které stojí samy; `r` od `s` mezi samostatnými znaky nerozliší. Recenze navíc vidí druhý rys, na který se nikdo neptal: `r` řady mají většinou lomený ocásek se zpětným tahem, háčky čtvrtého prstence hladký oblouk s kaňkou.
- **Pro I70 stačí, že je to jeden tvar:** při jednotném čtení sedí 7 slov z 15, čtené jako `r` v 0,28 % přeházení a čtené jako `s` v 0,76 % (vlastní počet druhé recenze, 20 000 přeházení); nejlepší shoda náhodného listu má medián 0,49 % a porovnání bylo 388. Nález to není. Číslo 0,48 %, které tu stálo, je z kalibrace pro dva háčky, ne pro tři.

Meze: čtenáři jsou běhy jednoho modelu a rys k posouzení jsem jim dala já (viděný na dlaždicích se známým čtením), takže shoda 24 z 24 není shoda čtyř nezávislých lidí; šest ze sedmi misek stojí na začátku slova těsně u dalšího znaku (dva čtenáři to sami namítli: miska může být způsob napojení, ne jiný znak), samostatně stojící miska je jedna (C, první prstenec, 98°); znaky jsou velké asi 45 bodů skenu; předpověď před dotazem zapsaná nebyla a můj vlastní dojem těsně předtím (očko u 24°) čtenáři nepotvrdili. Čtení kola v `scripts/f57v_reading.py` je nezměněné a vede tři háčky dál jako `s`. Recenze 8. 10.: [druhá](docs/pozorovani/spojeni_recenze_2.md), nález 2; rozhodla by kontrola na samostatně stojících `s` a `r` od téže ruky, aspoň po šesti.

**Soubory:** `scripts/f57v_hook_shapes.py`, `data/f57v_hook_shapes_raters.tsv`, `data/f57v_hook_shapes_run.txt`, `images/teorie/f57v_hacky_naslepo.jpg`, FAKTA I79

### Jsou řádky f66r varianty jedné věty a proč mají stejný počet slov?

Otázka RemoteFox (8. 10. 2026): „přijde mi, že nalevo je nějaké slovo, napravo od něj dvě nebo tři varianty. pak jsou tam věty o stejném počtu slov?“ Rychlé počty z [I71](#co-stoji-ve-sloupci-znaku-f66r-a-odkud-z-kola-to-je) přepočítané skriptem. Tři míry: (místo) jak podobná jsou si slova na stejném místě dvou řádků stránky (jedna minus editační vzdálenost v glyfech přes delší délku), proti řádkům se slovy v novém pořadí; (počet) rozptyl počtu slov v plných řádcích proti týmž řádkům naplněným znovu týmiž slovy v novém pořadí do stejné šířky; (blok) řádky pod sebou u téhož slova sloupce proti řádkům pod sebou u různých slov. f66r mezi 90 stránkami s aspoň 15 řádky odstavců, všech šest podob textu. Předpověď v docstringu před prvním během.

**Výsledek:** **slabé: řádky f66r nejsou varianty jedné věty víc než řádky kterékoli jiné stránky, stejný počet slov dává šířka řádku, a řádky u téhož slova sloupce si nejsou podobnější než sousedé u různých slov.**

| podoba | slova na stejném místě | přeházené řádky | tolik nebo víc | pořadí f66r mezi 90 stránkami |
|---|---|---|---|---|
| jak je psán | 0,221 | 0,214 | 0,9 % | 51. |
| očištěný | 0,225 | 0,218 | 1,2 % | 42. |
| opatrný řez | 0,198 | 0,194 | 11,0 % | 70. |
| volný řez | 0,185 | 0,176 | 0,4 % | 28. |
| samostatná slova | 0,202 | 0,193 | 0,2 % | 27. |
| bucket | 0,217 | 0,207 | 0,3 % | 32. |

- **Místo v řádku něco nese, ale na f66r ne víc než jinde:** slova na stejném místě jsou si podobnější než v přeházených řádcích (0,2 až 1,2 % v pěti podobách, 11,0 % v opatrném řezu), a f66r je v tom mezi stránkami 27. až 70. z 90. Řádky pod sebou: 7,4 až 18,2 %.
- **Počet slov:** plných řádků je 27, v textu, jak je psán, mají 8 až 12 slov. Rozptyl počtu slov je 0,73 až 1,00 toho, co dá nové naplnění stejně širokých řádků (jak je psán 1,26 proti 1,43; tolik nebo míň v 16,5 až 55,7 % naplnění); mezi stránkami je f66r 20. až 56. z 90.
- **Blok:** dvojic řádků pod sebou u téhož slova sloupce je 17, u různých slov 14; rozdíl podoby −0,052 až +0,011, při rozdání tolik nebo víc v 38,8 až 91,6 %.

Předpověď vyšla až na jedno: čekala jsem poměr rozptylů mezi 0,8 a 1,2 a ve třech podobách je pod tím (0,73 až 0,77), tedy řádky jsou o něco vyrovnanější, než dá naplnění, ale nikde vzácněji než v 16,5 %.

Meze: kontrola se známou odpovědí není, stránka se měří proti vlastním přeházením a klade mezi ostatní; při novém naplnění bere poslední řádek všechna zbylá slova, což může rozptyl naplnění zvedat a poměr tlačit pod 1 (pořadí mezi stránkami to neovlivní; druhá recenze); „varianta věty“ je tu podoba slov na stejném místě, ne třeba stejná slova v jiném pořadí; rychlý počet z I71 měl u prvního řádku tabulky 0,237 proti 0,226 (slova řezaná jen na jistých mezerách), směr je stejný.

**Soubory:** `scripts/f66r_lines_alike.py`, `data/f66r_lines_alike_run.txt`, FAKTA I78

### Co říkají sloupce f66r o sobě navzájem, bez řádků textu?

Teorie 14 až 18 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md). Slovo prvního sloupce má znaky druhého sloupce od sebe dolů k dalšímu slovu: patnáct slov, patnáct skupin o jednom až třech znacích. Pět zkoušek, nula u všech skupiny rozdané znovu mezi slova (20 000krát), u pořadí sloupec přeházený: (14) znaky skupiny jako varianty slova, slovy RemoteFox „nalevo je nějaké slovo, napravo od něj dvě nebo tři varianty“ (znak před slovo, za slovo, místo prvního nebo posledního glyfu, místo glyfu, který je sám znakem skupiny; počítají se tvary, které jsou slovo knihy); (15) sloupec jako běžící text (šev knihy mezi slovy pod sebou, znaky pod sebou jako glyfy vedle sebe ve slově, slovo a jeho znaky jako šev); (16) počet znaků u slova proti čtyřem rysům slova; (17) znaky skupiny jako glyfy slova; (18) slova sloupce vyhláskovaná položkami jednoho prstence kola vedle sebe, slovy RemoteFox „v kruhu máme totiž taky `sa l y`“. Kniha je každý lokus mimo f57v a f66r, nic se neslučuje. Předpovědi v docstringu před prvním během; dvě věci jsem viděla na tabulce listu předem a jsou tak označené.

**Výsledek:** **slabé: znaky nejsou varianty slova a sloupec není běžící text (ten by test poznal asi v polovině případů). Tři stopy, všechny viděné před měřením: sedm slov se šablonou (souhláska, `a` nebo `o`, `r` nebo `l`, souhláska) má každé právě dva znaky; pět z nich má svou poslední souhlásku mezi svými znaky (z větší části I25); a tři slova sloupce jsou psaná položkami kola tam, kde stejně vzácná slova knihy dají 0,68 (1,76 %).**

- **Varianty (14):** tvarů, které jsou slovo knihy, je 19 (při rozdání skupin 17,1; tolik nebo víc 31,9 %), slov sloupce s takovým tvarem 10 (9,0; 33,8 %). Znak před slovem 4 tvary (2,3; 19,1 %). Předpověď (nic) vyšla.
- **Běžící text (15):** šev mezi slovy pod sebou −2,27 (přeházený sloupec −1,02; tolik nebo víc 71,8 %); znaky pod sebou jako glyfy ve slově 24,9 %, jako šev 60,1 %; znak slova před jeho prvním glyfem 49,1 %; poslední glyf slova před znakem pod ním 45,3 %. Předpověď (nic) vyšla. Sílu dopočítala [druhá recenze](docs/pozorovani/spojeni_recenze_2.md): totéž skóre na patnácti slovech knihy jdoucích za sebou vyjde pod 5 % v 51 % případů, takže je to „padlo slabě“. První verze skóre (jedna přičtená ke každému počtu) dávala u posledního řádku 0,5 %: artefakt vyhlazení, vzácná dvojice `f`→`f` dostala kladné skóre při nule výskytů.
- **Počet znaků (16):** všech sedm slov se šablonou má právě dva znaky; dva znaky má 9 slov z 15, takže při rozdání to vyjde v 0,56 % (přesně). Tříznakové skupiny mají `qor`, `ykeol`, `qotesy`, `saiin`, `qolsa`. Jako rozdíl průměrů (2,00 proti 2,50) je to 19,0 %; začátek `qo` 2,75 proti 2,09 (13,3 %); počet glyfů a počet částí nic. Čtyři rysy, šablona viděná předem. Rozvržením řádků to není: znaků je 34 a řádků 32, `fary` a `doly` mají dva znaky a jeden řádek.
- **Znaky jako glyfy slova (17):** poslední glyf slova je mezi jeho znaky u 5 slov z 15 (při rozdání 2,5; 5,2 %), všech pět má šablonu (`rary`, `sals`, `saly`, `salf`, `fary`; ze sedmi; při rozdání 1,7; 0,4 %). První glyf slova 1 z 15 (2,0; 90,1 %). Čtyři z těch pěti jsou I25 (slovo končí znakem, u kterého stojí, 4 z 15; známé od 6. 10.), nové je jen `saly`. Zbylý znak skupiny: `o` u `rary` a `fary`, `sh` u `sals` a `saly`, `f` u `salf`; `dary` má `f` a 169, `doly` má `x` a `t`.
- **Slova z kola (18):** `saiin` je položka prvního prstence (298°), `saly` jsou jeho tři položky `sa` `l` `y` hned za ní (312° až 319°), `dary` jsou položky `dar` `y` čtvrtého prstence čtené proti směru zápisu (161°). Tři slova z 15; proti různým slovům knihy stejně častým jako slovo sloupce (polovina až dvojnásobek výskytů) je čekáno 0,68 (tolik nebo víc v 1,76 %), dvěma až čtyřmi položkami 2 slova proti 0,17 (1,10 %). První verze brala podíl běžícího textu (čekáno 2,5; 47,8 %), který nesou běžná slova, a říkala „tolik dá četnost“; nulu vytkla [druhá recenze](docs/pozorovani/spojeni_recenze_2.md) a je opravená, výpis první verze je `_run_first`. `saiin` a `sa l y` byly vidět předem (postřeh RemoteFox), takže stopa, ne nález.

Meze: patnáct slov a třicet čtyři znaků, kontrola se známou odpovědí není; statistika „právě dva znaky“ je zvolená podle tabulky (jako rozdíl průměrů 19,0 %); šablona i „poslední glyf mezi znaky“ jsou vybrané po prohlédnutí a spolu s teoriemi 4 a 5 je to několikátý pohled na týchž patnáct slov. Recenze 8. 10.: [druhá](docs/pozorovani/spojeni_recenze_2.md), nálezy 3 a 5.

**Soubory:** `scripts/f66r_column_alone.py`, `data/f66r_column_alone_run.txt`, `data/f66r_column_alone_run_first.txt` (první verze se špatnou nulou u teorie 18), FAKTA I77

### Děje se s dvojicemi značek z kola něco v textu téhož písaře?

Hypotéza 9 ze [stránky analýzy](remotefox_analyza_kola.md), slovy RemoteFox (8. 10. 2026): „zkusit podrtit u stejného písaře statistiku těch párů písmen z potenciálních rewrite rules, vidíme nad textem, že by se něco dělo s těmi páry?“ Změřil agent; výpis jsem prošla. Dvojice z kola (`o d`, `l o`, `s y`, `f o`, `a r`, `o k`, `l y`, `y f`, z trojice `d o l` sousední `d o` a `o l`; `l g` jen v textu, jak je psán) a sousední dvojice skupin znaků z f66r (`y o`, `s sh`, `y d`, `d o`, `sh y`, `d s`, `s f`, `r t`). Text rukou 1, 2, 3, 5 a celý, bez f57v a f66r, šest podob, nic se neslučuje. 56 měr na dvojici: oba znaky vedle sebe ve slově, na konci a na začátku slova, na švu, na krajích slova, v sousedních slovech a řádcích; záměna (kolik slov s jedním znakem vyndaným nosí oba znaky); dvojčata; oblek (první znak + střed + oba znaky); totéž podle místa v řádku, odstavci a mezi stránkami. Každá dvojice se řadí mezi dvojice podobně častých znaků na podobných místech slova; skupina jako celek (hladina 0 až 1, střed 0,5) proti téže sadě přesazené na jiné znaky. K tomu ruka 1 minus ruka 2 a 3. Předpověď v docstringu před prvním během: nic nepřežije násobení, nejblíž bude sousedství v psaném pořadí, u všech rukou stejně.

**Výsledek:** **slabé: text s dvojicemi z kola nedělá nic, co by nedělal s jinými dvojicemi podobných znaků, až na jedno, a to není přepisování: oba znaky dvojice stojí ve slovech vedle sebe (`ol`, `ok`, `od`, `ar`, `ly`, `sy`), v obou pořadích; psané pořadí se od obráceného neliší. Jestli to ruka 1 dělá víc než ostatní, test nerozliší. O záměně a oblékání měření skoro nic neříká: kontrola je u kola v realistické síle neviděla.**

| vedle sebe ve slově, psané pořadí | hladina v šesti podobách | p |
|---|---|---|
| ruka 1 | 0,74 až 0,79 | 0,004 až 0,036 |
| ruka 2 | 0,74 až 0,77 | 0,011 až 0,031 |
| ruka 3 | 0,70 až 0,75 | 0,018 až 0,068 |
| ruka 5 | 0,66 až 0,80 | |
| celý text | 0,68 až 0,76 | 0,017 až 0,091 |

- **Jediná míra z 56, která drží ve všech šesti podobách** (ruka 1, ruka 2, celý text; medián p 0,015 až 0,021). Byla jmenovaná v předpovědi, takže se násobit nemusí; mezi všemi 1 288 rodinami by nepřežila. Proti falešným kolům jen z podobně častých znaků na podobných místech slova dosáhne hladiny kola 0,0 až 0,7 % přesazení u rukou 1 a 2 ([recenze](docs/pozorovani/spojeni_recenze.md), vlastní počet): četností znaků to není. Políček s výsledkem je 5 951, nejmenší p 0,001.
- Ruka 1, text, jak je psán, viděno proti čekanému ze součinu okrajů: `ol` 1 970 proti 572,1; `ok` 1 169 proti 384,5; `od` 886 proti 300,8; `ar` 504 proti 177,4. Nad středem je u ruky 1 devět dvojic z deseti; nejníž `d o`, tedy trojice `d o l` čtená pozpátku.
- **Rozdíl mezi rukou 1, která kolo psala, a rukama 2 a 3 vidět není, ale test na něj nemá sílu:** rozdíl hladiny −0,02 až +0,05 proti ruce 2 (p 0,598 až 0,814), +0,04 až +0,10 proti ruce 3 (p 0,279 až 0,786); ze 168 rodin „dvě ruce × míra“ nedrží žádná. Pravidlo zasazené dvojicemi kola do pětiny řádků ruky 1 posune rozdíl proti ruce 2 jen na +0,10 (p 0,231), protože hladina kola je už bez zásahu 0,79.
- **Psané pořadí proti obrácenému:** obrácené pořadí má u ruky 1 hladinu 0,61 až 0,72; rozdíl psané minus obrácené má p 0,17 až 0,85 (recenze, vlastní počet). `l o` a `d o`, tak jak na kole stojí, leží u středu; vysoko je `o l`, které do sady přidává trojice `d o l`.
- Šev (první značka jako konec slova, druhá jako začátek dalšího): 0,66 až 0,73 u ruky 1, p 0,077 až 0,183; kontrola by pravidlo dodržované v pětině řádků viděla. Kraje slova, sousední slova a řádky: kolem středu.
- Záměna u kola pod středem (0,39 až 0,45 u ruky 1), oblek kolem středu; `o…od` je u ruky 1 14 slov proti 14,0 čekaným, `l…ol` 5 proti 4,9 (shodně s I68).
- **Stopa u f66r, opačná:** znaky sousedních skupin sloupce se ve slovech zastupují na jednom místě. Záměna kdekoli ve slově 0,64 až 0,69 (ruka 1), 0,66 až 0,76 (ruka 2), 0,68 až 0,74 (ruka 3, medián p 0,025), 0,68 až 0,77 (celý text); nejvýš `d s`, `r t`, `y o`. V sousedství jsou skupiny f66r uprostřed (0,49 až 0,54 u ruky 1). Nepředpovězeno, násobeno rodinami 1.

Kontrola: falešná kola (sada přesazená na jiné znaky) na nezměněném textu dají p pod 0,05 ve 4,7 % políček (libovolné znaky) a v 6,4 % (podobné znaky). Zasazené pravidlo dodržované v 80 % příležitostí v pětině řádků test vidí u švu, začátků a konců sousedních slov a u dvojčat psaných vedle sebe nebo pod sebou; u sousedství jen u falešného kola (kolo samo je tam nad středem už bez zásahu). Nevidí ho u záměny (pravidlo „koncové a piš b“ v pětině řádků posune hladinu kola z 0,36 na 0,55; záměnu kdekoli vidí až při pravidle platném všude, 0,78), u obleku (jedno oblečené slovo v každém řádku: 0,73, p 0,042 proti prahu 0,025) a u měr podle místa a mezi stránkami. Důvod u záměny: sada kola má obě pořadí (`o d` i `d o`, `l o` i `o l`), takže se pravidla ruší.

Předpověď vyšla v hlavním (sousedství jediné, u všech rukou); nevyšla ve dvou věcech: sousedství je silnější, než bylo čekáno (p 0,05 až 0,2), a kontrola záměnu a oblek v pětině řádků nenašla.

Jak to číst: skupiny značek na kole vypadají v textu jako kusy obyčejných slov psané s mezerami (`ar` a `ol` jsou samy běžná slova, I37; `d o l` je `dol`), ne jako zápis „piš jedno místo druhého“. Sedí to s I38. Čtení „první znak se nahrazuje druhým“ tohle měření nepodporuje ani nevyvrací.

Meze: srovnávacích dvojic je 3 až 36, u dvojic se `s` tři až čtyři, takže váhu má jen skupina; měřitelných dvojic kola je deset a `o` je v šesti z nich; neměřitelné jsou `v r`, `v` se 169 a z f66r skupiny s číslovanými znaky, s `x` a `f f`; ruka 5 má bez f66r 569 až 723 slov; přístroj má tři verze, upravovaný podle kontroly (hlavní výsledek je v první i poslední stejný; první běh 0,77 až 0,80 u ruky 1); dvě míry (první a poslední dva znaky slova) přibyly po prvním běhu; kontrola běžela na třech podobách. Recenze 8. 10.: [nález 3](docs/pozorovani/spojeni_recenze.md).

**Soubory:** `scripts/mark_pairs_in_text.py`, `data/mark_pairs_in_text_run.txt`, `data/mark_pairs_in_text_run_first.txt` (první verze), [poznámky](docs/pozorovani/spojeni_dvojice.md), FAKTA I76

### Říká krok po čtvrtém prstenci šev ruky 1, a stojí to na tom, jak se prstenec čte?

Dopočet jediné stopy z [I75](#je-sev-pootoceni-prstencu-skutecneho-kola), která se týká ruky, jež kolo psala: „čtvrtý prstenec čtený o dvě místa dál říká šev ruky 1“. [Recenze](docs/pozorovani/spojeni_recenze.md) ukázala, že stojí na pravidle skriptu „slovo prstence dává jako výstup svůj první glyf“, a byla měřená s háčky čtvrtého prstence čtenými `s`, které jsou podle [I79](#jsou-hacky-ctvrteho-prstence-ktere-prepis-cte-r-a-s-jeden-tvar) `r`. Pravidlo: poslední glyf slova se najde mezi samostatnými znaky čtvrtého prstence, první glyf dalšího slova je to, co stojí o pevný počet míst dál (1 až 17 míst, oběma směry). Skóre textu je největší skóre přes kroky, takže výběr kroku je započtený; přes šest podob průměr. Čtyři čtení: výstup ze slova prstence (první glyf, nebo žádný) × háčky (jako v přepisu, nebo jako `r`). Nula: položky prstence rozdané znovu mezi místa, 2 000krát, stejná rozdání pro všech šest podob. Předpověď v docstringu před prvním během.

**Výsledek:** **slabá stopa, která stojí na jediném slově prstence: `teodar` stojí dvě místa za `y`. Když slovo prstence dává svůj první glyf, zamíchané prstence dopadnou stejně nebo líp v 0,75 % (háčky jako v přepisu), ve 2,25 % (tři háčky `s` čtené `r`) a v 0,30 % (všechny čtené `s`); když jen `teodar` nedává nic, v 7,35 a 14,15 %; jen mezi samostatnými znaky v 15,30 a 22,45 %. U rukou 2 a 3 není nic (15,7 až 63,0 %). Je to jedno políčko rodiny I75.**

| výstup ze slova prstence | háčky | průměr největšího skóre | zamíchané prstence stejně nebo líp | krok |
|---|---|---|---|---|
| první glyf slova | jako v přepisu | 14,46 | 0,75 % | +2 ve všech šesti podobách |
| první glyf slova | jako `r` | 13,25 | 2,25 % | +2 ve všech šesti |
| žádný | jako v přepisu | 11,73 | 15,30 % | +2 v pěti, −17 v jedné |
| žádný | jako `r` | 11,07 | 22,45 % | +2 v pěti, −17 v jedné |

- **Co stopu nese** (krok o dvě místa, text, jak je psán, viděno proti čekanému z četností): `l`→`d` 388 proti 271,8; `y`→`k` 233 proti 124,9; `y`→`t` 126 proti 61,3 (přes slovo `teodar`); `o`→`l` 45 proti 4,8; s háčky jako `r` ještě `r`→`o` 310 proti 248,0. Jsou to nejsilnější dvojice švu ruky 1 vůbec; prstenec je má o dvě místa od sebe (`y l k`, `l s d`, `o v l`, `y dar teodar`).
- **Po podobách** (první řádek tabulky): 0,5 / 0,5 / 9,2 / 12,2 / 0,4 / 0,1 %; ve dvou podobách s řezem slov je to slabší.
- **Kontrola:** krok o dvě místa zasazený do tabulky švů ruky 1 podle prstence s položkami rozdanými znovu (deset takových kol) je vidět u 1 kola z 10, když se podle něj řídí 4,2 % všech švů, u 6 z 10 při 8,4 % (medián 2,1 %) a u všech deseti při 16,8 %. Bez zásahu 0 kol z 10. Přebytek u ruky 1 je přitom 364 švů z 9 004, tedy 4,0 %: ruka 1 má číslo, jaké zasazené pravidlo dává až při dvojnásobném přesunu, protože její přebytek sedí v několika těžkých políčkách švu. Kontrola říká, od kdy test vidí, ne kolik švů by pravidlo u ruky 1 řídilo.
- **Ruce 2 a 3:** 15,7 až 63,0 % ve všech čtyřech čteních.

Předpověď: první dvě čísla vyšla (čekala jsem kolem 2 % a 10 až 30 %); třetí ne: čekala jsem, že s háčky jako `r` nebude pod 5 % žádné čtení, a je tam 2,25 %.

Jak to číst: s pravidlem čtení, které je ve skriptu, ale nikdo ho předem nezdůvodnil, to vychází u ruky, která kolo psala, a jen u ní. V rodině I75 je ale takových řádků 35 pro každou z pěti skupin textu, a na té úrovni dá náhoda dva až tři. Kolo je jedno, takže to nejde zopakovat; rozhodla by jen předpověď řečená předem a ověřená jinde. Otázka přitom není „proč má slovo prstence dávat první glyf“, ale „proč právě `teodar`“ ([druhá recenze](docs/pozorovani/spojeni_recenze_2.md), nález 4): ostatní slova prstence čtená prvním glyfem tam můžou zůstat a číslo je stejně 7 až 14 %. `y`→`k` a `y`→`t` jsou navíc jedna známá věc, vysoký znak po `-y` (D18); stopa tedy říká, že prstenec má `y` dvakrát dvě místa před vysokým znakem a `l` dvě místa před `d`. Čtení háčků číslem hýbe mezi 0,3 a 2 %, a to je další volba, kterou nikdo neřekl předem.

Meze: první běh měl chybu v nule (pro každou podobu jiné rozdání, průměr šesti nezávislých rozdání dal falešně 0,00 %; výpis `_run_first`), opraveno; kontrola sází pravidlo do tabulky švů, ne do slov textu, a jen do textu, jak je psán; `f` a `p` jako jeden znak; vstup jsou jen samostatné znaky prstence. Recenze 8. 10.: [druhá](docs/pozorovani/spojeni_recenze_2.md), nález 4; kód bez chyby, oprava nuly potvrzena vlastním počtem (1,05 a 1,40 % při jiném semínku).

**Soubory:** `scripts/wheel_ring4_step.py`, `data/wheel_ring4_step_run.txt`, `data/wheel_ring4_step_run_first.txt` (první běh s chybou v nule), FAKTA I81

### Je šev řada a čtvrtý prstenec pootočené proti sobě?

Zúžený test díry z [I75](#je-sev-pootoceni-prstencu-skutecneho-kola): široké hledání vidělo zasazené „dva prstence proti sobě“ až od 37 % slov, takže o hlavní podobě hypotézy RemoteFox („rotuješ tak, aby se srovnaly různé věci, co já vím současný znak a poslední předchozího slova“) neříkalo skoro nic. Změřil agent; výpis jsem prošla. Rodina je malá: vstup (poslední glyf předchozího slova) se najde na jednom prstenci, výstup (první glyf slova) se čte na druhém na stejném úhlu po pootočení o φ; řada sedmnácti proti čtvrtému prstenci, oběma směry, úhel ze skutečných úhlů položek i z pořadí. Pět podob: φ stálé pro celý text, volné pro stránku, volné pro řádek, krok o jedno až tři místa po každém slově, φ nastavené prvním znakem řádku. Ruce 1, 2 a 3, šest podob textu, 90 políček. Nula: totéž kolo se znaky rozdanými znovu mezi místa. Kontrola: pravidlo zasazené do textu ruky 1 v 5, 10, 20 a 40 % slov, dodržené v 80 % příležitostí. Předpověď v docstringu před prvním během.

**Výsledek:** **řada a čtvrtý prstenec pootočené proti sobě šev nedělají líp než kolo se znaky rozdanými znovu: z 90 políček jsou pod 5 % dvě (náhodou 4,5), nejmenší 3,0 %. Pro jedno stálé pootočení to platí od pětiny slov a s výhradou od desetiny (při desetině vidí kontrola 3 ze 4 zasazených pravidel, na kterých se míra nevybírala, při pětině všechna 4); pro pootočení nesené jako stav od 5 % (první znak řádku) a od 10 % slov (krok po slově). Pod desetinou slov zůstává otevřené.**

| část rodiny | zamíchaných kol | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|
| stálé φ pro celý text | 2 000 | 38,4 / 38,6 / 8,5 / 20,5 / 19,6 / 15,4 | 37,6 / 42,2 / 94,5 / 81,3 / 55,8 / 40,1 | 92,1 / 85,7 / 35,9 / 60,7 / 9,4 / 6,4 |
| φ volné pro stránku | 500 | 23 / 33 / 58 / 67 / 42 / 51 | 83 / 85 / 50 / 57 / 75 / 82 | 55 / 48 / 39 / 38 / 29 / 36 |
| φ volné pro řádek | 80 | 98 / 90 / 19 / 85 / 82 / 81 | 51 / 28 / 26 / 51 / 66 / 16 | 14 / 100 / 65 / 92 / 100 / 39 |
| krok po každém slově | 300 | 85 / 93 / 45 / 93 / 89 / 19 | 23 / 36 / 3 / 48 / 4 / 54 | 65 / 46 / 27 / 24 / 30 / 13 |
| φ z prvního znaku řádku | 500 | 59 / 81 / 95 / 63 / 91 / 57 | 19 / 30 / 17 / 17 / 20 / 7 | 70 / 97 / 79 / 88 / 96 / 97 |

Čísla jsou podíl zamíchaných kol, která dopadla stejně nebo líp, v procentech, v šesti podobách textu (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova / bucket).

- **Ruka 1, která kolo psala, nevyčnívá v žádné části.**
- **Skutečné úhly proti pořadí položek:** líp nevyšlo ani jedno.
- **Kontrola:** od 10 % slov test zasazené stálé pootočení pojmenuje správně, včetně směru a úhlu, u šesti pravidel ze sedmi; tři z nich jsou ale ta, na kterých se míra vybírala, z odložených jsou to 3 ze 4 (čtvrté až od 20 %). Při 5 % nevidí žádné. Každý řádek kontroly je jeden zasazený text. Krok po slově vidí od 10 %, stav z prvního znaku řádku od 5 %, φ volné pro stránku od 12 až 20 %, pro řádek od 9 % (psané celé řádky) nebo až od 40 % (slova rozptýlená). Zamíchaný text, kde není co najít: 14,4 / 35,4 / 85,0 / 27,0 / 8,8 %.
- **Stopa, vybraná po prohlédnutí:** krok po slově u ruky 2, opatrný řez 3,0 % a samostatná slova 4,0 %; pravidlo je v každé podobě jiné a ruka 2 přes šest podob má 10,3 %.
- **Vedlejší věc o textu, ne o kole:** proti prvním znakům rozdaným znovu uvnitř stránky je pod 5 % sedm políček z 54 (náhodou 2,7); tatáž políčka proti zamíchanému kolu mají 3 až 98 %. Vypadá to na závislost prvního znaku na místě slova v řádku, kterou zachytí jakékoli kolo; změřené jako fakt to není.

Předpověď: že rukopis nic neukáže, vyšlo. Nevyšlo, že stálé pootočení bude vidět od 10 % mírou pořadí (sílu dala až jiná míra a menší rodina; první verze je ve výpisu `_run_first`), a že krok bude vidět od 5 % (až od 10 %).

Meze: pod 10 % slov test stálé pootočení nevidí; kontrola je jen na ruce 1 v textu, jak je psán; pravidlo mluví nejvýš o 35 až 50 % švů (`q`, `ch`, `sh`, `n` na kole nejsou); krok jen o jedno až tři místa, stav jen první znak řádku; první prstenec proti čtvrtému se nezkoušel; kolo je čtené podle přepisu, tedy se třemi háčky čtvrtého prstence jako `s`, ačkoli jsou podle [I79](#jsou-hacky-ctvrteho-prstence-ktere-prepis-cte-r-a-s-jeden-tvar) jeden tvar s těmi, které čte `r`; s háčky čtenými jednotně jako `r` vyjde totéž (7 políček z 90 pod 5 %, nejmenší 1,33 %; ruka 1 u stálého pootočení 3,5 až 18,5 %; `data/wheel_two_rings_hooks_run.txt`); druhá nula ze zadání použít nešla (drží přesně to, co pravidlo čte). Recenze 8. 10.: [druhá](docs/pozorovani/spojeni_recenze_2.md), nález 6; asi 600 řádků kódu zůstalo nečtených.

**Soubory:** `scripts/wheel_two_rings.py`, `data/wheel_two_rings_run.txt`, `data/wheel_two_rings_run_first.txt` (první verze, jen kontroly), `scripts/wheel_two_rings_hooks.py`, `data/wheel_two_rings_hooks_run.txt` (háčky jako `r`), [poznámky](docs/pozorovani/spojeni_dva_prstence.md), FAKTA I80

### Je šev pootočení prstenců skutečného kola?

Teorie 2 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md), slovy RemoteFox (8. 10. 2026): „koukej, co se stane, když najdeš ty písmena v tom kole … a observuj, co se děje, když rotuješ třeba tak, aby se srovnaly různé věci, co já vím současný znak a poslední předchozího slova.“ Změřil agent; výpis jsem prošla. Rodina pravidel: vstup (poslední glyf předchozího slova, první glyf řádku, znak sloupce na f66r nebo f49v, položka čtvrtého prstence) se najde na prstenci, výstup (první nebo poslední glyf slova, začátek, koncovka) je to, co stojí o pevný počet míst dál, nebo na druhém prstenci po pootočení; se stavem i bez. 22 594 pravidel krát vztahů na každém z 30 textů (ruce 1, 2, 3, 5 a dohromady × šest podob), 35 řádků tabulky a 1 050 políček; k tomu oba listy se sloupcem znaků. Proti starším zkouškám (I43, I36) je nové skutečné pořadí znaků na prstencích. Nula: kolo se znaky rozdanými znovu mezi místa, text se nemění.

**Výsledek:** **jako celek šev na skutečném kole nevychází líp než na kole se znaky rozdanými znovu: vzácných políček je 61 z 1 050, u zamíchaných kol průměrně 51,4 (25,5 %). U rukou 2, 3 a 5 krok po prstenci ne (do 7 až 13 % slov, měřeno jedním zasazeným textem ruky 3). U ruky 1, která kolo psala, vyšel čtvrtý prstenec s krokem o dvě místa na úrovni, kterou kontrola dává zasazenému kroku v 7 až 13 % slov (1,7 až 2,4 %); stojí to ale na tom, že slovo prstence dává jako výstup svůj první glyf, a mezi jednotlivými znaky to není (17 %). Dva prstence proti sobě: slabé, zasazené pravidlo by hledání vidělo až od 37 % slov.** Tuhle díru zavřel zúžený test ([zápis](#je-sev-rada-a-ctvrty-prstenec-pootocene-proti-sobe), I80): řada a čtvrtý prstenec proti sobě šev nedělají, a test to vidí od 10 až 20 % slov.

| zasazené pravidlo | hledání ho vidí od | parametr trefen |
|---|---|---|
| krok po řadě (+5) | 13 % vyměněných slov spolehlivě, 7 % na hraně | už při 3 % |
| dva prstence proti sobě (40°) | až 37 % slov | od 26 % |
| stav = první znak řádku | 1,4 % slov | ano |
| zarovnání, které vydrží | 1,6 % slov | ano |

Tři stopy, žádná po započtení hledání pevná:

- **Začátek slova čtený z řady přes rozdíl míst posledních znaků dvou předchozích slov:** jediný řádek z 35, který vyčnívá (0,10 až 0,15 % zamíchaných kol, krát 35 řádků 3,5 až 5,3 %). Stálý posun ale vychází v každé ruce jiný, stojí hodně na krátkém textu ruky 5 (bez ní 1,6 až 1,9 %) a je hlavně v podobách po řezu.
- **Čtvrtý prstenec čtený ob jedno místo a šev ruky 1** (ruky, která kolo psala): po `y` → `k` nebo `t`, po `l` → `d`, po `r` → `a`, po `o` → `l`, po `s` → `o`; 908 zásahů proti 582,8 čekaným na 7 396 švech, ve všech šesti podobách; zamíchaná kola stejně dobrá v 1,7 až 2,4 %. Vybráno po prohlédnutí. Na textu mimo hledání se to nepotvrdilo (rychlý počet hlavní relace): první prstenec kola po směru hodin 11 švů z 51 (při přeházení pořadí 7,2; 7 %), třetí 6 z 26 (21 %), řádky f66r 19 z 219 (19,3). Po [recenzi](docs/pozorovani/spojeni_recenze.md) (nález 2): krok po prstenci má u ruky 1 v šesti podobách 1,20 / 2,25 / 11,50 / 27,95 / 0,95 / 0,50 % a řádek 1,65 %, tedy tam, kde kontrola hlásí nález (ruce 2 a 3 mají 52,50 až 81,30 %, ruka 5 13,55 až 89,00 %). Stopa stojí celá na pravidle skriptu, že slovo prstence dává svůj první glyf (`y` → `t` přes `teodar`, `r` → `a` přes `aiin` a `ar`): čteno jen z jednotlivých znaků vyjde 17,7 až 35,7 %, řádek 17,0 % (vlastní počet recenze, 1 000 kol). Tím sedí s I74, který bere jen znak proti znaku a pro týž krok dává 64,8 %. Dopočet ve čtyřech čteních a s kontrolou je [tady](#rika-krok-po-ctvrtem-prstenci-sev-ruky-1-a-stoji-to-na-tom-jak-se-prstenec-cte) (I81): stopa přežila i čtení háčků jako `r` (2,25 %), ale jen s tím pravidlem čtení.
- **„Nastav kolo tak, aby dva znaky vedle slova stály proti sobě“ na f66r** (znění RemoteFox): po takovém natočení řady stojí proti položce slova znak, kterým slovo začíná nebo končí, u 7 slov ze 14 (rozdání skupin znaků 4,2; 2,5 až 3,6 %). Jedna ze tří zkoušek toho druhu a stojí na zarovnání z I70, které neobstálo (I79).

Naprázdno: šev jako dva prstence proti sobě (průměr řádku 77 %), první znak řádku jako stav (12 až 65 %), znak sloupce na f66r a f49v jako vstup nebo stav (3 řádky z 56 pod 5 %, náhodou 2,8).

Meze: kolo je jedno, takže půlení textu nepomáhá; `f` a `p` jako jeden znak; oba konce švu má na řadě jen 34 až 39 % švů rukou 1, 2 a 3 (ruka 5 42 až 47 %), polovina je jen první znak; kontrola je jedna realizace na každý podíl, jen na ruce 3 a jen s krokem po řadě, krok po čtvrtém prstenci zasazen nebyl. Stopy jsou vybrané po prohlédnutí. [Recenze](docs/pozorovani/spojeni_recenze.md) 8. 10. ověřila, že nula skutečné kolo nezvýhodňuje (60 zamíchaných textů ruky 3: průměr 0,51 / 0,46 / 0,46).

**Soubory:** `scripts/wheel_rotation_search.py`, `data/wheel_rotation_search_run.txt`, `data/wheel_rotation_search_within_run.txt`, [poznámky](docs/pozorovani/spojeni_otaceni.md), FAKTA I75

### Kde v odstavcích f66r a f49v stojí číslované znaky a co stojí u druhých řádků?

Teorie 9 a 10 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md), do rána jen rychlé počty; tohle je jejich přepočet skriptem. Znak sloupce patří k řádku, se kterým se páruje výškou (`f66r_figure.paired_off`); řádek má odstavec a místo v něm. Číslované znaky na f66r jsou 169, 172 a 195 (ten čte RemoteFox jako 172); rychlý počet bral jen první dva. Nula je přesná: číslované znaky rozdané mezi 32 znaků, které mají řádek. Totéž pro sloupec f49v. Dál řádky, jejichž první slovo začíná na `sair` nebo `saiir`, na listu i v knize; a podoba stejnolehlých řádků dvou odstavců. Předpovědi nejsou: přepočet toho, co bylo viděno.

**Výsledek:** **slabé, a slabší, než stálo: 169 a 172 stojí u druhých řádků odstavců, které začínají na `t`, ale 195 tam nestojí. Se všemi třemi číslovanými znaky jsou u druhých řádků dva ze tří (5,65 %; u odstavců na `t` 0,60 %); bez 195 dva ze dvou (2,02 % a 0,20 %). Řádky na `sair` jsou na listu všechny tři druhé řádky odstavců (0,20 %), v knize jinde ne. Odstavce nejsou tatáž věta ve variantách.**

| odstavec | řádků | první slovo | znaky před řádky | druhý řádek začíná |
|---|---|---|---|---|
| 1 | 7 | `pdaiin` | `y` `o` `s` `sh` `y` `d` `o` | `sair` |
| 2 | 6 | `tocpheey` | `f` 169 `x` `air` `d` `sh` | `dsholdaiir` |
| 3 | 4 | `pchof` | `y` `f` `f` `y` | `dalcheeeky` |
| 4 | 3 | `psheody` | `d` `s` `f` | `sair` |
| 5 | 12 | `todeeey` | `c` 172 `x` `o` 195 `l` `r` `t` `o` `x` `p` `d` | `saiir` |

- **Číslované znaky f66r:** 169 u druhého řádku druhého odstavce, 172 u druhého řádku pátého, 195 u pátého řádku pátého. Znaky bez řádku jsou dva (`o` mezi třetím a čtvrtým odstavcem, `t`).
- **f49v:** číslované znaky jsou čtyři; 164 stojí u druhého řádku druhého odstavce, třikrát 140 u šestého, prvního a čtvrtého řádku. U druhého řádku tedy jeden ze čtyř (40,77 %); jen znak, který je ve sloupci jednou, jeden z jednoho (11,54 %).
- **`sair`, `sair`, `saiir`:** druhé řádky odstavců 1, 4 a 5; druhých řádků je 5 z 32. V knize mimo f66r začíná takhle jeden druhý řádek ze 735 (0,14 %) a 13 jiných řádků z 3 363 (0,39 %): jinde to s druhým řádkem nejde.
- **Odstavce jako varianty:** podoba stejnolehlých řádků dvou odstavců 0,223, při novém pořadí řádků uvnitř odstavců 0,214 (19,2 %).

Meze: tři číslované znaky a pět odstavců; „druhý řádek odstavce na `t`“ i „začíná na `sair`“ jsou rysy vybrané po prohlédnutí listu, žádná rodina rysů se nezkoušela; jestli 195 mezi číslované patří, záleží na čtení (jako 172 ano). Bez recenze.

**Soubory:** `scripts/f66r_paragraphs.py`, `data/f66r_paragraphs_run.txt`, FAKTA I82

### Je znak sloupce f66r počet nebo úhel na kole?

Teorie 20 a 21 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md). Slovy RemoteFox (8. 10. 2026): „možná je to geometrické, možná jsou tam nějaké indexy, ala odpočítej stejné počty od začátku.“ Znak sloupce, který stojí v řadě sedmnácti, má v ní místo od jedné (`r` dvě, 4 a 12; `p` jako `f`, 195 jako 172); `s`, `sh` a `air` žádné nemají. (20) Počet se odpočítá po prstenci 1, 3 nebo 4 od jeho začátku po směru zápisu nebo proti němu a položka, na kterou padne, se položí vedle slova sloupce u toho znaku a vedle prvního slova jeho řádku; nebo se odpočítá po řádku. Patnáct měr, k nim dvanáct čísel přidaných po prvním běhu (podoba celého slova s položkou). (21) Znak má v řadě čtyři úhly, jeden ve čtvrtině; položky prstenců 1, 3 a 4 do 5° od nich jsou položky u slova. Nula: počty, u teorie 21 skupiny znaků, rozdané znovu (20 000krát a 2 000krát). Předpověď v docstringu: po započtení všech měr nic pod 5 %.

**Výsledek:** **slabé: jedna stopa na hraně a jinak nic. Když se místo znaku v řadě odpočítá od konce prvního prstence, tři slova sloupce ze 13 padnou na položku, která je jim podobná aspoň ze 60 % (`saiin` na `saiin`, `qokal` na `qokar`, `ykeol` na `shkeal`; při rozdání počtů 0,54; 0,97 %). Přes všech 27 čísel naráz má aspoň jedno stejně vzácné 3,6 % rozdání. Na f49v se to nezopakovalo, a úhel nevyšel vůbec.**

| slovo sloupce | znak, u kterého stojí | místo znaku v řadě | položka prvního prstence, tolikátá od konce | podoba |
|---|---|---|---|---|
| `saiin` | `o` | 1 | `saiin` (298°) | 1,00 |
| `qokal` | `r` | 12 | `qokar` (222°) | 0,80 |
| `ykeol` | `x` | 6 | `shkeal` (259°) | 0,60 |
| `qor` | `y` | 15 | `r` (198°) | 0,33 |
| `rary`, `fary` | `y` | 15 | `r` (198°) | 0,25 |
| `dary` | `f` | 9 | `d` (248°) | 0,25 |
| `salf`, `qotesy`, `ykaly`, `doly`, `qolsa`, `raral` | | | | 0,00 |

- **Míra z prvního běhu:** slovo sloupce začíná nebo končí prvním glyfem položky u 5 slov ze 13 (při rozdání 1,2; 0,3 %); první slovo řádku začíná prvním glyfem položky u 5 řádků z 27 (2,1; 4,1 %). Ostatní prstence a směry 23,7 až 100 %; odpočítání po řádku nic (0 a 1 zásah).
- **Tentýž znak nedává totéž slovo:** u `o` (místo 1) stojí `saiin` i `qolsa`, u `y` (15) `rary`, `qor` i `fary`. Funkce „znak → slovo“ to tedy být nemůže, nanejvýš s něčím dalším.
- **f49v** (sloupec znaků bez sloupce slov; předpověď „nevyjde“ zapsaná před během): první slovo řádku začíná prvním glyfem položky u 1 řádku ze 17, při rozdání 1,5 (85,9 %).
- **Úhel (21):** průměrná podoba slova a nejpodobnější položky u znaku, u kterého slovo stojí, 0,368 proti 0,345 při rozdání skupin (23,4 %); u všech znaků slova 0,442 proti 0,447 (56,5 %); bez dvou slov viděných předem 69,2 a 92,2 %. Každý znak má čtyři úhly a slovo si něco podobného najde vždycky.
- **Co z toho zůstává jako pozorování:** `saiin` stojí ve sloupci u skupiny `o` 195 `l`, a čte-li se 195 jako 172, je to šev řady (konec 172, začátek `o l`); na kole stojí `saiin` jako poslední položka prvního prstence přesně nad tím švem (298°; řada má 172 na 297° a `o` na 309°). Je to jedno slovo, a běžné (126krát v knize).

Meze: kontrola se známou odpovědí není; druhá tabulka a celá teorie 21 jsou přidané po prohlédnutí první; třináct slov; `r` má dva počty a bere se lepší; je to dvacátá a jednadvacátá teorie nad týmiž patnácti slovy. Nula rozdává počty mezi 29 výskytů znaků, ačkoli tentýž znak má všude tentýž počet: při rozdání mezi 11 různých znaků vyjde přes všech 27 čísel 0,6 %, při náhodném pořadí řady 4,2 %, a tři podobná slova jsou v obou 2 %, ne 0,97 %. Tři jmenované dvojice stojí na tom, že konec prvního prstence čteme `saiin` a `dydas` jako dvě položky, kdežto přepis má čtyři (`s` `aiin`, `dy` `das`): s položkami podle přepisu zmizí a nastoupí `o` s `aiin` a `r` s `okal` (přes všechna čísla 2,5 %), s jedinou spojenou položkou je to 37 až 38 %. Stopa „něco u konce prvního prstence“ zůstává, jmenovaná slova ne ([třetí recenze](docs/pozorovani/spojeni_recenze_3.md), nález 7, vlastní počty).

**Soubory:** `scripts/f66r_counting.py`, `data/f66r_counting_run.txt`, FAKTA I83

### Jsou slova sloupce f66r blíž tomu, co je psáno na kole, než stejně vzácná slova knihy?

Teorie 22 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md); postřeh RemoteFox (8. 10. 2026) „v kruhu máme totiž taky `sa l y`“ a „mi neříkej, že to tam není, když je to stejný list pergamenu“. Teorie 18 počítala slova psaná položkami kola přesně (tři z patnácti proti 0,68); tady totéž pro podobu. Tvary kola jsou položky prstenců 1, 3 a 4 a každý běh dvou až čtyř položek jednoho prstence vedle sebe, po směru zápisu i proti němu. Skóre slova je podoba s nejpodobnějším tvarem (jedna minus editační vzdálenost v glyfech přes delší délku), skóre sloupce průměr přes patnáct slov. Nula: za každé slovo sloupce jiné slovo knihy stejně časté (polovina až dvojnásobek výskytů; u slova, které v knize není, slova s jedním výskytem) a nejvýš o glyf delší nebo kratší, 20 000 takových sloupců. Kalibrace: totéž pro každou patnáctici popisků jdoucích za sebou na jiné stránce. Předpověď v docstringu před prvním během.

**Výsledek:** **platí s výhradou, a je to táž věc jako teorie 18, ne nová: tři slova sloupce jsou na kole psaná celá (`saiin` jako položka, `saly` jako `sa` `l` `y`, `dary` jako `y` `dar` s položkami v opačném pořadí) a `saly` i `dary` mají ve sloupci po dvou sourozencích o glyf vedle. Proto je průměrná podoba sloupce 0,757 proti 0,634 u stejně vzácných a stejně dlouhých slov knihy (0,02 % tažených sloupců); jen s tvary po směru zápisu 0,41 %, jen s celými položkami 1,46 % (přepočet 12. 10.; 8. 10. to bylo 0,63 % a 31,43 %). Osm slov mimo obě rodiny a `saiin` kolu blíž není (26,00 %). Poctivá síla je podle [třetí recenze](docs/pozorovani/spojeni_recenze_3.md) mezi 1 : 15 a 1 : 170, ne 1 : 5 000.**

**Přepočet 12. 10. 2026** (RemoteFox: přepočítat kapitoly o slovech sloupce). Skript puštěný znovu s dnešním čtením kola; je to přeměření, které po změně čtení na `saly` čekalo v [TODO](TODO.md). Různých tvarů kola je 696 místo 704. Tabulky níž jsou z běhu 8. 10.; kde se liší, platí tohle:

| co | 8. 10. | 12. 10. |
|---|---|---|
| všech 15 slov, položky a běhy oběma směry | 0,757 proti 0,634 (0,02 %) | 0,757 proti 0,634 (0,03 %) |
| 8 slov mimo rodiny a `saiin` | 0,669 proti 0,640 (25,40 %) | 0,669 proti 0,640 (26,00 %) |
| jen po směru zápisu, všech 15 | 0,705 proti 0,624 (0,63 %) | 0,711 proti 0,625 (0,41 %) |
| jen celé položky, všech 15 | 0,612 proti 0,595 (31,43 %) | 0,672 proti 0,597 (1,46 %) |
| jen celé položky, 8 slov mimo rodiny a `saiin` | 0,604 proti 0,604 (50,30 %) | 0,604 proti 0,606 (51,80 %) |
| 4. prstenec sám | 0,608 proti 0,512 (0,24 %) | 0,594 proti 0,519 (1,23 %) |
| jedno slovo z každé rodiny, 4. prstenec | 5,90 % | 16,64 % |
| patnáctice popisků stejně vysoko nebo výš než f66r | 1 z 54 | 2 z 54 |

- **Hlavní číslo a závěr drží:** sloupec je kolu blíž kvůli třem slovům psaným celým a jejich sourozencům; osm slov mimo ně blíž není.
- **Jedna věta výsledku přestala platit:** „jen s celými položkami nic“. Od té doby, co se první prstenec čte `saly` jako jedna položka, mají `sals` a `salf` nejblíž celé slovo (dřív běh `sal`), a míra jen s celými položkami dává 1,46 %. Je to táž rodina, ne nová shoda.
- **Čtvrtý prstenec sám zeslábl** (1,23 % místo 0,24 %; s jedním slovem z rodiny 16,64 % místo 5,90 %).
- **Kapitoly na stránce analýzy** ([čáry](remotefox_analyza_kola.md#column-words-linked-to-the-wheel), [části](remotefox_analyza_kola.md#column-words-in-parts)): výpisy `f66r_wheel_lines.py` a `f66r_wheel_parts.py` vyšly do písmene stejně jako 8. a 9. 10.

| tvary kola | různých tvarů | všech 15 slov | 8 slov mimo rodiny a `saiin` |
|---|---|---|---|
| položky a běhy, pořadí položek oběma směry | 704 | 0,757 proti 0,634 (0,02 %) | 0,669 proti 0,640 (25,40 %) |
| položky a běhy jen po směru zápisu | 393 | 0,705 proti 0,624 (0,63 %) | 0,665 proti 0,630 (21,47 %) |
| jen celé položky, bez běhů | 69 | 0,612 proti 0,595 (31,43 %) | 0,604 proti 0,604 (50,30 %) |

| slovo sloupce | výskytů v knize | nejpodobnější tvar na kole | podoba | průměr u slov k porovnání |
|---|---|---|---|---|
| `saiin` | 126 | `saiin` | 1,00 | 0,73 |
| `saly` | 3 | `saly` (`sa` `l` `y`) | 1,00 | 0,61 |
| `dary` | 21 | `dary` (`y` `dar`, položky v opačném pořadí) | 1,00 | 0,66 |
| `qokal` | 194 | `qokar` | 0,80 | 0,77 |
| `rary`, `fary` | 4, 0 | `dary` | 0,75 | 0,62, 0,59 |
| `sals`, `salf` | 1, 0 | `sal` (`sa` `l`) | 0,75 | 0,59 |
| `doly` | 5 | `dol` (`d` `o` `l`) | 0,75 | 0,63 |
| `qor` | 20 | `or` | 0,67 | 0,66 |
| `ykeol` | 14 | `lkeeol` | 0,67 | 0,66 |
| `qotesy` | 0 | `otey` | 0,67 | 0,59 |
| `ykaly` | 6 | `vsaly` | 0,60 | 0,64 |
| `qolsa` | 0 | `lsa` | 0,60 | 0,59 |
| `raral` | 0 | `daram` | 0,60 | 0,59 |

| prstenec | průměrná podoba | u tažených sloupců | tolik nebo víc | s jedním slovem z každé rodiny (11 slov) | u tažených | tolik nebo víc |
|---|---|---|---|---|---|---|
| všechny tři | 0,757 | 0,634 | 0,02 % | 0,714 | 0,642 | 2,93 % |
| první | 0,714 | 0,586 | 0,01 % | 0,688 | 0,594 | 0,92 % |
| třetí | 0,556 | 0,539 | 29,98 % | 0,553 | 0,545 | 41,28 % |
| čtvrtý | 0,608 | 0,512 | 0,24 % | 0,579 | 0,517 | 5,90 % |

- **Slov podobných tvaru kola aspoň ze 75 %** je 9 z 15, u tažených sloupců 4,15 (0,53 %).
- **Bez tří slov psaných přesně** (`saiin`, `saly`, `dary`) je průměrná podoba zbylých dvanácti 0,696 proti 0,625 (2,19 %).
- **Rodiny:** sloupec má `rary` `dary` `fary` a `sals` `saly` `salf`; když je jedno z rodiny na kole, druhá dvě jsou mu blízko, kdežto tažená slova jsou nezávislá. Proto druhý sloupec tabulky: z každé rodiny jen první slovo sloupce, které samo na kole není (`rary`, `sals`). To je k listu přísné jen napůl: vypadnou sice `dary` a `saly`, která na kole jsou celá, ale ponechaná `rary` a `sals` mají 0,75 právě díky nim.
- **Rodiny držené i v tažených sloupcích** (přidáno po tom): rodina se v taženém sloupci postaví z jednoho taženého slova a dvou odvozených záměnou téhož glyfu na témž místě jako ve sloupci (`d` a `f` na začátku; `y` a `f` na konci), 3 000krát. Všechny tři prstence 0,757 proti 0,626 (tak vysoko žádný tažený sloupec), první prstenec 0,714 proti 0,580 (žádný), čtvrtý 0,608 proti 0,505 (0,77 %), třetí 0,556 proti 0,533 (27,33 %). Podle [třetí recenze](docs/pozorovani/spojeni_recenze_3.md) je „žádný z 3 000“ přestřelené o řád: odvození sourozenci jsou většinou neslova (z trojice jsou v knize průměrně 1,36 slova, ve sloupci 2 ze 3); při férovějších stavbách rodin vyjde 0,07 až 0,33 %. Počítáno po jednotkách (dvě rodiny a devět slov) mají tři jednotky s přesnou shodou 0,58 % tažených sloupců; jen po směru zápisu má list dvě a tolik má 6,4 % (vlastní počty recenze).
- **Kalibrace na popiscích:** sloupec f66r leží 0,122 nad svými slovy k porovnání; 54 patnáctic popisků z 30 jiných stránek leží v průměru 0,036 nad svými a výš než f66r je jedna (f75v, 0,135; pět nejvyšších f75v 0,135, f75v 0,105, f69r 0,100, fRos 0,098, f73r 0,095). S jedním slovem z každé rodiny leží f66r na 0,072 a stejně vysoko nebo výš je 11 patnáctic z 54; to srovnání je k listu přísné, protože popiskům jejich rodiny zůstaly. Jen s tvary po směru zápisu je stejně nebo výš než f66r 8 patnáctic z 54, s celými položkami 30; patnáctice z f75v, která je výš, je ze šesti samostatných značek, každé s podobou 1,00 (vlastní počty recenze). „Druhý z 55“ tedy říká, že popisky jsou kolu o něco blíž a f66r má navíc dva běhy.

Předpověď: že první prstenec to ponese a třetí nic, vyšlo; čekala jsem 1 až 10 % pro všechny tři prstence (vyšlo 0,02 %, po opravě na rodiny 2,93 %) a nic u čtvrtého (vyšlo 0,24 %, po opravě 5,90 %).

Jak to číst: je to postřeh RemoteFox doslova, ne víc. `sa` `l` `y` na začátku prvního prstence je slovo sloupce `saly`, a ve sloupci vedle něj stojí `sals` a `salf`. K tomu `saiin`, běžné slovo, a `dary`, které na kole stojí jen jako dvě položky v opačném pořadí (`y` `dar`; čteno po směru `ydar`, proti směru `rady`). „Slovník téhož druhu“, jak tu stálo, čísla nenesou: druh slova (střed `ar`, `al`, `ol`) vysvětlí třetinu přebytku a osm slov mimo rodiny kolu blíž není ([třetí recenze](docs/pozorovani/spojeni_recenze_3.md), nálezy 1 a 2). Pravidlo, kterým by slovo sloupce z kola vzniklo, to nedává.

Meze: kontrola se známou odpovědí není; různých tvarů kola je 704 a krátké se najdou skoro v čemkoli (průměr u slov k porovnání je 0,59 až 0,77); které slovo z rodiny nechat, jsem zvolila po první tabulce, a nulu s rodinami jsem přidala až po ní; 54 patnáctic dává rozlišení jen po dvou procentech; „proti směru“ tu znamená položky běhu v opačném pořadí, každou čtenou po směru, a to je třetí způsob čtení, ne čtení pozpátku; test vznikl po tom, co byly všechny tři shody vidět. Recenze 8. 10.: [třetí](docs/pozorovani/spojeni_recenze_3.md), nálezy 1 až 5; chybu v kódu nenašla a nula je férová (jiné rozumné nuly dají 0,01 až 0,05 %).

**Soubory:** `scripts/f66r_words_from_wheel.py`, `data/f66r_words_from_wheel_run.txt`, `data/f66r_words_from_wheel_run_first.txt` (první běh, bez kalibrace a bez řádku s rodinami), FAKTA I84

### Je sloupec slov f66r blízko právě kolu f57v, a záleží na pořadí položek na kole?

Dvě otázky, které [předchozí zápis](#jsou-slova-sloupce-f66r-bliz-tomu-co-je-psano-na-kole-nez-stejne-vzacna-slova-knihy) (I84) nechal: seznamy popisků z jiných stránek jsou kolu blízko taky, takže může jít o vlastnost kruhových textů a popisků obecně; a sloupec může být kolu blízko jen tím, že píše písmeny, která kolo má jako značky. (1) Stejná míra jako v I84 proti každému kruhovému textu knihy: 25 stránek s aspoň 48 slovy v lokusech kruhů a paprsků, jejich položky jsou slova, tvary položky a běhy dvou až čtyř vedle sebe; u každého, o kolik sloupec leží nad svými slovy k porovnání (150 na slovo, stejný vzorek pro všechna kola). (2) Přísněji: všechna kola jen s celými položkami; a f57v jen ze slov, bez samostatných značek. (3) Pořadí: položky každého prstence f57v přeházené mezi místa, 1 000krát. Předpověď v docstringu před prvním během: f57v bude mezi třemi nejvyššími. Přísnější varianty a pořadí jsem přidala po prvním běhu.

**Výsledek:** **kolo f57v je první z 26 kruhových textů (sloupec leží 0,122 nad slovy k porovnání; druhý f73v 0,074; ostatní mají průměr 0,004), ale jen díky značkám psaným vedle sebe: s celými položkami je deváté z 26 a z vlastních slov kola není nic (0,019; 29,72 %). Na pořadí položek záleží (přeházené prstence dají 0,683 proti 0,757; tolik nebo víc 0,2 % přeházení), a nese to jediné místo: `sa` `l` `y` na začátku prvního prstence. Přesně `saly` dá 0,6 % přeházení; `dary` 12,9 %, `saiin` každé.** Obojí ale platí jen při našem čtení toho místa jako tří položek: přepis tam má `v.sal,y` a na konci prstence `s,aiin`, a `sa` `l` `y` i `saiin` jsou naše dělení a spojení (`scripts/f57v_reading.py`, `SPLIT` a `JOINED`). Je-li `saly` na kole jedno slovo, přeházení položek ho zachová a zkouška pořadí o něm nic neříká (jako u `saiin`); pak je to slovo, které má kolo i sloupec, a varianta „jen celé položky“ stoupne z 0,612 na 0,672. Po započtení patnácti slov je 0,6 % asi 2,7 %; jen s běhy po směru zápisu vychází průměr 0,705 proti 0,654 (1,6 % místo 0,2 %), přesně psaná slova 2 proti 1,07 (7,3 %) a `saly` 0,4 % ([čtvrtá recenze](docs/pozorovani/spojeni_recenze_4.md), vlastní počty).

| slovo sloupce | nejpodobnější tvar skutečného kola | podoba | při přeházení položek v průměru | přeházení se stejnou nebo větší |
|---|---|---|---|---|
| `saly` | `saly` | 1,00 | 0,65 | 0,6 % |
| `dary` | `dary` | 1,00 | 0,79 | 12,9 % |
| `salf` | `saly` | 0,75 | 0,60 | 30,5 % |
| `doly` | `dol` | 0,75 | 0,63 | 37,5 % |
| `sals` | `saly` | 0,75 | 0,67 | 41,4 % |
| `fary` | `dary` | 0,75 | 0,64 | 44,5 % |
| `qolsa`, `qor`, `rary` | `ylsa`, `or`, `dary` | 0,60 až 0,75 | 0,55 až 0,67 | 50,1 až 54,8 % |
| `saiin`, `qokal`, `ykeol`, `qotesy`, `ykaly`, `raral` | | | | 100 % |

- **Proti kruhovým textům:** f57v 0,122, f73v 0,074, f69r 0,057, f67r1 0,054, f68v2 0,050; nejníž f86v4 −0,086. f57v leží 2,9 rozptylu nad ostatními 25. Jen s celými položkami vede f73v (0,064) a f57v je deváté (0,017; 0,6 rozptylu).
- **Slov psaných přesně** je na skutečném kole 3, při přeházení položek v průměru 1,17 (tři nebo víc v 0,5 %).
- **Rozklad:** stejně vzácná slova knihy 0,634; sloupec na kole s přeházenými položkami 0,683; sloupec na skutečném kole 0,757. První krok je abeceda (sloupec píše písmeny, která kolo má jako značky, a `saiin` je položka při každém pořadí), druhý pořadí, a ten nese `sa` `l` `y`.

Jak to číst: z ranního „sloupec je slovník kola“ zbývá jedna věc, a je to postřeh RemoteFox doslova: první prstenec začíná za značkou `v` znaky `s` `a` `l` `y` (přepis `sal,y`, naše čtení `sa` `l` `y`; mezery mezi položkami 16,7 a 20,6 bodu) a `saly` je slovo sloupce f66r, které má ve sloupci dva sourozence (`sals`, `salf`) a v knize stojí jinak třikrát. Jestli je to na kole jedno slovo psané zeširoka, nebo tři značky, mezery na skenu nerozhodnou:

![Spoj prvního prstence: saiin, čára začátku, značka v, saly a soeos](images/teorie/f57v_zacatek_prvniho_prstence.jpg)

- **Mezery:** mezi `sa` a `l` je 16,7 bodu skenu a mezi `l` a `y` 20,6; to je čtvrtá a šestá nejmenší z 53 mezer mezi položkami prvního prstence (medián 37,3). Před `sa` je 30,4 (za značkou `v`), za `y` 49,1 (před `soeos`). To jsou mezery podle úhlů položek ve čtení.
- **Mezery změřené v inkoustu** (první prstenec rozvinutý ze skenu do pásu, mezera je aspoň 3 body bez inkoustu): přes celou výšku pásu vyjde mezi `sa` a `l` 9,0 bodu a mezi `l` a `y` 21,6; uvnitř slov je medián 7,1, mezi položkami 32,2. Napsala jsem z toho, že `sal` je jeden kus. [Pátá recenze](docs/pozorovani/spojeni_recenze_5.md) ukázala, že 9,0 je vzdálenost od `a` ke špičce dlouhého tahu `l`, který pod `a` zabíhá, ne mezera mezi písmeny: s pásem jen ve výšce těl písmen vyjde `sa`–`l` 18,5 a `l`–`y` 25,5 (její odhad, pás zvolený od oka). Obě mezery jsou pak na stejné hraně, menší než skoro všechny mezery mezi položkami a větší než skoro všechny mezery uvnitř slov; ve slovech téhož prstence (`dal`, `ddal`, `okal`) se `l` k `a` přimyká. Srovnání se `saiin` (9,8) neplatilo, `saiin` je bledé a jeho mezery jsou výpadky masky. **Mezery tedy čtení toho místa nerozhodnou;** věty „`sal` je jeden kus“ a „přepis to popisuje přesně“ stahuji.

![Začátek prvního prstence rozvinutý do pásu, jen inkoust; červeně mezery bez inkoustu](images/teorie/f57v_prstenec1_mezery.jpg)

- **První a poslední slovo prvního prstence jsou slova sloupce:** prstenec začíná za značkou `v` slovem `saly` a končí slovem `saiin`. Vybráno po prohlédnutí, a neříká to víc než I67 (spoj prstenců) a I77 (slova psaná položkami kola); prstenec navíc začíná značkou `v`, ne slovem. S první polovinou zápisu se to vylučuje: buď jsou to tři položky a platí zkouška pořadí, nebo jedno slovo a platí tahle věta. Recenze 8. 10.: [čtvrtá](docs/pozorovani/spojeni_recenze_4.md), nálezy 3 a 4.

Meze: jedno místo kola a jedno slovo; ostatní kruhové texty nemají samostatné značky, takže první místo f57v z 26 je zčásti dané tím, čím se f57v liší od všech (značky), a s celými položkami mizí; přísnější varianty a pořadí jsou přidané po prvním běhu; 150 slov k porovnání na slovo je vzorek; [třetí recenze](docs/pozorovani/spojeni_recenze_3.md) viděla první běh (f57v první i jen po směru zápisu, 0,085 proti 0,079 u f73v; pro osm slov mimo rodiny čtvrté), konečný ne.

**Soubory:** `scripts/f66r_words_from_circles.py`, `data/f66r_words_from_circles_run.txt`, `data/f66r_words_from_circles_run_first.txt` (první běh, jen pořadí kruhových textů), `scripts/f57v_ring1_start.py`, `data/f57v_ring1_start_run.txt`, `images/teorie/f57v_zacatek_prvniho_prstence.jpg`, `scripts/f57v_ring1_gaps.py`, `data/f57v_ring1_gaps_run.txt`, `images/teorie/f57v_prstenec1_mezery.jpg`, FAKTA I85

### Jsou slova sloupce f66r slova z okrajů řádků?

Teorie 23 z [pracovní stránky](remotefox_analyza_spojeni_dokumentu.md). Vzniklo při dívání, kde jinde v knize stojí `saly` a jeho sousedé ze sloupce: `rary` je poslední slovo prstence na f72v2.33 a konec popisku na f71r.10, `saly` stojí skoro na konci prstence f73v.22 (`saly ar daly`) a na konci odstavce f116r.3, `salsaly` na konci řádku f88r.18. Změřeno: každé slovo sloupce v odstavcích knihy (bez f57v a f66r), jak často je poslední a jak často první slovo řádku o aspoň třech slovech; vzácná slova sloupce (do 30 výskytů) dohromady proti slovům téhož textu stejně častým a stejně dlouhým (20 000 tažených sad); slova tvaru šablony sedmi slov sloupce (čtyři glyfy: souhláska, `a` nebo `o`, `r` nebo `l`, souhláska) proti všem čtyřglyfovým slovům; totéž pro slova kola. Všech šest podob textu. První čísla jsem viděla v rychlém počtu před skriptem; předpověď pro zbytek je v docstringu.

**Výsledek:** **měření drží, nález to není: je to známé A28 řečené jinak. Slova tvaru šablony stojí poslední v řádku v 51,1 % výskytů (93 ze 182; v šesti podobách 49,4 až 54,4 %), ale tři čtvrtiny z nich končí na `-ry` nebo `-ly`, a jiná slova na `-ry`/`-ly` mimo šablonu tam stojí ve 47,1 % (192 ze 408). Proti slovům mimo šablonu se stejnými dvěma posledními glyfy šablona nic nepřidává (51,4 % proti 51,7 %). Že „levý sloupec listu nese slova z okrajů řádků“, jak tu stálo, z čísel neplyne: sloupec jako celek 14,5 %, bez `dary` 10,9 %, a 69 % výskytů slov sloupce stojí uprostřed řádku. Slova kola na okrajích řádků nestojí.** (Čísla o slovech mimo šablonu, bez `dary` a o podílu uprostřed řádku jsou vlastní počty [čtvrté recenze](docs/pozorovani/spojeni_recenze_4.md).)

| slovo sloupce | výskytů v odstavcích | poslední v řádku | první v řádku |
|---|---|---|---|
| `dary` | 14 | 10 (71 %) | 0 |
| `doly` | 3 | 2 | 0 |
| `rary` | 2 | 1 | 0 |
| `saly` | 2 | 1 | 0 |
| `sals` | 1 | 0 | 0 |
| `saiin` | 118 | 7 (6 %) | 54 (46 %) |
| `ykeol` | 14 | 0 | 5 (36 %) |
| `qor` | 20 | 1 | 6 (30 %) |
| `ykaly` | 4 | 0 | 1 |
| `qokal` | 188 | 14 (7 %) | 13 (7 %) |

`salf`, `fary`, `qotesy`, `qolsa` a `raral` v odstavcích knihy nestojí.

- **Tvar šablony po podobách** (poslední v řádku): 51,1 / 50,8 / 50,0 / 49,4 / 49,4 / 54,4 %; první v řádku 1,2 až 2,8 %; jakékoli slovo 9,6 až 11,8 %. Různých slov toho tvaru je 64 (jak je psán), nejčastější `daly` (12 z 22 na konci), `dary` (10 ze 14), `chory` (7 z 11), `qoly` (5 ze 7), `sary` (4 ze 6); u ruky 1 je to 42 z 89, u ruky 2 30 ze 47, u ruky 3 14 z 37 (rychlý počet).
- **Je to známá věc z jiné strany:** konce `ry` a `ly` jsou v projektu vedené jako znak konce řádku (FAKTA A28, A33). Šablona k tomu nic nepřidává (viz výsledek).
- **Vzácná slova sloupce dohromady** (8 slov, 60 výskytů): poslední v řádku 25,0 % proti 13,8 % u tažených slov (tolik nebo víc 14,51 %; v šesti podobách 4,77 až 18,43 %), první 20,0 % proti 14,5 % (26,16 %). Slabé, protože sloupec míchá slova z konce se slovy ze začátku a slov je osm. Předpověď (pod 1 %) nevyšla.
- **Slova kola** (18 vzácných slov, 143 výskytů): poslední v řádku 9,1 % proti 12,8 % (68,55 %), první 17,5 % proti 14,2 % (27,95 %). Nic; odhad v předpovědi nevyšel.

Jak to číst: sedm šablonových slov sloupce končí z větší části na `-ry` nebo `-ly`, a to je v knize konec slova z konce řádku (A28). Víc z toho neplyne. `saiin` první v řádku je známý jev slov na `s` (slova na `s` jsou první v řádku ve 34,8 %, `sain` 35krát z 64, `sor` 31krát z 50) a `ykeol` je na úrovni slov na `y` (34,3 %); nad svým protějškem je jen `qor` (6 z 20 proti 10 % u slov na `q`). Vlastní počty [čtvrté recenze](docs/pozorovani/spojeni_recenze_4.md).

Meze: kontrola se známou odpovědí není; šablona je vybraná po prohlédnutí sloupce (I77) a „poslední v řádku“ jsem viděla v rychlém počtu před skriptem; pět slov sloupce v odstavcích není; jen odstavcový text; „souhláska“ je ve skriptu cokoli kromě `a` a `o`, tedy i `y`; výčet nejčastějších slov tvaru výš je vybraný (chybí `choly` 3 ze 13, `dals` 3 z 8, `chaly` 0 z 5). Recenze 8. 10.: [čtvrtá](docs/pozorovani/spojeni_recenze_4.md), nálezy 1, 2, 7 a 8.

**Soubory:** `scripts/f66r_column_line_edges.py`, `data/f66r_column_line_edges_run.txt`, FAKTA I86

### Stojí značky ve skupinách od sebe jako položky, nebo jako písmena slova?

Otevřený bod z poznámek k [I76](#deje-se-s-dvojicemi-znacek-z-kola-neco-v-textu-tehoz-pisare): dvojice značek z kola jsou v textu sousedé uvnitř slov, takže skupiny značek můžou být kusy slov psané s mezerami; „změřit na skenech, jestli jsou mezery mezi značkami na kole stejné jako mezi slovy, nebo menší“. Prstence 1 a 3 rozvinuté ze skenu do pásu (jako u [začátku prvního prstence](#je-sloupec-slov-f66r-blizko-prave-kolu-f57v-a-zalezi-na-poradi-polozek-na-kole)); pro každé dvě položky vedle sebe nejširší úsek mezi nimi bez inkoustu, v bodech skenu po prstenci, podle druhu: dvě značky, značka a slovo, dvě slova; vedle toho mezery uvnitř slov o třech a více glyfech. Čtení položek je naše (`f57v_reading.joined`). Předpověď v docstringu: mezery mezi dvěma značkami leží mezi obojím, medián 10 až 25 bodů.

**Výsledek:** **mezi obojím, blíž k položkám: mezi dvěma značkami skupiny je v prvním prstenci medián 26,9 bodu, uvnitř slov 7,1 (nejširší mezera na slovo 9,0), mezi značkou a slovem 41,4 a mezi dvěma slovy 38,9. Devět dvojic značek z deseti leží pod mediánem dvojic slov. Skupiny značek jsou tedy na skenu skupiny: značky v nich stojí blíž k sobě než jiné položky a dál než písmena slova. Třetí prstenec má tři dvojice a sám nic neříká (25,2).** Výjimky `l g` (3,9) a `f o` (6,3), které tu stály jako „psané těsně jako jedno slovo“, neplatí: malé číslo dělá spodní tah `g` pod `l` a klička `f` nad `o`; mezi těly znaků je 19,2 a 36,5 bodu a všech deset dvojic má mezi těly 19 až 48 ([pátá recenze](docs/pozorovani/spojeni_recenze_5.md), vlastní počet).

| mezery | 1. prstenec: počet | medián | od do | 3. prstenec: počet | medián | od do |
|---|---|---|---|---|---|---|
| uvnitř slov | 63 | 7,1 | 3,1 až 30,2 | 30 | 7,1 | 3,1 až 14,3 |
| mezi dvěma značkami | 10 | 26,9 | 3,9 až 45,2 | 3 | 25,2 | 15,8 až 29,0 |
| mezi značkou a slovem | 22 | 41,4 | 7,5 až 68,7 | 16 | 32,5 | 4,3 až 52,7 |
| mezi dvěma slovy | 21 | 38,9 | 14,1 až 87,2 | 12 | 30,7 | 12,2 až 45,4 |

- **Dvojice značek prvního prstence, v pořadí zápisu:** `l g` 3,9; `f o` 6,3; `s y` 29,1; `a r` 45,2; `v r` 26,3; `d o` 13,4; `o l` 30,6; `o k` 31,4; `l y` 21,6 (to je `sal,y`); `o d` 27,5.
- **Třetího prstence:** `l o` 15,8; `s y` 29,0; `o d` 25,2.
- **Značka těsně u slova** (čísla přes celou výšku pásu, takže i tady můžou být od přesahujících tahů; `okal` `d` je podle tabulky úhlů 21,6): `okal` `d` 7,5 a `sa` `l` 9,0 v prvním prstenci; `dal` 172 4,3, `x` `deeodal` 13,0 a `sh` `kedar` 13,0 ve třetím.
- **Proti I76:** značky dvojic jsou v běžném textu sousedé uvnitř slov; na kole jsou odsazené víc než písmena a míň než běžné položky. Čtení „skupina značek je kus slova psaný s mezerami“ tím vyloučené není, právě tak by takové slovo vypadalo; potvrzené taky ne.

Předpověď vyšla směrem (mezi obojím), medián je o kousek výš, než jsem čekala (26,9 místo 10 až 25).

Meze: čtvrtý prstenec je vynechaný (do jeho pásu padají kusy nakreslené kružnice a vybledlé znaky se rozpadají, mezery vyšly špatně); mezera je inkoust proti prázdnu ve směru od středu, takže znak nakloněný přes souseda mezeru schová; ke konci prvního prstence je text stěsnaný; dvojic značek je deset a tři; druh položky (značka, slovo) je podle našeho čtení; míra skoro jen opakuje tabulku úhlů položek (mediány 26,9 proti 27,0; 41,4 proti 42,2; 38,9 proti 39,3), a dvojice `l y` a `sa` `l` existují jen díky našemu dělení `sal`; největší mezery uvnitř slov (`daram` 30,2, `okeey` 21,6) jsou výpadky bledého inkoustu. Recenze 8. 10.: [pátá](docs/pozorovani/spojeni_recenze_5.md).

**Soubory:** `scripts/f57v_mark_gaps.py`, `data/f57v_mark_gaps_run.txt`, `scripts/f57v_ring1_gaps.py` (rozvinutí pásu), FAKTA I87

### Šifry nad řadou sedmnácti značek (M8 až M11)
Čtyři šifry postavené na řadě z f57v a sloupcích z f49v a f66r: kolo se čtyřmi zastávkami, posuvný pásek (značka řádku = posun), kolo s ukazatelem, list s tabulkou 17 × 17 a sloupcem hesel.

*Obrázky sloupců jsou u zápisů [Sloupce písmen na okraji stránek](#sloupce-pismen-na-okraji-stranek) (f49v) a [Je f66r slovník?](#je-f66r-slovnik-znak-slovo) (f66r).*

**Výsledek:** **padá.** Všechny píšou v pořadí řeči (návaznost slov 0,42 až 0,92), slovo ze dvou písmen dá nejvýš 1 156 různých slov a zápis vyjde přes dvojnásobek vstupu. Napůl sedí jen pásek u prvního znaku řádku (o dva řádky níž se opakuje jako v rukopisu, o řádek níž ne).

**Soubory:** `scripts/cipher_marks.py`, `scripts/mark_figures.py`, `data/cipher_marks_run.txt`, `docs/archiv/hypotezy_agenti/mechanismus.md` (M8 až M11)

### Je f57v doslovný nákres kotoučů? (F1 až F3)
Šest otázek, každá s kontrolou: kružnice, řada sedmnácti proti postavám, dvojice značek před slovem jako pravidlo „vstup → výstup“, výskyt značek řady v textu, prázdné pásy, nápisy u postav. K tomu tři pomůcky postavené doslova podle stránky. Abeceda vstupu je doplněná, stránka ji neříká.

*Obrázek stránky je v oddílu [f57v: kolo](remotefox_analyza_kola.md#second-ring-the-row-of-seventeen), řada opsaná čtyřikrát pod sebou u zápisu [Kruh na f57v](#kruh-na-f57v).*

**Výsledek:** **neplatí jako pomůcka na text.** Pro nákres: kružnice z jednoho vpichu po stejném kroku (stejně pravidelné je 1 % náhodných sad poloměrů) a řada čtyřikrát, každé opakování nad jednou postavou. Proti: položky „značky + slovo“ nemají žádné pravidlo, sedm ze šestnácti značek řady se v textu skoro nevyskytuje, prázdné pásy jsou holý pergamen, čtvrtý prstenec není druhý kotouč a nápisy u postav nejsou jedno slovo ve čtyřech nastaveních. Tři pomůcky text nepřečtou (F1 jen 55 % znaků, F2 není jednoznačná, F3 pokryje šest dvojic).

**Soubory:** `scripts/f57v_device.py`, `data/f57v_device_run.txt`, `docs/pozorovani/f57v_nakres_kotoucu.md`, `docs/archiv/hypotezy_agenti/mechanismus.md` (F1 až F3)

### Kolo postavené přesně podle f57v a rodina strojů nad ním (zkušební běh)
Námět RemoteFox: kolo na f57v je klíč, střed listu říká „udělej kolo a k tomu ještě jednu permutaci“; postavit přesnou kopii prstenců a nechat projít různé výklady. Kolo je postavené z tabulek změřených na skenu (čtyři prstence, čtyři čtvrtiny, půlky podle `f` a `p`, střed). Nad ním rodina 66 milionů výkladů: co poloha vybírá, čím se krokuje, kdy se vrací do klidu, pořadí čtvrtin podle postav (všech 24), co se stane, „když vyjde tahle čtvrtina“, přepínač půlek a rozvrh po řádcích podle sloupce z f49v. Dvě podmínky před měřením: stroj musí jít přečíst zpět a psát z materiálu listu. Kontrola: totéž na dvanácti kontrolních kolech (obsah přeházený mezi prstenci; nahrazený jinými slovy a znaky rukopisu; řada nahrazená běžnými znaky). Zkušební běh: 240 výkladů, 3 texty, 13 kol, 9 912 běhů.

![Kolo postavené podle f57v: co je na kterém úhlu a co se otáčí](images/znacky/f57v_kolo.svg)

**Výsledek:** **skoro žádný výklad nejde přečíst zpět a skutečné kolo nedopadá líp než kontrolní.** Na listu je na to málo místa.

- **Místo na listu:** pod sedmnácti značkami jedné čtvrtiny stojí v prvním prstenci jen 10 až 13 různých věcí, ve třetím 7 až 9, ve čtvrtém 6 až 11. Sedmnáct poloh tedy nevede k sedmnácti různým výsledkům a čtenář je od sebe nerozezná.
- **Čtení zpět:** z 240 výkladů přečte aspoň 80 % jeden, a ten čte jen řadu značek samu, takže na obsahu ostatních prstenců nezávisí. Medián je 5 %. Kontrolní kola stejně (jeden až dva výklady).
- **Síto** (vzdálenost od jazyka B na sudých stránkách, výklady vybrané na lichých; dvě půlky B jsou od sebe 0,45, jazyk A od B 3,46): nejlepší výklad na skutečném kole 2,64, na kontrolních 2,44 až 4,02. Nejblíž ze všech je kolo s nahrazeným obsahem. Nejlepší výklad skutečného kola jde přečíst z 15 %, šifra to tedy není.
- **Pořadí čtvrtin podle rukou postav** (1 → 4 → 3 → 2): mezi všemi 24 pořadími vychází na místech 1, 13, 22, 5, 23, 12, 7, 6. Náhoda.
- **Položky „značky a slovo“ jako vypracované příklady:** značky jako souřadnice najdou nejvýš 3 slova z 20, tři kontrolní kola z dvanácti stejně nebo víc. Značky jako záznam stavu po slově před nimi: 2,02 z 20, kontroly 0,57 až 2,44. Nepodpořeno ani jedno.
- **Sloupec z f49v jako rozvrh po řádcích:** 113 výkladů z 1 970 pod pěti procenty, čekalo by se 98,5. Čtení „`e` a oblouček znamenají další čtvrtinu“ má dvakrát víc zásahů, než by mělo (23 a 23 proti 10 až 12), ale výklady na sobě závisejí; je to místo, kam se podívat, ne nález. Zasazený vliv na polovinu slov řádku test najde vždy.

Meze: zkoušeno 240 výkladů z 66 milionů; síto je osm hrubých čísel na 2 000 slovech; texty na vstupu nemají kresby, takže „začni znovu po přerušení“ je jen začátek řádku; zkouška na položkách nemá zasazenou kontrolu. Jedenáct míst je odhad čtenářky (pohledy postav, směr otáčení, osa zrcadlení, které písmeno patří na které místo řady…); seznam je v dokumentu. Plné hledání je připravené jedním příkazem (asi hodina na tisíc výkladů), ale v téhle podobě nemá smysl: devět výkladů z deseti nejde přečíst a ty čitelné na obsahu prstenců nezávisejí.

**Soubory:** `scripts/f57v_wheel.py`, `scripts/f57v_wheels.py`, `data/f57v_wheels_run.txt`, `data/f57v_wheels.tsv`, [dokument](docs/pozorovani/f57v_kola.md), FAKTA I32

### Pomůcka podle teorie kola na krátkém textu (rychlý pokus)

Zadání RemoteFox (6. 10. 2026): vzít krátký text v latině nebo italštině, použít na něj pomůcku tak, jak je popsaná, podívat se na statistické vlastnosti a ukázat vstup a výstup pro jednu větu.

**Pomůcka v pokusu.** Kolo slov nese nejčastější slova podoby B, od nejčastějšího. Jednotka textu má na kole své místo a napíše se slovo, které na tom místě stojí po pootočení. Vnější kolo (K1) je čtvrtina podle stránky, posun o 17 míst. Vnitřní kolo (K2) se na začátku řádku nastaví na vymyšlený znak, jiný než o řádek výš, a po každém slově na poslední znak toho slova, podle jeho místa v řadě z f57v; znak, který v řadě není (`n`, `s`), kolem nehne. Vymyšlený znak se píše před první slovo řádku místo jeho `qo` nebo `o`. Sedm variant: jednotka slabika nebo slovo; každá jednotka má vlastní políčko, nebo má kolo jen 68 políček z obrázku a jednotky se o ně dělí podle prvních dvou písmen; kola se točí naplno, málo (čtvrtina o jedno místo, K2 jen tři polohy), nebo vůbec (kontrola: obyčejná tabulka). Text: Caesar a Boccaccio, asi 3 500 a 12 000 napsaných slov. Měřeno stejně jako stroje (36 měr proti rozsahu B) ve všech pěti podobách textu, vedle stejně velkého kusu rukopisu.

Jedna věta, latina, jednotka slabika, vlastní políčko:

```
dovnitř: cae sar bel lum gal li cum i c iu li cae sa ris
ven:     dtam lo sar qo sain qol ain dar daiiin ypchedy okar lkeey tedy yteedy
```

Jednotka slovo:

```
dovnitř: caesar bellum gallicum i c iuli caesaris commentariorum de bello gallico liber primus gallia
ven:     dkar olkeedy qochey oeedy ory keeedy qokeor lal qol ylky ycheol lal lsheey chody
```

Slabika `cae` vyjde poprvé `dtam`, podruhé `lkeey`: stejný vstup, jiné nastavení, jiné slovo.

**Výsledek:** **otáčení srazí návaznost slov desetkrát až dvacetkrát a text jde přitom přečíst zpět; na úroveň rukopisu ji dostane jen jednotka slovo, se slabikou zůstává třikrát až osmkrát nad ním; šev pomůcka nedělá vůbec, a kolo o 68 políčkách je na text malé.** Text, jak je psán, 12 000 slov, latina / italština:

| | návaznost slov | šev | konec slova → jádro dalšího | deset nejčastějších slov | jde přečíst zpět | měr v rozsahu B (jak je psán / samostatná slova) |
|---|---|---|---|---|---|---|
| **rukopis B celý** | 0,005 | 0,244 | 0,082 | 23 % | | |
| stejně velký kus B | 0,002 | 0,247 | 0,069 | 23 % | | 34 / 35 z 36 |
| slabika, kola stojí (kontrola) | 0,50 / 0,40 | 0,01 | 0,02 / 0,01 | 22 / 25 % | 100 % | 9 až 10 / 12 až 15 |
| slabika, vlastní políčko | 0,038 / 0,017 | 0,00 | −0,05 | 15 / 16 % | 100 % | 13 / 18 až 21 |
| slabika, kola se točí málo | 0,031 / 0,015 | 0,00 | −0,04 | 21 / 24 % | 100 % | 10 až 11 / 15 až 17 |
| slabika, 68 políček | 0,012 / 0,006 | 0,00 | −0,01 | 35 / 34 % | 53 / 59 % | 5 až 7 / 8 |
| slovo, kola stojí (kontrola) | 0,100 / 0,049 | 0,00 | −0,05 / −0,03 | 16 / 21 % | 100 % | 15 až 16 / 13 až 15 |
| slovo, vlastní políčko | 0,004 / 0,011 | 0,00 | −0,07 | 9 / 11 % | 100 % | 16 až 17 / 15 |
| slovo, 68 políček | 0,001 / 0,004 | 0,00 | −0,01 | 35 % | 34 / 41 % | 7 |

- **Otáčení pořadí řeči schová, a nedělá to krátký text.** Se stojícími koly je návaznost 0,40 až 0,50 u slabik a 0,05 až 0,10 u slov; s otáčením 0,015 až 0,038 a 0,004 až 0,011. Se slovem jako jednotkou je to úroveň rukopisu, se slabikou třikrát až osmkrát nad ní. Text jde přitom přečíst zpět celý.
- **Šev pomůcka nedělá** (0,00 až 0,01 proti 0,24). Pravidlo „nastav kolo na poslední znak slova“ vybere jiné slovo, ale jakékoli; že začátek dalšího slova jde za koncem předchozího, z něj neplyne. Po řezech slitých slov šev u strojů naroste (0,06 až 0,23), ale stejně naroste i se stojícími koly: dělá ho řez, ne pomůcka.
- **Vazbu konce slova na jádro dalšího slova pomůcka taky nedělá** (−0,07 až +0,02 proti 0,08). Čekala jsem, že ji otáčení nadělá hodně a míra tak rozliší „poslední znak otáčí kolem“ od „poslední znak jen přepisuje začátek“. Nerozliší: na kole seřazeném podle četnosti mají sousední slova jádra, která spolu nesouvisejí. Je to druhá věc, kterou má rukopis a pomůcka ne.
- **Kolo o 68 políčkách je na text malé:** vyjde 68 různých slov (5,9 bitu na slovo proti 8,9), deset nejčastějších dělá 35 % textu a přečíst zpět jde třetina až tři pětiny. Doslovná pomůcka z listu to není.
- **Kola, která se točí naplno, četnosti srovnají** (deset nejčastějších slov 9 až 16 % proti 23 %). Kola, která se točí málo, je nechají jako v rukopisu (21 až 24 %) a pořadí schovají skoro stejně.
- **Celkově je pomůcka od rukopisu daleko:** do rozsahu B jí padne 10 až 21 měr z 36, stejně velkému kusu rukopisu 34 až 35. Nejblíž je slabika s vlastním políčkem po rozdělení na samostatná slova (18 až 21).

Co z toho plyne pro teorii: stav daný posledním znakem slova stačí na to, aby pořadí zmizelo a text zůstal čitelný; to je její silné místo. Šev a vazbu na jádro ale musí dělat něco dalšího, nejspíš krok 2 (úprava začátku slova podle stavu). Jestli to tak je i na listu, I38 nerozhoduje ([zápis](#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri)).

Meze: rychlý pokus, jedna stavba kola z mnoha možných (kolo seřazené podle četnosti, mé pravidlo pro znaky mimo řadu, pět vymyšlených znaků); dělení na slabiky je hrubé; u textu o 3 500 slovech drží i kus rukopisu jen 18 až 27 měr z 36, takže rozhoduje delší text. Čtení zpět 100 % je u vlastního políčka dané stavbou výpočtu; čtením napsaného slova vychází 99,0 až 99,7 % ([osmá recenze](docs/pozorovani/recenze_2026-10-06_e.md)).

**Soubory:** `scripts/wheel_device_trial.py`, `data/wheel_device_trial_run.txt`, FAKTA I39

### Pomůcka s krokem 2: začátek slova podle nastavení

Pokyn RemoteFox (6. 10. 2026): přidat do pomůcky krok 2 a pustit to znova. Krok 2 teorie je úprava slova před zápisem. Tady: kolo nese slova bez začátku (nejčastější zbytky slov podoby B a za nimi zbytky, které jsou jen jinde v rukopisu, celkem 5 186), jednotka vybírá zbytek jako dřív a začátek se doplní podle malé tabulky „poslední znak právě napsaného slova × první znak zbytku → začátek“. Tabulka je opsaná z podoby B, ze sousedních slov uvnitř řádku, a má 261 políček. Dvě podoby: pevné pravidlo (vždy nejčastější začátek políčka) a volně (začátek losovaný tak často, jak ho na tom místě má rukopis; písař, který pravidlo dodržuje nedbale). První slovo řádku dostane místo začátku vymyšlený znak řádku. Čtenář začátek sundá a zbytek přečte na kole. Latina a italština, 12 000 slov, osm variant, pět podob textu.

Kus tabulky, čitelný jako návod u stolku:

| po slově na | před zbytkem na | začátek |
|---|---|---|
| `-y` | `k-` | `qo` 65 %, `o` 21 %, nic 10 % |
| `-y` | `t-` | `o` 40 %, `qo` 39 %, nic 15 % |
| `-y` | `a-` | `d` 68 %, `s` 14 %, nic 14 % |
| `-n` | `k-` | `o` 60 %, `qo` 28 %, `y` 10 % |
| `-l` | `k-` | nic 47 %, `qo` 25 %, `o` 25 % |
| `-y`, `-n`, `-l`, `-r` | `ch-`, `sh-` | nic 95 až 99 % |

Jedna věta, slabika, krok 2 volně:

```
dovnitř: cae sar bel lum gal li cum i c iu li cae sa ris
ven:     dtchdy yfchedy ols opaiin olkar qoteedy qokchdy do chckhhy plshey chckhy okeeey or sheckhy
```

**Výsledek:** **s krokem 2 má pomůcka šev, pořadí řeči zůstává schované a text jde číst zpět z 98 až 99 %. Rukopisu je blíž než bez kroku 2, ale pořád daleko.** Text, jak je psán, latina / italština:

| | návaznost slov | šev | konec slova → jádro dalšího | deset nejčastějších slov | měr v rozsahu B (jak je psán / po opatrném a volném řezu / samostatná slova) |
|---|---|---|---|---|---|
| **rukopis B celý** | 0,005 | 0,244 | 0,082 | 23 % | |
| stejně velký kus B | 0,002 | 0,247 | 0,069 | 23 % | 34 / 35 / 35 z 36 |
| slabika, bez kroku 2 | 0,038 / 0,017 | 0,00 | −0,05 | 15 / 16 % | 13 / 14 až 17 / 18 až 21 |
| slabika, krok 2 pevné pravidlo | 0,061 / 0,041 | 0,43 | −0,03 | 12 / 14 % | 15 až 16 / 14 až 17 / 16 až 18 |
| slabika, krok 2 volně | 0,014 / 0,008 | 0,14 | −0,03 | 11 / 12 % | 16 až 18 / 21 až 25 / 17 |
| slabika, kola se točí málo, krok 2 volně | 0,018 / 0,010 | 0,15 | −0,03 | 14 / 16 % | 16 až 18 / 20 až 25 / 20 až 21 |
| slabika, kola stojí, krok 2 volně (kontrola) | 0,291 / 0,173 | 0,15 | 0,075 / 0,033 | 15 / 17 % | 17 až 18 / 21 až 25 / 19 až 23 |
| slovo, krok 2 pevné pravidlo | 0,011 / 0,006 | 0,41 | −0,05 | 8 / 9 % | 7 až 11 / 8 až 12 / 10 až 11 |
| slovo, krok 2 volně | 0,001 / 0,000 | 0,14 | −0,05 | 7 / 8 % | 13 až 14 / 12 až 15 / 10 |

- **Šev je, protože jsme ho vložily.** Tabulka začátků je opsaná z rukopisu, takže to, že šev vyjde, nic nedokazuje. Zajímavé je, co se stalo okolo.
- **Návaznost slov je při volném kroku 2 nízká (0,000 až 0,018) a čtení zpět drží (98 až 99 %); nízká je ale zčásti proto, že losovaný začátek drobí slovník.** Pevné pravidlo dá 0,041 až 0,061, víc než pomůcka bez kroku 2, a po sundání začátků návaznost vyskočí z 87 na 208 tisícin bitu (I41). Krok 2 pomůcku nerozbil, ale lepší schování to není.
- **Pevné pravidlo dá šev hlubší než rukopis (0,43 proti 0,24), volné mělčí (0,14).** Volná podoba má mělčí šev, protože zbytek slova si pomůcka vybírá nezávisle na konci předchozího slova; v rukopisu na něm závisí i první znak zbytku (v podobě B 0,11 bitu z 0,26 celého švu). Tabulka začátků sama šev rukopisu udělat nemůže.
- **Vazba konce slova na jádro dalšího se neobjevila ani s krokem 2.** Objeví se jen se stojícími koly (0,075 v latině, rukopis 0,082), tedy tam, kde prosvítá pořadí otevřeného textu. To je místo k zamyšlení: jedinou věc, kterou pomůcka nemá a rukopis ano, dělá v pokusu pořadí řeči.
- **Slovník je moc plochý.** S krokem 2 má pomůcka 9,2 bitu na slovo (rukopis 8,9) a deset nejčastějších slov dělá 11 až 16 % textu (rukopis 23 %): každý zbytek se píše s několika začátky. Jednotka slovo je na tom hůř (10,4 až 10,8 bitu).
- **Nejblíž je slabika s koly točenými málo a krokem 2 volně:** 16 až 18 měr z 36 v textu, jak je psán, 20 až 25 po řezech slitých slov. Kus rukopisu má 34 až 36. Kontrola se stojícími koly má ale stejně nebo víc (17 až 18, po řezech 21 až 25): počet měr tedy kola od tabulky začátků neodliší a přírůstek proti pomůcce bez kroku 2 dělá tabulka opsaná z rukopisu.

Meze: jedna stavba z mnoha; tabulka začátků vidí jen první znak zbytku; ve variantě bez kroku 2 je čtení zpět 95 až 96 %, protože se tu počítá skutečným čtením a první slovo řádku má začátek přepsaný. Bez recenze.

**Soubory:** `scripts/wheel_device_step2.py`, `data/wheel_device_step2_run.txt`, FAKTA I40

### Jde pomůcka rozlousknout z vlastního výstupu? (první lamač)

Plán RemoteFox (6. 10. 2026): „Zkoušíme to na reálném textu, abysme viděly, jestli z toho vypadne něco jako Voynich a kdy; pak vezmeme tohle nastavení a co to být nemůže a co musí, a otočíme to, vrazíme do toho Voynich a mělo by z toho vypadnout něco jako text […] aspoň by to mělo mít vztahy mezi slovy.“ Než se pomůcka otočí proti rukopisu, musí lamač rozlousknout pomůcku, u které odpověď známe. Latina a italština zašifrované pomůckou s krokem 2; lamač dostane jen napsané řádky.

Co lamač ví: co je vidět na stránce (první znak řádku, poslední znak každého slova), jak se sundá začátek slova a jak nastavení otáčí kolem (místo znaku v řadě z f57v; čtvrtinu stránky zná, nebo ne). Co neví: kde která slova na kole stojí, tedy klíč. Jak pracuje: zbytek slova stojící na místě p, napsaný při pootočení s, je jednotka p − s. Lamač klade zbytky na kolo jeden po druhém tam, kde se jednotky textu „srazí“ do co nejméně častých (věrohodnost modelu), a obchází je, dokud se něco hýbe. Pořadí slov při hledání nepoužívá; měří se až potom, na jednotkách přečtených nalezeným kolem (informace sousedních jednotek nad náhodné spárování, tisíciny bitu). Kontroly: tentýž text se zbytky rozdanými znovu, a lamač se špatným pravidlem otáčení (řada čtená pozpátku).

**Výsledek:** **nerozlouskl. Návaznost po „odšifrování“ je stejná jako před ním a správně přečte 2 až 13 % textu.**

| pomůcka | návaznost: otevřený text | výstup, slova bez začátku | po lamači | správně přečteno | lamač na zamíchaném |
|---|---|---|---|---|---|
| latina, slabika, kola naplno | 1 067 | 208 | 190 | 6 % | 10 |
| táž, čtvrtina stránky neznámá | 1 067 | 208 | 202 | 2 % | 4 |
| táž, špatné pravidlo otáčení | 1 067 | 208 | 204 | 3 % | 2 |
| latina, slabika, kola málo | 1 067 | 277 | 280 | 13 % | 8 |
| latina, slovo, kola naplno | 207 | 31 | 23 | 7 % | 2 |
| italština, slabika, kola naplno | 850 | 175 | 135 | 6 % | −2 |

- **Chyba není v hledání, ale v tom, co lamač maximalizuje.** Pravé kolo dává v jeho míře 8,005 bitu, nepravé kolo, které našel, 7,91: nepravé je „lepší“ než pravda. Na jeden zbytek připadá v mediánu 9 různých pootočení (v ostatních případech 5 až 7) a 55 % z nich je vidět jen jednou (27 až 71 %); se 461 volnými místy se vždycky najde uspořádání, které vypadá líp než skutečnost.
- **Se špatným pravidlem čitelný text nevznikne taky,** ale lamačova míra obě pravidla rozliší: 7,91 se správným, 8,06 se špatným, 8,25 na zamíchaném textu (jeden běh, bez rozptylu). V italštině je rozdíl mezi nalezeným a pravým kolem jen 7,821 proti 7,823.
- **Kontrola na zamíchaném textu je čistá** (2 až 10 tisícin bitu): návaznost, která po lamači zbyla, není vymyšlená, je to ta, kterou má výstup už před ním.
- **Co z toho plyne:** četnosti samy kolo neurčí, ani u vlastní pomůcky a ani když lamač zná všechno kromě klíče. Hledat se musí podle toho, co se doopravdy hledá, tedy podle návaznosti slov (signál je velký, 1 067 proti 208), a na polovině řádků, aby šlo na druhé polovině ověřit, že si ji lamač nevymyslel.
- **Vedlejší pozorování:** už samo sundání začátku vrátí pomůcce část návaznosti (87 → 208 u slov a zbytků). V rukopisu to tak není: slova bez začátku na sebe nenavazují o nic víc (F29, F24). Začátek v rukopisu tedy pořadí neschovává.

Meze: jeden lamač, jedna míra, 12 000 slov; umisťují se jen zbytky psané aspoň čtyřikrát (92 až 96 % textu, u slov 71 %). Prošlo [osmou recenzí](docs/pozorovani/recenze_2026-10-06_e.md).

**Soubory:** `scripts/wheel_device_solver.py`, `data/wheel_device_solver_run.txt`, FAKTA I41

### Stačilo by prvnímu lamači víc textu?

Pokračování předchozího pokusu (I41). Lamač neuspěl na 12 000 slovech, protože měl na každé slovo kola málo svědectví. Rukopis má kolem 35 tisíc slov. Tentýž lamač na textech rostoucí délky (italština po slabikách, pomůcka s krokem 2, čtvrtina stránky známá), 12 až 96 tisíc napsaných slov.

**Výsledek:** **nestačilo. Při kolech točených naplno víc textu tomuhle lamači nepomůže (4 až 6 %); při kolech točených málo, tedy ve variantě, kterou teorie tvrdí, pomáhá pomalu (11 → 21 % při osminásobku textu). U dlouhých textů selhává už hledání. Jedno rozdání na délku.**

| napsaných slov | různých jednotek | kola naplno: správně přečteno | lamač / pravé kolo (bity) | kola málo: správně přečteno | lamač / pravé kolo |
|---|---|---|---|---|---|
| 12 000 | 1 257 | 6 % | 7,82 / 7,82 | 11 % | 7,62 / 7,70 |
| 24 000 | 1 800 | 5 % | 7,95 / 7,95 | 11 % | 7,80 / 7,87 |
| 48 000 | 2 326 | 5 % | 8,25 / 8,12 | 20 % | 7,98 / 8,04 |
| 96 000 | 3 530 | 4 % | 8,56 / 8,27 | 21 % | 8,15 / 8,18 |

- **Svědectví na slovo kola s délkou textu neroste:** medián různých pootočení na zbytek je 7 až 8 při každé délce. S delším textem přibývají nové vzácné jednotky stejně rychle jako výskyty starých.
- **Při kolech točených naplno lamač u delších textů nedosáhne ani hodnoty pravého kola** (8,56 proti 8,27 bitu při 96 tisících): chamtivé kladení slov jedno po druhém uvízne. U 12 tisíc slov byla chyba v míře (nepravé kolo skórovalo líp než pravé), tady už i v hledání.
- **Při kolech točených málo se zlepšuje pomalu** (11 → 21 %), a jednotky přečtené lamačem na sebe navazují o málo víc než zbytky před ním (517 proti 474 tisícinám bitu při 96 tisících; otevřený text 1 588).
- **Co z toho plyne:** tímhle lamačem se nedá říct, kolik textu by na otočení pomůcky stačilo. Je potřeba jiný: s lepším hledáním a s mírou, která se opírá o návaznost slov.

Meze: jeden lamač, jeden jazyk, jedno rozdání. Bez recenze.

**Soubory:** `scripts/wheel_device_solver_scale.py`, `data/wheel_device_solver_scale_run.txt`, FAKTA I49

### Druhý lamač: jde pomůcka rozlousknout z návaznosti?

První lamač hledal kolo podle četností a neuspěl ani na vlastní pomůcce: nepravé kolo skórovalo líp než pravé (I41), a víc textu pomáhalo jen pomalu (I49). Druhý lamač (postavil ho agent, [zpráva](docs/pozorovani/lamac_kola_2.md)) má jinou míru: věrohodnost dvojic sousedních jednotek v řádku, tedy to, jak na sebe přečtené jednotky navazují. Vidí jen zbytky slov a pootočení, při kterém byla napsána; pravé kolo slouží jen k vyhodnocení. Hledá na sudých řádcích, měří se na lichých. Latina a italština po slabikách, pomůcka s krokem 2, kola točená málo a naplno, 12, 24 a 48 tisíc napsaných slov; čtvrtina stránky známá a neznámá. Kontroly: zbytky rozdané znovu (lamač si nesmí návaznost vymyslet) a řada pozpátku (špatné pravidlo otáčení nesmí dát nic). Na rukopis puštěn nebyl.

**Výsledek:** **zčásti. Když lamač zná čtvrtinu stránky a má kolem 48 tisíc slov, přečte na řádcích, které neviděl, správně 35 až 90 % slov. Na 12 tisících slovech a bez znalosti čtvrtiny stránky pomůcku nerozlouskne.** Čtvrtina stránky známá, správně přečtených slov:

| jazyk, kola | 12 000 slov | 24 000 | 48 000 | návaznost při 48 000: přečtené / zbytky před lámáním / otevřený text |
|---|---|---|---|---|
| latina, málo | 16,8 % | 26,9 % | 64,8 % | 1 083 / 339 / 1 292 |
| latina, naplno | 0,0 % | 2,3 % | 90,4 % | 1 183 / 285 / 1 292 |
| italština, málo | 7,9 % | 47,5 % | 35,4 % | 808 / 256 / 1 073 |
| italština, naplno | 0,0 % | 1,2 % | 80,1 % | 809 / 257 / 1 073 |

- **Míra je tentokrát v pořádku, vázne hledání.** Celé pravé kolo má ve všech případech nejlepší hodnotu míry; u prvního lamače vyhrávalo nepravé. To je obrat: z návaznosti se kolo poznat dá, z četností ne. Bez vady míra není: celé pravé kolo pokládá víc zbytků než nalezené, a ve srovnání téhož (nalezené kolo proti týmž zbytkům na pravých místech) vyhrává nalezené v 6 případech z 24.
- **Bez znalosti čtvrtiny stránky lamač nečte** (0,0 až 5,5 % správně ve všech dvanácti případech). Model s posunem stránky nepočítá; není to selhání hledání, ale chybějící kus. Je to právě případ nejbližší rukopisu, a agent na něm pokračuje.
- **Kontroly prošly.** Na zbytcích rozdaných znovu je návaznost přečtených jednotek −11 až +12 tisícin bitu, tedy nic. S řadou pozpátku čte lamač na nejdelších textech 2,3 až 3,4 % a návaznost zůstane u návaznosti zbytků.
- **Výsledek je křehký.** Italština s koly točenými málo má na 24 tisících slovech 47,5 % a na 48 tisících 35,4 %; sousední nastavení parametrů dávala podle zprávy 20 až 65 %. Parametry byly voleny s pohledem na pravdu na jednom z případů. Jedno rozdání.
- **Pro rukopis:** při 24 tisících slov (délka podoby B) vyšlo se známou čtvrtinou stránky 27 a 48 % u kol točených málo a 1 až 2 % u kol točených naplno. Jsou to dva jednotlivé běhy, jeden na případu, kde se ladily parametry, a pokračování ([zápis níž](#treti-lamac-posun-stranky-jako-dalsi-neznama)) ukázalo, že jedno číslo z jednoho rozdělení řádků kolísá o desítky bodů. Bez znalosti čtvrtiny, tedy v případě rukopisu, čte při téže délce 2 %. Na rukopis ho pouštět zatím nemá smysl: chybí posun stránky jako neznámá, a rukopis navíc má návaznost slov skoro nulovou, takže míra postavená na návaznosti by se neměla čeho chytit, pokud ji pomůcka neschovala právě tak, jak ji lamač umí vrátit.

Meze: slabiky, ne slova, jako jednotky; pomůcka je naše vlastní, se známým pravidlem otáčení; výpis je složený ze čtyř běhů (jazyk krát varianta). Bez recenze.

**Soubory:** `scripts/wheel_device_solver2.py`, `data/wheel_device_solver2_run.txt`, [zpráva](docs/pozorovani/lamac_kola_2.md), FAKTA I54

### Třetí lamač: posun stránky jako další neznámá

Druhý lamač ([zápis výš](#druhy-lamac-jde-pomucka-rozlousknout-z-navaznosti), I54) četl jen se známou čtvrtinou stránky; bez ní 0 až 5,5 %. Případ rukopisu je ten druhý. Agent proto přidal odhad nastavení každé stránky (střídá hledání kola a posunu stránek; [zpráva](docs/pozorovani/lamac_kola_3.md)), zkusil míru váženou četností jednotek, která měla ubrat špatných slití, a poprvé změřil rozptyl: tři různá rozdělení týchž řádků na učební a odložené. Parametry vážené míry volil na jediném případu a ostatní měřil beze změny. Na rukopis puštěn nebyl.

**Výsledek:** **zčásti, a nespolehlivě. Nastavení stránek se najít dá, a kde se najde, čte lamač bez znalosti čtvrtiny stejně jako s ní; povedlo se to ve 4 případech z 12 a při jiném rozdělení týchž řádků to padá. Čísla jednoho běhu kolísají o desítky bodů, což platí zpětně i pro tabulku druhého lamače.**

Čtvrtina stránky neznámá, správně přečtených slov na odložených řádcích (v závorce podíl stránek s pravým nastavením, náhoda 25 %):

| jazyk, kola | 12 000 slov | 24 000 | 48 000 | se známou čtvrtinou při 48 000 |
|---|---|---|---|---|
| latina, málo | 0,5 % (27 %) | 26,9 % (100 %) | 64,8 % (100 %) | 64,8 % |
| latina, naplno | 0,0 % (51 %) | 1,1 % (51 %) | 5,6 % (25 %) | 90,4 % |
| italština, málo | 1,2 % (27 %) | 3,9 % (51 %) | 35,4 % (100 %) | 35,4 % |
| italština, naplno | 0,0 % (27 %) | 0,4 % (26 %) | 80,1 % (100 %) | 80,1 % |

Rozptyl, tři rozdělení týchž řádků na poloviny (sudé a liché, a dvě náhodná):

| případ | sudé a liché | náhodné 1 | náhodné 2 |
|---|---|---|---|
| latina, málo, 48 000, čtvrtina neznámá: správně (stránky) | 64,8 % (100 %) | 8,1 % (50 %) | 2,4 % (25 %) |
| italština, naplno, 48 000, čtvrtina neznámá | 80,1 % (100 %) | 83,6 % (100 %) | 53,1 % (75 %) |
| italština, málo, 48 000, druhý lamač, čtvrtina známá | 35,4 % | 27,9 % | 65,9 % |

- **Kde lamač najde nastavení všech stránek, čte přesně tolik jako se známou čtvrtinou.** Posun stránky tedy není překážka sama o sobě; překážka je ho najít.
- **Najde ho ve 4 případech z 12:** kola točená málo od 24 tisíc slov v latině a od 48 tisíc v italštině, kola naplno jen v italštině na 48 tisících. Na 12 tisících slovech nikde. Platí to pro dělení na sudé a liché řádky, na kterém se ladilo a kde má každá stránka stejně učebních řádků; při náhodném dělení řádků se nastavení všech stránek našlo v jednom běhu ze čtyř. Roztřídit stránky do čtyř skupin jde podle zprávy dobře; vázne to na tom, která skupina má které nastavení.
- **Jedno číslo z jednoho rozdělení neříká skoro nic.** Tentýž případ dá 64,8 %, 8,1 % a 2,4 %; jiný 35,4 %, 27,9 % a 65,9 %. Rozpětí tří rozdělení vyšla 21, 30, 38 a 62 bodů; rozdíly mezi řádky tabulek tady i u druhého lamače tedy nic neznamenají, dokud nejdou do desítek bodů, včetně tamní „nemonotónnosti“ italštiny. Návaznost přečtených jednotek je stálejší (803 až 849 tisícin bitu při 28 až 66 % správně).
- **Míra vážená četností nepomohla.** Mimo případ, na kterém se ladila (44,0 %, při jiném rozdělení 23,3 a 27,3 %), je od 24 tisíc slov všude horší než míra druhého lamače, u kol naplno propastně (7,7 % proti 90,4 %). U kol naplno s ní navíc neprošla kontrola: s řadou pozpátku vyjde návaznost stejná jako se správným pravidlem (391 proti 404).
- **Kontroly u posunu stránky prošly:** na zamíchaných zbytcích je návaznost −6,5 až +12,1 a správně nejvýš 0,6 %. Řada pozpátku se v tomhle bloku neměřila.
- **Pro rukopis:** při 24 tisících slov (jediný změřený bod v délce rukopisu) najde lamač nastavení stránek jen u latiny s koly točenými málo a čte pak 27 %, a i to je jedno rozdělení. Lamač přitom zná pravidlo stránky (třicet řádků, čtyři nastavení, krok o čtvrtinu); bez toho je úloha těžší a neměřená. Na rukopis ho pouštět nemá smysl.

Co z toho plyne: cesta „otočit pomůcku“ není zavřená, ale je daleko. Z návaznosti se kolo poznat dá a posun stránky taky, jen ne spolehlivě a ne z textu délky rukopisu. A rukopis sám má návaznost slov skoro nulovou, takže lamač postavený na návaznosti by v něm musel najít právě to, co v něm zatím žádné měření nenašlo.

Meze: rozptyl je jen přes rozdělení řádků, ne přes rozdání pomůcky (zrno pomůcky je pevné); slabiky, ne slova, jako jednotky; pomůcka je naše vlastní se známým pravidlem otáčení; výpis je složený z jedenácti částí pouštěných zvlášť. Bez recenze.

**Soubory:** `scripts/wheel_device_solver3.py`, `data/wheel_device_solver3_run.txt`, [zpráva](docs/pozorovani/lamac_kola_3.md), FAKTA I58

### Mění stav to, co následuje po slově? Vrstvy teorie jednotlivě a uvnitř archu

Body 1 až 4 z [Co by rozhodlo](analyza_kola_co_by_rozhodlo_2026-10-07.md#co-by-teorii-kola-rozhodlo). Tabulka otáčená švem se měřila přes celou ruku (I36) a u rukou 2 a 3 není; tabulka, která se mění i s archem, by se ale v takovém měření zprůměrovala. Tady táž míra pro každý druh stavu teorie a navíc s archem drženým pevně. Míra: sousední vnitřní slova řádku b c a stav místa; kolik stav říká o slově c, když je slovo b známé (pod šifrou se stavem je totéž slovo b v jiném stavu jiná jednotka a jednotka říká, co přijde). Stavy: šev (poslední znak slova před b), začátek řádku (první znak řádku, jak je psán; vymyšlený znak teorie), místo slova v řádku, arch; a šev i začátek řádku ještě „uvnitř archu“ (vrstvy tvoří arch a slovo b dohromady). Nula: stavy přeházené mezi dvojicemi téže vrstvy. Co dělá skladba řádku a archu, odečítá srovnání s týmiž řádky s vnitřními slovy v náhodném pořadí (dvacetkrát); výsledek je rozdíl v odchylkách přeházených. Zasazená kontrola pro každý druh stavu: latina písmeno na slovo, tabulka jiná pro každý stav, v řádcích rukopisu, s 0 a 25 % nulových slov; a jedna, kde se tabulka mění s archem i posledním znakem naráz, tedy případ, který I36 vidět nemohlo. Pět podob textu (bez bucket korpusu), ruce 2 a 3 dohromady a 1, 2, 3; první řádky odstavců vynechané.

**Výsledek:** **jednotlivé vrstvy u rukou 2 a 3 padají (tabulka podle znaku na začátku řádku spolehlivě, podle místa v řádku a podle archu slabě); obě kola naráz zůstávají otevřená, protože na ně test nemá sílu; u ruky 1 test nerozhodne skoro nic.** Čísla jsou rozdíl proti přeházeným řádkům v odchylkách.

Zasazené tabulky v řádcích rukou 2 a 3, bez nul / se čtvrtinou nulových slov:

| tabulka podle | stav, kterým se měří | co test vidí |
|---|---|---|
| švu | šev | +12,9 / +4,2 |
| znaku na začátku řádku | začátek řádku | +9,9 / +7,6 |
| místa v řádku | místo | +13,9 / +7,9 |
| archu | arch | +5,8 / +4,7 |
| archu a švu naráz | šev přes celou ruku | −1,2 / −0,4 (slepý, jak se čekalo) |
| archu a švu naráz | šev uvnitř archu | +2,2 / +3,7 |

Rukopis, ruce 2 a 3, po podobách (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| stav | rukopis | zasazená tabulka by dala | závěr |
|---|---|---|---|
| začátek řádku | −1,4 / −0,6 / −0,7 / +0,8 / −1,2 | 7,6 až 9,9 | padá spolehlivě |
| místo v řádku | +4,7 / +3,8 / +1,4 / +1,6 / +2,8 | 7,9 až 13,9 | padá slabě; smíchání dvou rukou dělá jen část (ruka 2 sama +2,3, ruka 3 +0,4; s rukou drženou pevně zbývá podle recenze +3,4 / +2,9). Je to největší číslo rukou 2 a 3 v pokusu |
| arch | +1,3 / +2,1 / +3,0 / +5,8 / +2,6 | 4,7 až 5,8 | v textu, jak je psán, a v očištěném padá slabě; po řezech číslo roste na úroveň kontroly, ale řez sám vyrábí pořadí (C13) |
| šev | +0,3 / +0,7 / +2,2 / +3,3 / +2,9 | 4,2 až 12,9 | jako v I36: není; růst po řezech je známý účinek řezu |
| šev uvnitř archu | +0,3 / +0,1 / +1,3 / +2,1 / +1,4 | 2,2 až 3,7 | **otevřené**, test na to nestačí |
| začátek řádku uvnitř archu | +0,2 / +0,6 / +3,3 / +2,1 / +2,0 | neměřeno | otevřené |

- **Slepá skvrna I36 je skutečná.** Tabulku, která se mění s archem i posledním znakem naráz, test přes celou ruku nevidí vůbec (−1,2). To je přesně to, co teorie kola tvrdila o dosavadních měřeních.
- **Uvnitř archu ji vidí jen slabě** (+2,2 až +3,7) a rukopis dává +0,1 až +2,1. Od sebe se to odlišit nedá. Zkoušela jsem na zasazené kontrole (ne na rukopisu) jiný počet nejčastějších slov, od 20 do 1 000: bez nulových slov vyjde nejvýš +5,1, se čtvrtinou nul nikdy víc než +2,1 (zkouška mimo skript, ve výpisu není; kolik textu by bylo potřeba, měří [zápis níž](#kolik-textu-by-test-obou-kol-naraz-potreboval)). Devatenáct archů krát pět stavů krát slovo je na 18 tisíc slov moc buněk.
- **Znak na začátku řádku jako stav tabulky u rukou 2 a 3 není,** v žádné podobě textu. Zasazenou tabulku by test viděl se 7,6 až 9,9 odchylky i se čtvrtinou nulových slov.
- **Ruka 1:** zasazené tabulky dávají v jejích řádcích jen +2,9 až +4,6 bez nul a −0,1 až +3,8 se čtvrtinou nul, obě kola naráz +1,9 a 0,0. Rukopis: začátek řádku +3,6 / +1,1 / +2,0 / +1,5 / +2,2, arch +3,2 / +2,2 / +2,4 / +2,8 / +1,7, ostatní do +2,7. Největší číslo ruky 1 je právě začátek řádku v textu, jak je psán (+3,6, zasazená tabulka +2,9), a ruka 1 je ta, která psala kolo i sloupec na f49v. Je to jedno číslo ze 120 a po očištění textu klesá na +1,1: stopa, ne nález.

Co z toho plyne pro teorii: K2 samo (I36), znak řádku samo, místo v řádku samo a arch samo jako tabulka u rukou 2 a 3 nejsou. Zbývá jen kombinace, kde se význam slova mění až s archem a stavem dohromady, a tu z textu téhle velikosti tímhle způsobem nerozhodneme. Cesta dál vede přes menší počet stavů (čtyři čtvrtiny místo devatenácti archů, kdyby šlo předem říct, který arch patří do které) nebo přes jinou míru.

Meze: stav je třída znaku (čtyři nejčastější a ostatní), první glyf řádku se bere ze slova, jak je psán, i v podobách, které znak navíc snímají; nulová slova jen do čtvrtiny; jedno rozdání každé zasazené tabulky. Začátek odstavce skript pozná jen podle sloupce `opens`, takže osm prvních řádků odstavců u rukou 2 a 3 (f75v, f84r, f84v) v měření zůstalo; z 1 959 řádků to výsledek nezmění (totéž platí pro I50 až I52). Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nálezy 8 a 14).

**Soubory:** `scripts/state_kinds.py`, `data/state_kinds_run.txt`, FAKTA I42

### Kolik textu by test obou kol naráz potřeboval?

Zkouška obou kol naráz ([zápis výš](#meni-stav-to-co-nasleduje-po-slove-vrstvy-teorie-jednotlive-a-uvnitr-archu), I42) nerozhodla, protože devatenáct archů krát pět stavů krát slovo je na 18 tisíc slov moc buněk. Otázka je, jestli je rukopis krátký o kousek, nebo o řád. Zasazená tabulka podle archu a posledního znaku předchozího slova (latina písmeno na slovo) v řádcích rukou 2 a 3 vzatých jednou, dvakrát, čtyřikrát a osmkrát (tytéž řádky a archy, v nich nový text); 0 a 25 % nulových slov; dvě rozdání. A totéž s kolem o čtyřech polohách (stránka po čtyřech) místo devatenácti archů. Míra jako v I42: šev uvnitř skupiny a šev přes celou ruku, rozdíl proti přeházeným řádkům v odchylkách.

**Výsledek:** **na tabulku podle archu a švu by test potřeboval, aby každý arch nesl nejméně dvakrát víc slov (bez nulových slov) a čtyřikrát víc se čtvrtinou nul, a to při tabulce, která se s každým archem mění celá. Víc archů nepomůže. Kolo s nastavením na arch tedy z rukopisu touhle mírou rozhodnout nejde.** (Po druhé recenzi přepsáno z „o kousek, ne o řád“.) Dvě rozdání vedle sebe:

| kolikrát text rukou 2 a 3 (slov) | 19 archů, bez nul | 19 archů, čtvrtina nul | 4 polohy, bez nul | 4 polohy, čtvrtina nul |
|---|---|---|---|---|
| 1× (17 959) | +2,6 a +0,7 | +1,1 a +0,1 | +5,1 a +2,8 | +1,3 a +3,1 |
| 2× (35 918) | +7,1 a +6,7 | +1,6 a +2,1 | +11,7 a +11,4 | +6,7 a +4,4 |
| 4× (71 836) | +12,6 a +14,1 | +5,4 a +4,3 | +27,4 a +20,3 | +8,8 a +17,7 |
| 8× (143 672) | +18,6 a +28,7 | +10,6 a +14,5 | +51,4 a +45,8 | +19,0 a +31,4 |

- **Rozhoduje počet slov na jedno nastavení kola,** ne délka knihy: devatenáct archů má po necelé tisícovce slov, čtyři skupiny po čtyřech a půl tisících. Přidat ruku 1 by nepomohlo, přibyly by další archy se stejně málo slovy.
- **Šev přes celou ruku** (bez skupin) tabulku podle archu nevidí ani při osminásobku pořádně (+5,1 a +7,6 bez nul, +2,5 a +4,5 se čtvrtinou), kolo o čtyřech polohách ano (+13,3 a +15,1 při čtyřnásobku). „Test přes celou ruku je slepý“ tedy platí pro mnoho nastavení, ne pro pár.
- **Co z toho plyne pro teorii:** kolo stránky s nastavením na každý arch tímhle testem z rukopisu rozhodnout nejde a nepůjde. Chybí dvojnásobek až čtyřnásobek slov na jeden arch, a to je mez, kterou žádný další text neposune: víc knihy by přineslo další archy, ne větší archy. A je to dolní mez, protože zasazená tabulka se s archem mění celá; pomůcka točená málo by dala míň. Rozhodnout by mohla jen ostřejší míra, nebo kandidát na menší počet nastavení (I50).
- **Kolo o čtyřech polohách v dnešní délce:** dvě rozdání tady dala +5,1 a +2,8. S kontrolou síly u I50 (táž stavba) je to šest rozdání: +5,0 / +5,5 / +7,3 / +5,4 / +5,1 / +2,8, tedy jedno ze šesti pod hladinou, kterou zápis I50 sám bere jako nic neříkající. „Pozná pokaždé“ u I50 je tím opraveno na „pozná většinou“.

Meze: delší text je tentýž rozvrh řádků a archů několikrát za sebou, ne skutečně delší kniha; zasazená tabulka mění všechna slova (kromě nulových); dvě rozdání a čísla mezi nimi kolísají až o polovinu; výběr nulových slov nebyl mezi běhy opakovatelný (pořadí množiny, opraveno v `state_kinds.planted` až po tomhle běhu). Bez recenze.

**Soubory:** `scripts/state_kinds_size.py`, `data/state_kinds_size_run.txt`, FAKTA I53

### Je kolo stránky nějaké jednoduché dělení stránek?

Navazuje na [zápis výš](#meni-stav-to-co-nasleduje-po-slove-vrstvy-teorie-jednotlive-a-uvnitr-archu): zkouška obou kol naráz neměla sílu, protože devatenáct archů krát pět stavů švu je moc buněk. RemoteFox ale říká, že kolo stránky se nastavovalo něčím primitivním („sudý arch, pootoč o jedno“, „stránka s bylinou, nastav takhle“), a řada na kole se opakuje čtyřikrát. Kdyby stránky padaly do pár skupin podle takového pravidla, má táž zkouška uvnitř skupin buněk mnohem míň. Zkusila jsem tedy přímo dělení, která si písař udrží bez poznámky: stránka po dvou a po čtyřech (v pořadí knihy), líc a rub listu, arch po dvou a po čtyřech, složka, druh stránky (podle kresby), ruka, a pro srovnání arch sám. Míra je táž jako v I42, jen místo archu stojí skupina stránky: kolik šev (a první znak řádku) říká o dalším slově, když je slovo známé, uvnitř vrstev ze skupiny a slova; a skupina sama jako stav. Proti týmž řádkům s vnitřními slovy v náhodném pořadí; číslo je rozdíl v odchylkách přeházených. Nula navíc: šestnáct náhodných rozdělení archů do čtyř skupin, tedy co dá dělení bez významu. Zasazená kontrola: latina písmeno na slovo, tabulka jiná pro každou dvojici skupina a poslední znak, se skupinou skrytou jako „stránka po čtyřech“ a jako náhodné rozdělení archů do čtyř; 0 a 25 % nulových slov; měřeno pravým dělením i všemi ostatními. Pět podob textu (bez bucket korpusu), ruce 2 a 3 dohromady a ruka 1; náhodná dělení jen v textu, jak je psán, a v samostatných slovech.

**Výsledek:** **u rukou 2 a 3 žádné ze zkoušených dělení nevyčnívá nad náhodná dělení; kolo o čtyřech polohách, které by měnilo celou tabulku, tím padá slabě. U ruky 1 test sílu nemá.**

Co test vidí, když je kolo zasazené (šev uvnitř skupiny, bez nul / se čtvrtinou nulových slov):

| skryté kolo | měřeno pravým dělením | měřeno jiným dělením | ruka 1, pravým dělením |
|---|---|---|---|
| stránka po čtyřech | +5,0 / +4,9 | +0,3 až +3,9 / +0,3 až +2,2 | +1,2 / −0,5 |
| náhodné rozdělení archů do čtyř | +4,1 / +2,9 | +0,2 až +2,3 / +0,3 až +3,7 | +2,5 / −0,3 |

Rukopis, ruce 2 a 3, šev uvnitř skupiny (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| dělení (počet skupin) | šev uvnitř skupiny | skupina sama jako stav |
|---|---|---|
| stránka po dvou (2) | −0,2 / +0,3 / +2,7 / +3,3 / +1,5 | +0,8 / +0,8 / −0,5 / −0,4 / +0,5 |
| stránka po čtyřech (4) | +0,3 / +0,5 / +2,5 / +4,1 / +1,7 | −0,1 / −0,4 / +0,3 / −0,3 / +0,3 |
| líc a rub (2) | +0,9 / +0,6 / +1,4 / +2,0 / +1,3 | +0,4 / +0,4 / +0,8 / +0,7 / +0,7 |
| arch po dvou (2) | +0,3 / +0,9 / +2,0 / +4,6 / +2,1 | −1,0 / −0,6 / −0,4 / +0,8 / −1,0 |
| arch po čtyřech (4) | +1,7 / +0,8 / +2,4 / +3,4 / +1,8 | +1,4 / +1,3 / +0,2 / +1,1 / +0,3 |
| složka (9) | +0,4 / +0,4 / +1,1 / +2,1 / +1,9 | +2,3 / +2,7 / +2,5 / +3,5 / +2,2 |
| druh stránky (5) | +0,3 / +0,2 / +1,3 / +2,5 / +2,7 | +1,0 / +1,1 / +1,3 / +2,3 / +0,8 |
| ruka (2) | +1,0 / +1,4 / +2,0 / +3,7 / +2,1 | −0,9 / −0,5 / +0,4 / +1,8 / +0,1 |
| arch (19) | +0,3 / −0,3 / +0,7 / +3,0 / +1,2 | +1,9 / +1,7 / +4,0 / +5,7 / +2,3 |
| **16 náhodných dělení do čtyř** (jak je psán; samostatná slova) | −1,6 až +1,9, střed +0,6; +0,9 až +6,3, střed +2,7 | −1,2 až +2,5, střed +0,5; −0,1 až +2,8, střed +1,2 |

- **V textu, jak je psán, a v očištěném je všechno do +1,7,** uvnitř rozsahu náhodných dělení (−1,6 až +1,9). Zasazené kolo o čtyřech polohách dává pravým dělením +2,9 až +5,0 v prvním běhu a +5,4 až +8,1 bez nul, +2,0 až +5,5 se čtvrtinou nul v kontrole síly níž; všech deset rozdání bez nul dohromady +2,8 až +8,1.
- **Po řezech čísla rostou u všech dělení stejně,** i u těch, která kolem být nemohou (dvě ruce: +3,7 ve volném řezu). Náhodná dělení dávají v samostatných slovech +0,9 až +6,3. Je to hladina, kterou vyrábí řez slitých slov (jako u švu přes celou ruku v I42), ne vlastnost některého dělení.
- **První znak řádku uvnitř skupiny:** −1,6 až +1,9 u všech dělení a podob, náhodná dělení −1,1 až +0,8 a −1,6 až +2,2. Nic.
- **Skupina sama jako stav:** vyčnívá jen arch (+4,0 a +5,7 po řezech) a složka (+2,2 až +3,5), tedy známá obliba archu (H17), a i ta je v textu, jak je psán, uvnitř náhodných dělení.
- **Ruka 1:** zasazené kolo test v jejích řádcích nevidí (+1,2 / −0,5 a +2,5 / −0,3), takže její čísla (největší +2,9 u archu po čtyřech jako stavu, náhodná dělení až +3,0 a +4,3) neříkají nic.

Co z toho plyne pro teorii: kolo stránky, které by mělo čtyři polohy, řídilo se pořadím stránek, lícem a rubem, archem, složkou nebo druhem stránky a měnilo by celou tabulku, u rukou 2 a 3 není vidět. Zbývá kolo s víc polohami, kolo nastavené něčím, co v seznamu není (obsahem stránky, rozhodnutím písaře), a kolo, které mění jen část tabulky.

Meze: test není ostrý. Špatné dělení dalo na zasazeném kole až +3,9 (stránka po dvou je hrubší podoba stránky po čtyřech, takže část signálu vidí právem; ale jednou vyšla +3,7 i ruka, která se skrytým kolem nesouvisí). Jedno číslo pod čtyři tedy nic neznamená a závěr stojí na tom, že v nejčistších podobách textu nevyčnívá žádné. Náhodná dělení jen ve dvou podobách z pěti; stav je třída znaku jako v I42. Bez recenze.

**Dodatečná kontrola síly.** Závěr „nevyčnívá nad náhodná dělení“ něco říká, jen když pravé dělení zasazeného kola nad náhodnými děleními téhož zasazeného textu vyčnívá; to první běh neměřil (měřil jen jmenovaná špatná dělení). Doplněno: v řádcích rukou 2 a 3, tři rozdání každého případu, pravé dělení proti šestnácti náhodným.

| skryté kolo | nulová slova | pravé dělení (tři rozdání) | 16 náhodných dělení | kolik náhodných je stejně vysoko |
|---|---|---|---|---|
| stránka po čtyřech | 0 | +5,5 / +7,3 / +5,4 | nejvýš +2,7 / +4,6 / +1,8 | 0 / 0 / 0 |
| stránka po čtyřech | čtvrtina | +2,4 / +2,6 / +3,0 | nejvýš +3,1 / +1,5 / +1,8 | 3 / 0 / 0 |
| náhodné rozdělení archů | 0 | +6,6 / +8,1 / +7,5 | nejvýš +4,4 / +4,4 / +7,1 | 0 / 0 / 0 |
| náhodné rozdělení archů | čtvrtina | +2,0 / +5,5 / +3,4 | nejvýš +3,9 / +4,7 / +3,0 | 7 / 0 / 0 |

Bez nulových slov test pravé dělení v téhle kontrole pozná pokaždé (s rozdáními prvního běhu a I53 je to devět z deseti nad +4), se čtvrtinou nul ve čtyřech rozdáních ze šesti. „Padá slabě“ tedy platí pro kolo, které mění tabulku většiny slov; kolo, které se týká menší části textu, test nevidí.

**Po recenzi (7. 10., `docs/pozorovani/recenze_2026-10-07.md`, nález 6).** Čtyři věci závěr zužují. Síla je změřená jen pro kolo o čtyřech polohách; pro dělení o pěti, devíti a devatenácti skupinách (druh stránky, složka, arch) kontrola není a u devatenácti archů test vidí jen +2,2 až +3,7 (I42), takže složka a druh stránky mezi vyloučené nepatří. Nula „náhodná rozdělení archů“ drží stránky jednoho archu pohromadě, pro dělení po stránkách to tedy není přesně táž nula. „Arch po dvou a po čtyřech“ počítá archy v pořadí, v jakém přicházejí v textu rukou 2 a 3, ne v pořadí složky. A míra sama kolísá kolem ±1 mezi dvěma měřeními téhož, takže rozdíly pod dvě odchylky mezi děleními nic neznamenají. K dobru: na textu se zasazeným kolem jsou zvednutá i náhodná dělení (střed +0,9 až +3,5 bez nul), rukopis má střed +0,6; bez nulových slov to mluví proti jakémukoli kolu o čtyřech polohách po arších, nejen proti vyjmenovaným.

**Druhá kontrola síly: jiný počet poloh a náhodná dělení stránek** (dluh z recenze). Zasazené kolo podle líce a rubu (2 polohy), druhu stránky (5) a složky (9), dvě rozdání, pravé dělení proti šestnácti náhodným dělením téže jednotky (stránek nebo archů) do stejného počtu skupin:

| zasazené kolo podle | nulová slova | pravé dělení (dvě rozdání) | nejvyšší z 16 náhodných | kolik náhodných je stejně vysoko |
|---|---|---|---|---|
| líce a rubu (2) | 0 | +9,1 / +7,6 | +6,6 / +6,2 | 0 / 0 |
| líce a rubu (2) | čtvrtina | +6,8 / +1,6 | +6,6 / +3,8 | 0 / 9 |
| druhu stránky (5) | 0 | +5,3 / +3,6 | +3,7 / +1,9 | 0 / 0 |
| druhu stránky (5) | čtvrtina | +2,5 / +1,6 | +2,2 / +2,0 | 0 / 2 |
| složky (9) | 0 | +7,8 / +7,4 | +4,1 / +3,7 | 0 / 0 |
| složky (9) | čtvrtina | +0,9 / +1,2 | +2,5 / +1,9 | 11 / 2 |

Rukopis, ruce 2 a 3, dělení stránek proti šestnácti náhodným dělením **stránek** (ne archů) do stejného počtu skupin (jak je psán / očištěný / samostatná slova): stránka po dvou −0,1 / +0,1 / +1,2 (stejně vysoko 13 / 10 / 13 náhodných); líc a rub +1,0 / +0,4 / +0,7 (2 / 7 / 15); stránka po čtyřech +0,2 / +0,3 / +1,7 (9 / 11 / 8); druh stránky +0,4 / −0,3 / +2,2 (12 / 13 / 5).

Bez nulových slov tedy test pozná kolo o pěti a devíti polohách (pravé dělení o 1,6 až 3,7 nad všemi náhodnými). U dvou poloh pravé dělení od náhodných skoro neodliší (+9,1 proti +6,6, +7,6 proti +6,2), ale pozná, že nějaké kolo je: náhodná dělení mají střed +4,2 a +4,5, v rukopisu +0,3. Se čtvrtinou nul jen někdy (u složky vůbec). Výhrada z recenze, že složka a druh stránky mezi slabě vyloučené nepatří, tím padá pro kolo, které mění tabulku všech slov, a zůstává pro kolo, které se týká jen části textu. Proti náhodným dělením stránek žádné jmenované dělení nevyčnívá, stejně jako proti náhodným dělením archů. Na textu se zasazeným kolem jsou zvednutá i náhodná dělení (střed +4,2 a +4,5 u dvou poloh, +2,2 a +2,5 u devíti); rukopis má střed náhodných +0,3 až +0,9.

**Soubory:** `scripts/state_groups.py`, `data/state_groups_run.txt`, `scripts/state_groups_power.py`, `data/state_groups_power_run.txt`, `scripts/state_groups_power2.py`, `data/state_groups_power2_run.txt`, FAKTA I50

### Dá se dělení archů najít hledáním, bez hádání?

Devět dělení stránek, která jsme uměli vyjmenovat, nic nedalo (I50). Zbývá kolo nastavené něčím, co v seznamu není. Zkusila jsem dělení nehádat, ale hledat: archy se rozdají náhodně do dvou nebo čtyř skupin a pak se po jednom přesouvají tam, kde míra z I50 (šev uvnitř skupiny, nad stavy přeházené uvnitř vrstev) vzroste nejvíc, dokud nějaký přesun pomáhá; tři začátky, bere se nejlepší. Protože hledání vždycky něco najde, je zkouška jinde: řádky textu se rozdělí na dvě půlky (ob řádek), hledá se v každé zvlášť, a dělení, které je kolem, musí platit i v půlce, ve které se nehledalo (jeho míra tam proti týmž skupinám rozdaným mezi archy znovu, dvěstěkrát, jako odchylka), a obě půlky musí najít totéž dělení (upravený Randův index: 1 stejné, 0 jako náhoda, náhodný rozptyl kolem ±0,07). Zasazená kontrola: latina písmeno na slovo, tabulka podle skupiny a posledního znaku, skupina je náhodné rozdělení archů do čtyř; 0 a 25 % nulových slov; a týž text s tabulkou jen podle posledního znaku (žádné kolo). U zasazeného kola se tiskne i míra pravého dělení, v celém textu a v každé půlce. Pět podob textu, ruce 2 a 3 dohromady a ruka 1.

**Výsledek:** **nerozhodnuto; pokus o rukopisu neříká nic. Zkouška na půlce řádků nepotvrdí ani pravé dělení zasazeného kola, a hledání pravdu najde nanejvýš zčásti.** (První znění říkalo „z textu se najít nedá“; to bylo silnější než čísla, viz recenze.)

Zasazené kolo o čtyřech polohách v řádcích rukou 2 a 3:

| | bez nulových slov | čtvrtina nulových slov |
|---|---|---|
| pravé dělení, celý text: míra proti týmž skupinám rozdaným znovu | 33,5 proti 17,9 ± 4,4 (+3,6 odchylky) | 20,4 proti 9,7 ± 4,1 (+2,6) |
| pravé dělení v půlce řádků | +1,8 a +1,2 | +1,7 a +1,0 |
| nalezené dělení (4 skupiny), celý text: míra, a shoda s pravdou | 41,1; +0,22 | −0,09 |
| nalezené v půlkách: shoda s pravdou | +0,09 a −0,08 | +0,05 a +0,10 |
| nalezené v jedné půlce, platí v druhé? | 0,0 a −0,6 | +0,4 a −0,5 |
| shoda dělení nalezených ve dvou půlkách | −0,04 | −0,07 |

Bez kola (tabulka jen podle posledního znaku): v druhé půlce −0,3 a +1,0, shoda půlek −0,05. V řádcích ruky 1 nemá pravé dělení zasazeného kola míru nad náhodou ani v celém textu (+0,1 a +0,1).

Rukopis, čtyři skupiny, pět podob textu: míra nalezeného dělení v druhé půlce −1,9 až +0,7 odchylky u rukou 2 a 3 a −1,2 až +0,7 u ruky 1; shoda půlek −0,08 až 0,00 a −0,05 až +0,02. Dvě skupiny: −1,2 až +1,9 a −1,2 až +2,0.

- **Zkouška na půlce textu je slepá.** I dokonalé hledání, které by trefilo pravé dělení, by v druhé půlce řádků dalo jen +1,0 až +1,8, tolik co rukopis a co kontrola bez kola. Míra potřebuje celý text (+3,6 a +2,6); na půlce se ztrácí.
- **Hledání pravdu najde nanejvýš zčásti.** V celém textu bez nulových slov shoda s pravdou +0,22 (náhodou by tolik vyšlo asi jednou ze sto padesáti), jinak kolem nuly. Nalezené dělení má přitom vyšší míru než pravé (41,1 proti 33,5): hledání přeučuje, mezi miliardami rozdělení devatenácti archů je vždy nějaké, které pravé kolo přebije.
- **Jediné, co se v nalezených děleních rukopisu opakuje,** je, že archy složky T (recepty, ruka 3) padají k sobě (`T3 T5 T6` spolu v osmi nalezených děleních z deseti). To je známý rozdíl rukou a oddílů, ne kolo.

Co z toho plyne: tímhle hledáním a touhle mírou se kolo stránky z textu spolehlivě najít ani potvrdit nedá; silnější míra nebo jiné hledání zkoušené nebyly. Co jde, je **ověřit dělení, které někdo řekne předem** (I50, když kolo mění tabulku většiny slov). Kandidáta může dát něco mimo text: kresba na stránce, značka, pořadí psaní.

Meze: jedno rozdání každé kontroly; zasazené texty s nulovými slovy nebyly mezi běhy opakovatelné (pořadí množiny v `state_kinds.planted`, opraveno), takže druhý běh je jiné rozdání než první a čísla zápisu jsou z druhého; v prvním běhu vyšla shoda nalezených půlek s pravdou se čtvrtinou nul +0,47 a +0,23, v druhém +0,05 a +0,10, což samo ukazuje, jak málo jedno rozdání říká. Hledání po jednom přesunu; míra bez odečtu přeházených řádků (ty stojí u zasazených textů kolem nuly pro pravá i špatná dělení). Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nález 3).

**Soubory:** `scripts/state_groups_search.py`, `data/state_groups_search_run.txt`, FAKTA I52

### Je v textu rozvrh nastavení po řádcích?

Bod 9 z [Co by rozhodlo](analyza_kola_co_by_rozhodlo_2026-10-07.md#co-by-teorii-kola-rozhodlo). Sloupec na f49v jde v cyklu šesti značek, jedna na řádek, přes hranice odstavců. Kdyby to byl rozvrh nastavení pomůcky, měl by se cyklus projevit i tam, kde zapsaný není. A první znak řádku se vyhýbá znaku nad sebou a o dva řádky níž se vrací (I46), což by dělal cyklus dvou. Míra je táž jako v I42 a I50, jen místo archu stojí místo řádku v cyklu: číslo řádku na stránce (od prvního řádku odstavcového textu) modulo 2 až 7. Tři pohledy: cyklus sám jako stav (říká místo v cyklu něco o dalším slově, když je slovo známé), a šev a první znak řádku uvnitř vrstev cyklu. Proti týmž řádkům s vnitřními slovy v náhodném pořadí. Nula navíc: řádky každé stránky očíslované v náhodném pořadí, osmkrát, cyklus šesti. Zasazená kontrola: latina písmeno na slovo, tabulka jiná pro každé místo cyklu šesti, sama a spolu s posledním znakem předchozího slova; 0 a 25 % nulových slov; měřeno pravou délkou cyklu i ostatními. Pět podob textu (bez bucket korpusu), ruce 2 a 3 dohromady a ruka 1.

**Výsledek:** **u rukou 2 a 3 není rozvrh, při kterém místo řádku v cyklu samo mění celou tabulku (rukopis nejvýš +2,3, taková tabulka +13,4). Bez nulových slov padá spolehlivě (kontrola síly +11,3 až +13,4), se čtvrtinou nulových slov slabě (+3,0 až +7,7; náhodná číslování rukopisu dávají až +3,0). Tabulka měněná cyklem i švem naráz padá slabě (bez nulových slov +2,4 až +4,5, pokaždé nad náhodnými) a se čtvrtinou nul ji test nerozliší. U ruky 1 test sílu nemá, a právě tam vychází cyklus tří řádků ve všech podobách nad náhodná číslování; došetření (níž) ho nepotvrdilo ani nevyvrátilo: stopa, ne nález.**

Zasazený cyklus šesti, cyklus jako stav, podle délky, kterou se měří (bez nul / se čtvrtinou nul):

| měřeno délkou | řádky rukou 2 a 3 | řádky ruky 1 |
|---|---|---|
| 6 (pravá) | +13,4 / +4,1 | +1,8 / +2,1 |
| 2 a 3 (dělitelé šesti, část vidí právem) | +4,0 a +5,3 / +1,8 a +5,1 | −0,4 a +0,6 / +0,8 a +2,1 |
| 4, 5, 7 (špatné) | +1,5, +2,3, +1,4 / +0,9, +3,8, 0,0 | +1,0, −0,3, +1,6 / −0,4, +0,7, +2,1 |

Když se tabulka mění s cyklem i švem naráz, vidí test v řádcích rukou 2 a 3 pravou délkou +5,1 / +3,0 (cyklus jako stav) a +5,5 / +1,3 (šev uvnitř cyklu).

Rukopis, cyklus jako stav (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| délka cyklu | ruce 2 a 3 | ruka 1 |
|---|---|---|
| 2 | +0,3 / +0,3 / 0,0 / −0,8 / +0,6 | 0,0 / +0,3 / −0,1 / +0,2 / −0,2 |
| 3 | −0,6 / −0,4 / −0,1 / +0,8 / −0,3 | **+2,5 / +2,9 / +3,3 / +2,5 / +3,8** |
| 4 | +1,6 / +1,2 / +0,4 / −0,7 / +1,4 | +0,9 / +1,2 / +0,4 / +0,7 / +1,1 |
| 5 | +1,5 / +1,2 / 0,0 / +1,1 / +2,3 | −0,2 / −0,8 / −1,2 / +0,3 / +1,0 |
| 6 | +1,2 / +0,8 / −0,8 / +0,3 / +0,6 | +1,4 / +2,8 / +1,9 / +3,5 / +2,1 |
| 7 | +0,7 / +1,4 / +0,1 / +0,5 / −0,4 | +1,9 / +2,9 / +1,1 / +1,8 / +3,3 |
| 8 náhodných číslování (cyklus 6), nejvyšší | +1,9 / +2,1 / +3,0 / +0,9 / +0,7 | +2,1 / +1,3 / +1,6 / +2,4 / +1,4 |

- **Ruce 2 a 3:** cyklus jako stav nejvýš +2,3, zasazený cyklus šesti +13,4 a se čtvrtinou nul +4,1. Šev uvnitř cyklu −0,9 až +4,0 (nejvyšší u délky 5 ve volném řezu, kde náhodná číslování dávají +1,2 až +3,5), první znak řádku uvnitř cyklu −1,8 až +0,9. Cyklus dvou, který by vysvětlil návrat znaku o dva řádky níž, dává −0,8 až +0,6.
- **Ruka 1:** zasazený cyklus test v jejích řádcích nevidí (+1,8 / +2,1 pravou délkou, špatná délka 7 dá totéž). Rukopis přitom dává u délky 3 ve všech pěti podobách +2,5 až +3,8, pokaždé nad všemi osmi náhodnými číslováními; délky 6 a 7 jsou hned za ní. Podoby textu nejsou nezávislé, délek se zkoušelo šest a osm náhodných číslování je málo, takže je to stopa. Ruka 1 je ta, která psala f49v i kolo. Došetření je hned níž.

Meze: řádky se číslují od prvního řádku odstavcového textu stránky; rozvrh, který by běžel dál přes stránky nebo začínal znovu s odstavcem, test nezkouší. Se čtvrtinou nulových slov dala u zasazeného cyklu špatná délka 5 skoro totéž co pravá (+3,8 proti +4,1), takže při neúplné tabulce test délku nerozliší. Jedno rozdání každé zasazené tabulky, a u I50 se totéž číslo mezi rozdáními lišilo o polovinu; kontrola, kterou si I50 doplnilo (pravé číslování proti náhodným číslováním na zasazeném textu), je hned níž. Po recenzi 7. 10.

**Dodatečná kontrola síly** (chyběla, doplněno po recenzi). Zasazený cyklus šesti v řádcích rukou 2 a 3, tři rozdání každého případu, pravé číslování proti šestnácti náhodným číslováním téhož zasazeného textu:

| zasazená tabulka | nulová slova | pravé číslování, cyklus jako stav (tři rozdání) | nejvyšší z 16 náhodných | kolik náhodných je stejně vysoko |
|---|---|---|---|---|
| podle cyklu | 0 | +13,3 / +11,3 / +13,4 | +1,7 / +1,3 / +3,0 | 0 / 0 / 0 |
| podle cyklu | čtvrtina | +7,7 / +5,3 / +3,0 | +3,1 / +1,4 / +2,0 | 0 / 0 / 0 |
| podle cyklu a švu | 0 | +4,5 / +3,2 / +2,8 | +2,0 / +1,4 / +1,3 | 0 / 0 / 0 |
| podle cyklu a švu | čtvrtina | +0,4 / +5,7 / +2,0 | +2,0 / +1,3 / +2,4 | 7 / 0 / 2 |

Šev uvnitř cyklu u tabulky podle cyklu a švu: bez nul +4,3 / +4,2 / +2,4 (náhodná nejvýš +1,4 / +1,7 / +1,1, žádné stejně vysoko), se čtvrtinou nul +1,8 / +1,6 / +0,6 (stejně vysoko 1 / 3 / 2). Cyklus, který sám mění tabulku, tedy test pozná mezi náhodnými číslováními téhož zasazeného textu pokaždé, i se čtvrtinou nulových slov; nejnižší rozdání (+3,0) ale leží na úrovni toho, co v rukopisu dá číslování bez významu, takže se čtvrtinou nul je to slabé vyloučení. Cyklus složený se švem pozná bez nulových slov (ale jen s +2,4 až +4,5, takže „padá slabě“), a se čtvrtinou nul ho nerozliší.

**Došetření cyklu tří u ruky 1.** Zasazená kontrola u ruky 1 nefunguje, tak jsem se ptala stopy samé na čtyři věci (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova):

| otázka | co vyšlo |
|---|---|
| cyklus tří změřený dvakrát (míra má vlastní šum) | +2,3 / +3,3 / +2,6 / +3,3 / +3,4 a znova +2,4 / +3,1 / +3,0 / +1,5 / +3,2 |
| šedesát náhodných číslování řádků stránky: nejvyšší, a kolik jich je stejně vysoko jako cyklus tří | +3,0 / +3,1 / +2,4 / +2,4 / +2,8; 2 / 1 / 0 / 6 / 0 ze 60 |
| je to poloha na stránce? třetina stránky místo cyklu | +2,2 / +1,9 / +1,0 / +0,5 / +0,7 |
| totéž, bloky po třech řádcích | +0,3 / +0,3 / −0,2 / +1,3 / +1,2 |
| řádky počítané od začátku odstavce | +1,3 / +1,7 / +2,4 / +1,9 / +1,6 |
| každá půlka stránek zvlášť (liché a sudé v pořadí) | +0,7 a +0,1 / +0,8 a +0,4 / +0,8 a +1,4 / +0,5 a +0,2 / +0,9 a +1,6 |

Šedesát náhodných číslování dá nejvýš +2,4 až +3,1. Cyklus tří (tři měření téhož: +2,3 až +3,8, jednou +1,5) leží nad všemi nebo skoro všemi, podle toho, které měření se vezme; „šest ze šedesáti“ ve volném řezu je proti tomu jednomu nízkému měření, tedy šum míry (kolem ±1), ne vlastnost té podoby. Na půlkách stránek +0,1 až +1,6; na polovině textu se ale čeká zhruba polovina (+1,2 až +1,9), takže to není vyvrácení. Od začátku odstavce +1,3 až +2,4. Polohu na stránce vyloučit nejde: třetina stránky dává v textu, jak je psán, a v očištěném +2,2 a +1,9, skoro tolik co cyklus; nic nedávají jen bloky po třech řádcích. Délek se zkoušelo šest a podoby textu na sobě závisejí. Závěr: stopa, nepotvrzená ani nevyvrácená; text ruky 1 (1 250 řádků) na rozhodnutí nestačí. (Odstavec přepsán po recenzi 7. 10., `docs/pozorovani/recenze_2026-10-07.md`, nález 7; první znění říkalo „poloha na stránce to není“ a bralo půlky stránek jako vyvrácení.)

**Soubory:** `scripts/state_line_cycle.py`, `data/state_line_cycle_run.txt`, `scripts/state_line_cycle_hand1.py`, `data/state_line_cycle_hand1_run.txt`, `scripts/state_line_cycle_power.py`, `data/state_line_cycle_power_run.txt`, FAKTA I51

### Je v textu nastavení řádku, které není nikde zapsané?

Otázka RemoteFox (10. 10. 2026): list f66r má znak před každým řádkem; kdyby se pomůcka nastavovala s každým řádkem znovu, rozmazala by se tabulka švu v součtu přes celý text? Nastavení řádku se dosud zkoušelo jen přes něco zapsaného (první znak řádku, cyklus, arch; I42, I51, I57, I59, I80). Tady bez znalosti toho, co nastavení dělá: dvě slova psaná pod jedním nastavením se shodují častěji než dvě slova pod dvěma. Míra: shoda dvou vnitřních slov řádku v rysu (slovo, začátek, jádro, koncovka, první znak; a začátek a první znak jen mezi slovy po stejném posledním znaku předchozího slova) proti shodě se slovem na stejném místě sousedního řádku a jiných řádků stránky, podle vzdálenosti míst; „daleko“ je 4 až 8 míst. Nula: slova každého místa rozdaná znovu mezi řádky stránky, 300krát. Zasazená kontrola: do rozdaného textu nastavení pro každý řádek, hodnoty rysu posunuté po kruhu podle četnosti (kolo o 17 polohách náhodně, a slabá pomůcka ve výchozí poloze v polovině řádků), ve všech slovech, v polovině a ve čtvrtině. Šest podob textu, ruce 2 a 3 dohromady a ruka 1. Předpověď v docstringu před prvním během; srovnání se sousedním řádkem přibylo po zkušebním běhu.

**Výsledek:** **u rukou 2 a 3 padá nastavení vlastní každému řádku, které by řídilo polovinu slov a víc: slovo se s vlastním řádkem neshoduje víc než se sousedním (daleko, −2,4 až +1,5 odchylky přes všechny rysy a podoby), zasazené nastavení v polovině slov dá u začátku, jádra a prvního znaku +3,9 až +17,0. Čtvrtinu slov test nevidí (−0,3 až +4,1). Ani šev není nastavený po řádcích. U ruky 1 je u začátků slov stopa (+1,5 až +2,5), velká jako nastavení zasazené do poloviny slov; test tam nerozhodne.**

| rys | ruce 2 a 3, rukopis | zasazeno do poloviny slov (kolo o 17 / slabá pomůcka) | ruka 1, rukopis |
|---|---|---|---|
| začátek | 0,0 až +1,5 | +10,3 až +17,0 / +7,3 až +12,7 | +1,6 až +2,1 |
| jádro | −1,4 až 0,0 | +7,6 až +14,2 / +4,0 až +6,6 | +0,1 až +1,5 |
| koncovka | −2,4 až −1,3 | +3,8 až +4,7 / +1,4 až +2,9 | −1,0 až +0,1 |
| první znak | −1,8 až −0,2 | +6,9 až +10,2 / +3,9 až +5,8 | +0,4 až +1,6 |
| celé slovo | −2,0 až −1,0 | +1,3 až +2,9 / +0,7 až +1,7 | −0,2 až +1,7 |
| začátek po stejném posledním znaku (šev) | −0,9 až +1,1 | +5,0 až +8,9 / +3,1 až +6,4 | +1,5 až +2,5 |
| první znak po stejném posledním znaku | −1,5 až +0,1 | +5,3 až +7,2 / +2,7 až +4,4 | +1,0 až +2,7 |

Čísla jsou rozdíl „vlastní řádek minus sousední řádek“ na vzdálenost 4 až 8 míst v odchylkách rozdaných textů, rozsah přes šest podob.

- **Sousední řádky se shodují víc než ostatní řádky stránky:** u rukou 2 a 3 „sousední minus ostatní“ daleko +4,1 až +5,8 u slova, +4,4 až +6,1 u koncovky, +2,8 až +5,3 u prvního znaku. Text se mění plynule po stránce. Nastavení, které drží několik řádků a mění se pomalu, proto tenhle test od takového posunu neodliší; vylučuje jen nastavení, které je řádek od řádku nezávislé.
- **Tabulka švu je pro všechny řádky jedna.** Slova po stejném posledním znaku začínají uvnitř řádku stejně často stejně jako mezi sousedními řádky. Co se nastavuje po řádku (znaky na f66r), tedy není to, co dělá šev.
- **Ruka 1:** stopa je jen na velké vzdálenosti (na 1 až 3 místa −0,2 až +0,9 u švu), polovinu vzdálených dvojic drží 12 stránek, hlavně farmacie, ale rozdíl je i v herbáři. Zasazené nastavení v polovině slov dává v jejích řádcích u švu +1,1 až +3,2, tedy stejně. Je to čtvrté místo, kde u ruky 1 stav řádku něco naznačuje (I42, I51, I59), a první, které se neopírá o žádný zapsaný znak.
- **Ruka 5** (psala f66r; 78 řádků, rychlý počet bez výpisu): nastavení řádku ve všech slovech by u začátků dalo +6 až +9, rukopis má +0,6 a −0,4.

Meze: zasazená kontrola je posun po kruhu, tedy jeden druh nastavení; nastavení, které řídí čtvrtinu slov, test nevidí; nastavení sousedních řádků, která na sobě závisejí, test nevidí; sedm rysů, dvě skupiny rukou a šest podob, které na sobě závisejí. Nezávislá recenze byla zadaná a zastavená dřív, než co našla. Bez recenze.

**Soubory:** `scripts/line_setting.py`, `data/line_setting_run.txt`, obrázek `scripts/line_setting_figure.py`, `data/line_setting_figure_run.txt`, `images/teorie/nastaveni_radku.png`, FAKTA I91

### Je šev pootočení kola? (jedno rozdělení začátků posunuté po kruhu)

Bod 11 z [Co by rozhodlo](analyza_kola_co_by_rozhodlo_2026-10-07.md#co-by-teorii-kola-rozhodlo). Jestli poslední znak napsaného slova nastavuje kolo a začátek dalšího slova se z něj čte na místě posunutém o to nastavení, je rozdělení začátků po každém konci slova totéž rozdělení, jen pootočené: stejné podíly, jen u jiných začátků. Ať je pořadí na kruhu jakékoli, musí platit dvě věci, které jdou zkusit bez jeho znalosti: začátky jsou po každém konci stejně nerovné (stejná entropie) a podíly seřazené od největšího jsou stejné. Měřeno pro každý častý konec slova (aspoň 250 dvojic uvnitř řádku), s rozptylem ze 400 převzorkování; a pro každé dva konce vzdálenost seřazených podílů proti téže vzdálenosti u dvou vzorků z jednoho rozdělení. Zasazená kontrola: šev vyrobený posunem po kruhu, se stejnými počty dvojic. Šest podob textu.

**Výsledek:** **padá spolehlivě: šev není jedno rozdělení posunuté po kruhu.** Ruce 2 a 3, text, jak je psán:

| po slově na | dvojic | nejčastější začátky dalšího slova | entropie (rozptyl) |
|---|---|---|---|
| `-n` | 3 487 | `ch` 41 %, `o` 34 %, `q` 7 % | 2,21 (2,15 až 2,26) |
| `-s` | 367 | `a` 38 %, `o` 28 %, `ch` 18 % | 2,29 (2,13 až 2,40) |
| `-r` | 2 884 | `ch` 30 %, `o` 30 %, `a` 25 % | 2,39 (2,33 až 2,44) |
| `-l` | 2 769 | `ch` 35 %, `o` 22 %, `k` 12 % | 2,77 (2,71 až 2,81) |
| `-y` | 8 700 | `q` 33 %, `o` 21 %, `ch` 16 % | 2,78 (2,75 až 2,81) |
| `-d` | 268 | `q` 27 %, `o` 23 %, `ch` 18 % | 2,83 (2,63 až 2,94) |
| `-o` | 302 | `l` 26 %, `d` 13 %, `o` 10 % | 3,19 (3,04 až 3,27) |

- **Po různých koncích jsou začátky různě nerovné:** od 2,21 do 3,19 bitu, při nejistotě kolem ±0,05 u častých konců (u `-d` a `-s` až 0,2; oba kraje rozpětí, `-n` a `-o`, to nemění). Zasazený posun dá 2,83 až 2,97 a test ho nechá projít (žádná z 21 dvojic konců se od jednoho rozdělení neliší: podíl 21 až 94 %).
- **Platí to ve všech podobách textu a u všech rukou:** rozpětí entropií je 0,3 až 1,3 bitu (ruka 1 v textu, jak je psán: 2,63 až 3,28).
- **Jedna dvojice konců je si nápadně blízko: `-y` a `-l`.** Seřazené podíly 33, 21, 16, 8 % a 35, 22, 12, 10 %, v textu na samostatná slova 34, 21, 16, 8 % u obou; jen u jiných začátků (`q`, `o`, `ch` proti `ch`, `o`, `k`). U rukou 2 a 3 je to nejbližší dvojice (vzdálenost 0,03 až 0,09) a v textu na samostatná slova a v bucket korpusu je zamítnutí nejmírnější (1,5 až 3 % vzorků je aspoň tak daleko, jinde žádný ze 400); jedno rozdělení to tedy není ani tam. U ruky 1 to neplatí (0,18 až 0,21). Dva konce ze sedmi nejsou kolo, ale je to místo, kam se podívat: `o` zůstává u obou druhé a `q` s `ch` si mění místo.
- **Co to pro teorii znamená:** šev v rukopisu není obyčejný posun jedné tabulky začátků. Jestli je to čtení z kola, má každé nastavení vlastní rozdělení, tedy vlastní tabulku, ne tutéž pootočenou.

Meze: zkouší jen čistý posun jednoho rozdělení přes všechny začátky; kolo, kde se posouvá jen část začátků, nebo dvě kola naráz, nevidí. Po recenzi 7. 10. (`docs/pozorovani/recenze_2026-10-07.md`, nález 9).

**Soubory:** `scripts/seam_as_shift.py`, `data/seam_as_shift_run.txt`, FAKTA I43

### Říká kolo, které znaky jsou písmena? (kostry slov ze znaků kola a ze zbytku)
Sázka RemoteFox (6. 10.): kolo na f57v je návod, možná ne převodník jedna ku jedné, ale „tohle si nikdo nepoznamená jen tak“. Nejprostší věc, kterou list říká, je, které znaky stojí samy: řada sedmnácti má `o l d r k m p/f t y` a k nim znaky, které text nepoužívá, a vynechává znaky, které tvoří řetízky (`e`, `a`, `i`, `n`, `ch`, `sh`, `q`, `s`). Čteno jako návod: „tohle jsou písmena, ostatní je výplň“, nebo obráceně. Kdyby jedna z koster nesla otevřený text, byla by slova se stejnou kostrou homofony a po redukci na kostru by se muselo ukázat pořadí řeči: vazba kostry na další kostru by byla několikrát silnější než vazba celých slov, protože by ji přestala zakrývat výplň. Měřeno mírou z [vazby častých tvarů](EXPERIMENTY_do_2026-10-29.md#maji-caste-tvary-slov-vlastni-sousedy-nad-sev-a-je-to-vec-slova-nebo-jeho-tvaru) pro pět koster: znaky kola v pořadí, jak ve slově stojí; totéž bez `o` a `y`; jen vysoký znak; znaky mimo kolo; znaky mimo kolo jako počty (kolik `e`, kolik čárek `i`, `a` ano nebo ne, lavice ano nebo ne). Ruce 2 a 3 a ruka 1, text, jak je psán, a po opatrném řezu; nula prohazuje celá slova se zachovaným švem a teprve pak se redukuje. Kontrola pro každou kostru: latinský text písmeno na slovo, tabulka rozdaná přes kostry rukopisu, celé slovo losované mezi slovy s tou kostrou; to je šifra, kterou by takový návod popisoval. Předpověď před měřením: nosná kostra vazbu zvedne, nenosná sníží.

**Výsledek:** **padlo spolehlivě pro obě podoby „kostra je písmeno, zbytek výplň“; o jiných čteních kola to neříká nic.** Kde kostra písmeno nese, vazba po redukci vyskočí: u rukou 2 a 3 ze 42 až 76 tisícin bitu na výskyt mezi celými slovy na 125 až 168 mezi kostrami (63 až 199 odchylek), u samotného vysokého znaku na 28 (90 odchylek; vysoký znak má jen 10 tříd, takže kontrola v něm píše pětinu abecedy). V rukopisu redukce vazbu snižuje: celá slova 37,3; kostra ze znaků kola 23,5; bez `o` a `y` 15,8; vysoký znak 5,6; znaky mimo kolo 11,4; jejich počty 5,6. U ruky 1 stejně (19,4 → 14,6 / 3,1 / 3,1 / 9,7 / 6,4; kontrola 16 až 112) a po opatrném řezu taky (40,7 → 23,7 / 13,5 / 3,9 / 13,5 / 5,2; kontrola 28 až 189). Malá vazba koster většinou zůstává jistě nad nulou (až 41 odchylek), ale je to táž vazba tvarů, kterou mají celá slova, jen zmenšená. Předpověď vyšla v podobě „nenosná“. Meze: zkouší jen čtení, kde jedno slovo nese jednu jednotku danou kostrou. Kostru jako několik písmen za sebou, kolo jako klíč s více abecedami, kolo jako návod k něčemu jinému než k výběru znaků a kolo jako předpis bez obsahu tenhle pokus nezkouší. Dvě výhrady, které vyšly najevo až potom: nula téhle míry nedrží místo v řádku, což čísla rukopisu zvedá a kontrolám nepřidává nic (F23), a kontroly byly bez nulových slov, takže kostru schovanou pod těžkými nulami pokus nevidí.

**Soubory:** `scripts/wheel_skeleton.py`, `data/wheel_skeleton_run.txt`, FAKTA I35

### Je střed kola návod k přeskládání slov?
Čtení RemoteFox (6. 10.): „takhle bych nakreslil význam transpozice, kdybych nevěděl, jak to vyjádřit: banda postav, co na sebe ukazuje prsty, a kolem nich řetězce. Prohazuj řetězce.“ A jeho důvod, proč list brát vážně: kdyby byl zbytečný, nikdo by jím nezabral stránku; pomůcka se dá snadno vyrobit a nejspíš něco míchá. Sedí to s tím, co na středu viděli čtenáři naslepo: dvě dvojice postav (spodní s pravou, horní s levou), ne kruh čtyř (I33). Na listu samém se to změřit nedá, čtyři nápisy u postav a čtyři slova v kříži stojí v rukopisu jednou. Změřit jde, co by takové přeskládání udělalo s textem. Měření je obecné a jeho zápis je v Experimentech ([Je pořadí slov v řádku něčím víc než švem?](EXPERIMENTY_do_2026-10-29.md#je-poradi-slov-v-radku-necim-vic-nez-svem)); tady jsou tři čtení listu a co s nimi čísla dělají.

> !! **Upřesnění RemoteFox (6. 10. 2026 odpoledne):** „řetězce“ nejsou slova v řádku. Transpozicí myslel úpravu slova samého: „jsem myslel že nahrazuješ části slova, nebo přidáváš koncovky, nebo něco takového“, například `qo-` napsané jako `y-`. Všechna čtení níž berou řetězec jako celé slovo a měří pořadí slov; platí jako měření pořadí, ale jeho čtení středu netestují. To je krok 2 v [teorii kola](remotefox_teorie.md) a změřené není.

**Výsledek:** **trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nulových slov; volné přeházení slov uvnitř řádku je otevřené a od postupu bez paměti ho měření neodliší.**

- **Řetězce jsou kusy textu po sedmnácti nebo po čtyřech:** slova psaná trasou přes mřížku 4 × 17 nebo 17 × 4. Zasazená tabulka psaná takovou trasou má vrchol vazby na vzdálenosti 4 nebo 17 (46 až 73 tisícin bitu, se 30 % nulových slov 24 až 43); rukopis nemá do vzdálenosti 24 nikde víc než 16,4 (F26).
- **Řetězce jsou slova a prohazují se po čtyřech nebo po dvou:** v měření vazby je kontrola vidět slabě (2,5 až 3,8 odchylky) a rukopis kromě opakování u ruky 2 nic takového nemá. Silnější zkouška je [lamač tabulkové šifry](EXPERIMENTY_do_2026-10-29.md#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo) puštěný na text, ve kterém se prohození vrátí zpět (po dvou, po čtyřech, celý řádek pozpátku): skutečný text získá o −135 až +60 natů jinak než tentýž text zamíchaný, tabulka do 45 % nulových slov by dala o 900 až 2 400 víc (F30). Sedí to na to, co čtenáři viděli na rukou postav (dvě dvojice), ale v textu to není.
- **Slova řádku se přeházejí bez pevného vzoru,** nebo se vzorem, který se mění řádek od řádku, a šev vzniká až při psaní. U ruky 3 se skutečné pořadí vnitřních slov řádku od přeházeného neliší víc, než test rozliší (0,9 odchylky z padesáti přeházení; tabulka bez nul v jejích řádcích 5,1, latina slovo za slovo 10,9), u ruky 2 je opakování u souseda a o slovo dál, u ruky 1 slabá vazba jen u souseda (F25). Stejná čísla dá postup, který slova řádku losuje bez paměti. Stará námitka proti přeházení (E7) stála na švu a neplatí.
- **Co přeházení nechá: skladba řádku.** Ať slova řádku stojí jakkoli, řádek si nechá, z čeho je složený, a text jazyka je v řádku vyvážený: počet některé směsi tříd kolísá míň než náhodou. Kus slova s málo třídami (koncovka, začátek, druhý znak) takové vyvážení nemá u žádné ruky (nosič by nechal 14 až 39 odchylek, rukopis má od −4,6 do +1,2), takže písmeno nenese ani při přeházených slovech. Pro tabulku přes celá slova míra nerozhodne: obyčejná tabulka by byla vidět (13,3 odchylky proti 2,8 u rukou 2 a 3), ale tabulka, která barvu řádku dělá výběrem mezi tvary téhož písmene, se schová (3,7) ([zápis](EXPERIMENTY_do_2026-10-29.md#ma-radek-skladbu-jakou-by-nechal-text-prehazeny-uvnitr-radku), F28).

Aby se takový text dal číst zpět, musel by buď nést obsah, kterému na pořadí uvnitř řádku nezáleží (výčet), nebo by čtenář musel znát vzor přeházení. Ve slovech samých vzor zapsaný není: místo v řádku o vnitřních slovech neříká skoro nic (A26), řádek tedy není seřazený podle žádného rysu slova. Prošlo [šestou recenzí](docs/pozorovani/recenze_2026-10-06_c.md).

**Soubory:** `scripts/tie_by_distance.py`, `data/tie_by_distance_run.txt`, `scripts/line_composition.py`, `data/line_composition_run.txt`, `scripts/table_solver.py`, `data/table_solver_twos_run.txt`, `data/table_solver_fours_run.txt`, `data/table_solver_backwards_run.txt`, FAKTA F25, F26, F28, F30

### Otáčí tabulku poslední znak předchozího slova? (stav ze švu)
Sázka RemoteFox (6. 10.): kolo je návod a nejspíš „mixuje všechno možné“. Jedno takové čtení má oporu přímo na listu. V prstencích f57v stojí položky „značky a slovo“ a skupina značek končí stejným znakem jako slovo před ní častěji než náhodou (7 z 29, I31). Tak by vypadal příklad k tabulce se stavem: „tenhle znak se po slově, které končí takhle, píše tímhle slovem“. Šifra toho druhu schovává pořadí řeči z konstrukce. Totéž slovo je po jiném slově jiné písmeno, takže vazba sousedních tvarů slov je zlomek toho, co nechá jedna tabulka, a lamač jedné tabulky nenajde nic. Adresát ji přitom čte, protože stav je poslední znak předchozího slova a ten vidí. Šev, jediná vazba sousedů, kterou rukopis má, by v tom čtení bylo otáčení kola.

Dvě měření na celém textu. **Počítání na trojicích:** v trojicích sousedních vnitřních slov řádku a b c se měří, co říká poslední znak slova a (čtyři nejčastější koncové znaky a „ostatní“) o slově c, když je známé slovo b mezi nimi. Nula prohazuje stavy mezi trojicemi se stejným slovem b, takže šev (stav × b) i vazba sousedů (b × c) zůstávají přesně. Co dělá skladba řádku, odečítá srovnání s týmiž řádky s vnitřními slovy přeházenými. Zrcadlově se totéž měří s prvním znakem slova c a slovem a, protože nevíme, která strana švu se mění (D6). **Lamač:** `scripts/table_solver.py` nad jednotkou „slovo se stavem před sebou“; lamač sám je popsaný v [Experimentech](EXPERIMENTY_do_2026-10-29.md#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo). Kontrola pro obojí: latinský text písmeno na slovo, pro každý stav vlastní tabulka rozdaná náhodně přes tvary rukopisu; stav je třída posledního znaku naposledy napsaného slova, nulová slova ho mění taky a první slovo řádku má stav vlastní. Pět podob textu, ruce 2 a 3 dohromady a každá ruka zvlášť. Předpověď před měřením: nic.

**Výsledek:** **u rukou 2 a 3 padá pro tabulku s nejvýš čtvrtinou nulových slov; s polovinou nul padá slabě; u ruky 1 test nerozhodne.**

| text | co říká konec slova a o slově c při známém b, tisíciny bitu na trojici (odchylky) | proti přeházeným řádkům, odchylky | zrcadlově | vazba sousedních tvarů na pár |
|---|---|---|---|---|
| tabulka otáčená švem, řádky rukou 2 a 3 | 66,1 (10,1) | 11,1 | −0,5 (−0,1) | 30,9 (5,0) |
| táž se čtvrtinou nul | 41,8 (7,5) | 4,9 | 8,2 (1,6) | 10,6 (1,8) |
| táž s polovinou nul | 21,8 (3,5) | 3,5 | −2,3 (−0,4) | −4,3 (−0,7) |
| táž s osmi stavy podle koncového znaku (test se dívá na čtyři a „ostatní“) | 73,9 (13,1) | 15,3 | 2,4 (0,4) | 24,0 (4,1) |
| jedna tabulka pro všechny stavy | 3,6 (0,6) | 0,2 | 0,5 (0,1) | 90,1 (15,1) |
| latina slovo za slovo | 42,7 (7,0) | 5,8 | 46,7 (7,2) | 36,5 (12,6) |
| **ruce 2 a 3, jak je psán** | 8,7 (1,4) | 1,2 | 9,6 (1,8) | 19,2 (4,3) |
| **ruka 2** | 13,1 (1,5) | 1,2 | 17,3 (2,1) | 30,4 (3,4) |
| **ruka 3** | 4,7 (0,6) | 0,7 | 10,4 (1,5) | 10,5 (1,3) |
| **ruka 1** | 16,3 (1,7) | 1,2 | 18,9 (2,0) | 23,0 (3,0) |

Zasazená tabulka v řádcích jedné ruky, bez nul / se čtvrtinou / s polovinou nul: ruka 2 37,4 (4,5) / 49,1 (5,5) / 13,4 (1,5); ruka 3 42,9 (5,3) / 22,8 (3,2) / 12,8 (1,7); ruka 1 13,6 (1,6) / 21,8 (2,6) / 13,4 (1,6), s osmi stavy 40,4 (4,6).

- **Tabulka se stavem vazbu sousedů opravdu schová:** 30,9 tisíciny bitu na pár proti 90,1 u jedné tabulky, v řádcích ruky 3 jen 2,9 a v řádcích ruky 1 6,3 (rukopis 10,5 a 23,0). Měření pořadí slov (F25) ani lamač jedné tabulky by ji tedy neviděly. Tohle počítání ji vidí.
- **Ruce 2 a 3 dohromady nemají nic:** 8,7 (1,4 odchylky), po vyčištění 10,6 (1,7). Tabulka by dala 66,1 (10,1), se čtvrtinou nul 41,8 (7,5), a test snese i jiný počet stavů, než jaký sám předpokládá (73,9). S polovinou nul dá tabulka 21,8 (3,5); tam je rozdíl proti rukopisu slabý.
- **Ruka 3 zvlášť nic (4,7; 0,6), ruka 2 13,1 (1,5).** V jejich řádcích dá tabulka bez nul 42,9 (5,3) a 37,4 (4,5), se čtvrtinou nul 22,8 (3,2) a 49,1 (5,5). Po jedné ruce je síla menší.
- **Ruka 1 má 16,3 až 19,7 ve všech pěti podobách (1,7 až 2,6 odchylky) a zasazená tabulka dá v jejích řádcích 13,4 až 40,4 (1,6 až 4,6).** Test tam nerozliší nic. Je to táž ruka, u které nerozhodlo ani měření pořadí (F25).
- **Po řezu slitých slov číslo roste, ale v obou směrech:** ruce 2 a 3 19,9 až 22,7 (3,8 až 4,9 odchylky), zrcadlově 14,7 až 22,6 (u slov na samostatná slova je zrcadlově míň, 14,7 proti 20,5). Tabulka se stavem zrcadlově nedá nic (−2,3 až 8,2). V obou směrech to dává jazyk (latina 42,7 a 46,7) a dává to řez sám: kus odříznutý od svého slova zůstává svázaný se sousedem z obou stran (C13).
- **Lamač nad slovy se stavem** najde v řádcích rukou 2 a 3 zasazenou tabulku bez nul z 88 % (zisk 5 396, pravý klíč 5 152; tři starty z pěti). Na rukopisu získá 3 403 / 3 355 / 3 705 (latina / italština / němčina), na zamíchaném 3 387 až 3 475 / 3 195 až 3 340 / 3 388 až 3 805 (s italštinou je skutečný text o 15 natů nad všemi třemi zamíchanými, s latinou a němčinou uvnitř jejich rozsahu). Tolik získá i klíč, který nečte nic než řetěz stavů: jednotka v sobě nese stav a ten udělalo slovo před ní. Proto lamač tabulku s nulovými slovy nenajde (klíč, který čte jen řetěz, získá 3 053 až 3 217; pravý klíč 4 212 při 15 % nul, kam žádný z pěti startů nedošel, a 2 966 až 1 073 při 30 až 60 %) a v řádcích jedné ruky taky ne. Lamač tedy potvrzuje počítání jen v nejužší podobě: tabulka bez nul u rukou 2 a 3.

Meze. Stav je tu třída posledního znaku slova (čtyři nejčastější a ostatní); stav daný něčím jiným (celou koncovkou, délkou slova, místem v řádku) pokus nezkouší. Každá kontrola je jedno rozdání a odchylky proti přeházeným řádkům jsou z deseti přeházení, tedy hrubé (u ruky 1 vyšlo zrcadlově 5,9 jen proto, že přeházené řádky měly náhodou malý rozptyl; proti nule je to 2,0). U ruky 1 a pro tabulku s polovinou nul test nerozhoduje. První verze míry (trojná interakce po vyrovnání dvojných tabulek, proti slovům zamíchaným se zachovaným švem) byla špatně: zamíchání mění dvojné tabulky a s nimi vychýlení řídké statistiky, a obyčejná tabulka v ní vyšla −57 tisícin bitu. Výpis z ní není uložený. Předpověď vyšla. Prošlo [sedmou recenzí](docs/pozorovani/recenze_2026-10-06_d.md): bez vážného nálezu, čtyři drobnosti opravené.

**Soubory:** `scripts/state_from_seam.py`, `data/state_from_seam_run.txt`, `scripts/table_solver.py`, `data/table_solver_state_bench.txt`, `data/table_solver_state_run.txt`, FAKTA I36

### Pravidla jako inverze: jak to potvrdit, a znak `x` v knize

K teorii RemoteFox, že substituční pravidla kola se mají číst jako inverze ([oddíl na stránce analýzy kola](remotefox_analyza_kola.md#substitution-rules-as-an-inversion-what-was-replaced-is-not-in-the-text)): co na kole stojí a kniha to nepíše, je strana pravidla, která byla nahrazena. Do 12. 10. 2026 stálo na té stránce.

**Jak to potvrdit** (otázka RemoteFox, 11. 10. 2026). Tři kroky od nejlevnějšího. Udělaný není žádný; u druhého je jen první pohled.

1. **Je to díra, nebo jen vzácné slovo?** Že slovo v knize nestojí, samo nic neznamená: dvě třetiny různých slov knihy stojí jednou. Nahrazený tvar se pozná jako díra: kniha píše jeho sousedy (týž zbytek slova s jinými začátky, týž začátek s jinými zbytky) a jeho ne, ačkoli by podle nich stát měl. Že takový pohled díru vidí, se dá zkusit na věci, kterou známe: `-ar` a `-al` na konci řádku skoro chybí a `-am` tam přebývá.
2. **Stejná dvojice značek musí dělat totéž všude, kde stojí.** K tomu nejsou potřeba žádné počty z textu. Čtyři skupiny stojí v obou prstencích:

```
skupina   1. prstenec                    3. prstenec
v         saiin    v     saly            daro     v     daiin
o d       okees    o d   soefchees       shes     o d   okeeod
sh        rkedam   sh    ofol            tchor    sh    kedar
s y       yty      s y   daiir           aros     s y   chedaiin
```

U `v`, `o d` a `sh` si slova odpovídají křížem. Slovo před značkami v prvním prstenci se podobá slovu za značkami ve třetím: `saiin` a `daiin`, `okees` a `okeeod`, `rkedam` a `kedar`. A slovo za značkami v prvním slovu před značkami ve třetím: `saly` a `daro`, `soefchees` a `shes` (konec `chees` proti `shes`), `ofol` a `tchor`; tahle půlka je volnější. U `s y` ne: tam se podobají slova za značkami (`daiir` a `chedaiin`). U `v` to stránka zná jako [spoj prstenců](remotefox_analyza_kola.md#the-join-of-rings-1-and-3). Viděno okem, nepočítáno. Můj výklad, kdyby to drželo: jeden prstenec píše pravidlo jedním směrem a druhý opačným.

3. **Pravidlo přečtené na jednom místě musí předpovědět druhé.** Na kole (táž skupina ve druhém prstenci, jiná skupina se stejnou značkou) a na listu f66r (slovo sloupce se znaky u něj, řádek vedle). Potvrzené je, až sedí na dvou věcech, které o sobě nevědí.

Čím se to potvrdit nedá: počty toho, co v textu stojí po čem. Ty popisují výstup šifrování.

**`x` v knize: 33krát; ve slovech stojí jako obyčejný znak, skoro vždy před `o` nebo `a`, a každá ruka s ním zachází jinak** (otázka RemoteFox, 12. 10. 2026: „Co to vypovídá o šifře; z nějakého důvodu to tahá `x` extrémně málo.“ `v` podle něj písmeno není; `x` ano, je to extrémně specifický znak, u kterého ruka neujede, a na místech, která prošel, stojí opravdu uprostřed slov.)

| znak | kolikrát | bez něj zbyde slovo knihy | za ním `o` nebo `a` | z toho rukou 1 |
|---|---|---|---|---|
| `x` | 33 | 62 % | 82 % | 0 % |
| `s` | 2 777 | 74 % | 66 % | 35 % |
| `d` | 13 098 | 81 % | 37 % | 23 % |
| `k` | 10 126 | 68 % | 39 % | 21 % |
| `t` | 6 029 | 67 % | 40 % | 25 % |
| `p` | 1 449 | 66 % | 32 % | 20 % |
| `f` | 417 | 61 % | 36 % | 23 % |
| `m` | 1 057 | 52 % | 34 % | 30 % |

- **Ve slově stojí jako obyčejný znak.** Podle přepisu 10krát první, 11krát uvnitř, 8krát poslední a 4krát samo. Když se ze slova vyjme, zbyde slovo knihy u 18 míst z 29, stejně často jako u `f`, `p`, `t` nebo `k`. Znak vkládaný do hotových slov by stál jinde: místa mezi znaky slov vypadají jinak než místa `x` (z 2 000 tahů po 29 takových místech nebyl žádný tak daleko jako `x`).
- **Za ním stojí `o` nebo `a`.** U 17 míst z 21 uvnitř slova (`xor`, `xar`, `xol`), a když `x` slovo končí, začíná `o` nebo `a` další slovo u 6 ze 7 (`shx ar`, `rokaix am`, `oihox arash`). Dohromady 23 z 28, ať přepis mezeru píše, nebo ne. Z ostatních znaků je mu nejblíž `q` (98 %, vždy `o`) a `s` (66 %).
- **Co stojí před ním, nemá obdobu.** Začátek slova 10krát, `l` 4krát, `ch`, `r` a `o` po třech, `sh` dvakrát. Okolím z obou stran se `x` nepodobá žádnému z 18 znaků, se kterými jsem ho srovnala, ani žádné z 98 dvojic sousedních znaků, které kniha píše stokrát a víc. Jen tím, co následuje, se nedá odlišit od `s`.
- **Každá ruka s ním zachází jinak.** Ruka 1 ho nenapsala ani jednou na svých 112 stránkách (čtvrtina znaků knihy), a přepis jí připisuje list s kolem, kde `x` stojí sedmkrát. Ruka 3 ho píše 14krát na 11 ze svých 33 stránek, rozhozeně jako z rozdání (dvojic na jedné stránce 3, rozdání uvnitř ruky dá 3,55). Ruka 4 devětkrát a všechno na růžicích (36 dvojic proti 1,85). Ruka 5 pětkrát a všechno na f66r, z toho třikrát ve sloupci znaků. Ruka 2 pětkrát na dvou stránkách ze 46 (f46r, f55r). Na jednom řádku stojí `x` dvakrát na třech místech, a to plyne už z toho, na kterých stránkách je (stránky samy dají 2,0 takové dvojice).
- **Ve sloupci f66r patří ke slovům `ykeol`, `doly` a `qolsa`** (podle přepisu RemoteFox z papíru). Jsou to právě ta tři slova sloupce z patnácti, ve kterých je `ol`. Viděno až po faktu; tři a tři z patnácti se takhle kryjí v jednom rozdání ze 455.

Co to říká o šifře (dvě čtení, rozhodnuté není žádné):

1. **`x` je řádný znak, který šifra vydává zřídka, a ne všem rukám.** Sedí: ve slovech stojí jako jiné znaky a má své pravidlo (před `o` a `a`); ruka 3 ho píše stálým malým tempem, jednou na necelé čtyři tisíce znaků. Plyne z toho, že řada na kole není seznam znaků, které vycházejí stejně často (`x` v ní má místo v každé ze čtyř kopií jako `d`, a kniha píše `d` 13 098krát), a že ruce nepsaly z jedné tabulky stejně: ruka 1 by při tempu ruky 3 měla `x` jedenáctkrát a nemá ho. Nesedí: růžice, kde je ho na jednom listu devět.
2. **Čtené jako inverze: `x` je strana pravidla, která se nahrazuje, a v knize zůstalo tam, kde se nenahradilo.** Sedí: na pomůcce je běžný a v knize skoro není, stejně jako `v` a 169 až 172; ruka 1 nahradila vždy; u ruky 3 je rozhozený tak, jak by byla občasná opomenutí. Nesedí: růžice (devět na jednom listu opomenutí není) a to, že místa `x` nevypadají jako místa žádného znaku ani dvojice, takže náhradu z nich vyčíst nejde. Zbývá náhrada, která mění i souseda, je delší než dva znaky, nebo vzniká i z něčeho jiného.

Další pohled: růžice (devět `x`, čtyři v popiscích a pět v kruzích; jedno stojí mezi jednotlivými znaky, `s y o d esha x k r` na fRos.62). A sedm míst, kde `x` stojí hned za `l` nebo `r`, tedy za znakem, kterým slova končí (`lxor`, `salxar`, `cholxy`, `opalxy`, `arxor`, `kedarxy`, `oeesysarx`): je před `x` na skenu mezera?

Meze: 33 míst je málo; při prahu 5 % projde ve srovnání okolí jeden znak z osmnácti i náhodou.

Skripty `data/kolo_jako_navod_2026-10-10/hlavni/x_against_other_signs.py` (srovnání s ostatními znaky, výpis `x_against_other_signs_run.txt`) a `x_in_the_book.py` (všech 33 míst s lokusem, výpis `x_in_the_book_run.txt`).

## Deník

Co se který den stalo, jednou dvěma větami. Výsledky a čísla jsou v oddílech výš; odtud se na ně jen odkazuje. Nejnovější nahoře.

- **10. 10. 2026. Čím je psané kolo samo** (relace voynich-f0, šest agentů: tři měření a ke každému oponent). Otázka RemoteFox, čím je šifrovaná šifrovací pomůcka. Slova kola jsou stavěná jako slova knihy, otevřený text to není; jako odstavce rukou 1, 2, 3 a 5 psaná nejsou a od textů ruky 4 (stránky s kruhy) je odlišit nejde; „jako popisky“ platí jen pro střed. Slova, která kniha nemá, stojí u skupin značek (slabé, stojí na čtení `vs`, `yf`, `vo`). Viz [druh textu](#jsou-slova-kola-psana-jako-odstavce-jako-popisky-nebo-jako-texty-stranek-s-kruhy) a [stavba slov](#z-ceho-jsou-slova-ktera-stoji-jen-na-kole-a-kde-na-kole-stoji); na stránce analýzy kola oddíl [Čím je psané kolo samo](remotefox_analyza_kola.md#what-the-written-wheel-itself-is).
- **9. 10. 2026. Co znak `v` znamená** (hlavní relace). Dvě hypotézy RemoteFox: `v` je šipka z kola ven, nebo proměnná jako `?` a `*` v regexu. V analýze kola je k nim kapitola [Sémantické teorie](remotefox_analyza_kola.md#semantic-theories) se dvěma obrázky (čáry ze středu skrz samostatná `v`, výřezy všech čtrnácti `v` se sousedy); měřeno nic. Týž večer: značka `g` vnějšího prstence se čte `m`.
- **9. 10. 2026. Kolo jako dešifrovací pomůcka** (relace voynich-f0). Axiom RemoteFox: kolo je šifrovací stroj, hledá se obsluha. Albertiho *De componendis cifris* přečtené v latině a položené vedle kola; patnáct pokusů, noční hledači s oponenty. Jako postup nepřežil žádný kandidát. Zbylo: hlouček pod `171`, kde se scházejí znaky sloupců f66r i f49v; dvě polohy třetího prstence; první řádek listu začíná jako třetí prstenec a čára od `y` přes střed tam vede; čtvrtiny prvního prstence nesou totéž slovo v jiné podobě. Zápisy jsou zatím jen na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#the-wheel-is-a-decryption-aid-how-to-use-it).
- **8. 10. 2026 odpoledne a večer. Hra s písmenky.** RemoteFox po noci měření: nechtěl rozhodovat, chtěl zkoušet rukou; hledá šifrovací pomůcku a její přepisovací pravidla, ne generátor. Virtuální kolo (`scripts/f57v_virtual_wheel.py`); patnáct dvojic f66r po částech (`x` jen u slov s `ol`, v osmi slovech je znak písmenem slova); sousedé na prstencích po směru hodin jsou silné švy textu, `q-` a `ch-` na kole chybí; prostředek čtvrtiny na devátém místě, `k` a `t` souměrně; paprsky středu psané od středu ven. Oprava čtení: `a` čtvrtého prstence je `y`; dvanácté místo řady není `r` (týž tvar jako „dvojka“ z f49v, E22) a zůstává `r` s otazníkem. Vše na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#letter-play), bez řádků faktů.
- **8. 10. 2026 nad ránem. List f66r proti kolu.** Obrázek listu se čtením a přepis. RemoteFox: `169v` jsou dva znaky, ve třetím prstenci stojí 169 s `v`, 195 na listu je 172, `sh` je jen v prstencích 1 a 3; „najebat všechno do polí a posouvat“. Hledání přes 388 porovnání: sloupec slov jde po čtvrtém prstenci pozpátku (8 z 15; I70). Tři slova jsou znak čtvrtého prstence, střed a znak ze sloupce (`rary`, `fary`, `salf`). Pořadí, paprsky, skupiny a pootočení nedaly nic (I71).
- **8. 10. 2026 v noci. Hypotéza 3: čtení zprava doleva.** Agent: písmena ve slovech pozpátku nejdou a položky proti směru hodinových ručiček šev textu nemají; kontrola se známou odpovědí směr pozná (I69).
- **8. 10. 2026 v noci. Hypotéza 4: dva příklady pravidla.** `o d` `okeeod` a `l o` `lkeeol` jsou jediné dvě skupiny na kole, které slovo za sebou oblékají, a náhoda to není (0,51 %). V knize mají dvojčata kolem středů s vysokým znakem (`okeod` a `lkeol`, `oteeod` a `lkeeol`); jako obecné pravidlo písma rám vidět není (I68). Hypotézu 3 souběžně měří agent.
- **8. 10. 2026 v noci. Hypotéza 1: prstence 1 a 3 jako jeden text.** Na začátku stojí do kříže `saiin ‖ v` nad `v ‖ daiin`; RemoteFox: „to `v` je, že to skočilo seshora, nebo naopak, a spojuje to `saiin` a `daiin`.“ Třetí prstenec má na konci volné místo, takže „nevešel se“ nesedí (I67).
- **7. 10. 2026 večer a noc na 8. 10. Grafické vztahy v kole, znak `v`, slova kola.** S RemoteFox nad obrázky: stejná slova a slova v delších slovech, čtvrtiny a čára na začátku (tři tahy na jedné přímce mimo střed, I62), loukotě a čáry skrz nápisy středu (I63), `v` jako znak, který je jen na kole (I61), slova kola v ostatní knize a `dairal` (I64 až I66). Jeho čtení středu jako přechodového grafu a dvě hypotézy o `v` jsou na stránce analýzy. Bez kontrol a recenze.
- **6. 10. 2026, večer. `okeeod` a `lkeeol` jako ukázka přepisovacího pravidla.** Čtení RemoteFox: dvojice před slovem říká, jak se slovo skládá. Dvě sousední položky třetího prstence mají stejný střed `kee` a okraje ze svých značek. Polovina o začátku slova drží (I38), polovina o konci jen u těch dvou slov. Viz [oddíl](remotefox_analyza_kola.md#two-examples-of-the-rule).
- **6. 10. 2026, večer. Prstence se střídají: text, znaky, text, znaky.** Pozorování RemoteFox. Čtvrtý prstenec nese tutéž zásobu znaků jako řada sedmnácti, přeházenou a s opakováním; na výřezech ze skenu je `l` tentýž znak čtyřikrát a přepis slévá i dělí tvary jinak, než jak vypadají. Viz [oddíl](remotefox_analyza_kola.md#rings-2-and-4-signs).
- **6. 10. 2026, večer. Krok 2 v pomůcce, první lamač, kolo k otáčení.** S krokem 2 má pomůcka šev a pořadí zůstává schované (I40). První lamač vlastní pomůcku nerozlouskl: nepravé kolo vyjde v jeho míře líp než pravé (I41). Přibyla [stránka s kolem k otáčení](tools/f57v_kolo/index.html). Viz [krok 2](#pomucka-s-krokem-2-zacatek-slova-podle-nastaveni) a [lamač](#jde-pomucka-rozlousknout-z-vlastniho-vystupu-prvni-lamac).
- **6. 10. 2026, večer. Pomůcka podle teorie kola na krátkém textu.** Zadání RemoteFox: zašifrovat latinu a italštinu pomůckou, jak je popsaná. Pořadí řeči schová a jde přečíst zpět; šev nedělá (I39). Viz [zápis](#pomucka-podle-teorie-kola-na-kratkem-textu-rychly-pokus).
- **6. 10. 2026, večer. Stránka učesána.** Na přání RemoteFox: co ukázal sken, je v popisu listu f57v; dvě měření nad skupinami značek (I37, I38) jsou mezi pokusy; v teorii zůstaly hypotézy a čtení; tučné úvody v teorii jsou podkapitoly, na které jde odkázat.
- **7. 10. 2026, v noci. Krátké řádky a zbytky popisků.** Řádek o jednom slově znak navíc má jako ostatní (10 z 29; první „1 z 29“ byl artefakt korpusu, opraveno po recenzi). První znak popisku klíčem ke konci slova není; podobnost zbytků pod stejným prvním znakem dávají obyčejná slova taky (I48). Viz [zápis](#kratke-radky-a-zbytky-popisku-dve-mereni-ke-znaku-na-zacatku).
- **7. 10. 2026, po páté ráno. Jedenáctá recenze.** Osm nálezů, jeden vážný: závěr I59 („stopa u ruky 1 sedí na druhém slově, je to šev“) stál na nefér nule a je stažen; po opravě je to u ruky 1 otevřené (stopa přes řádek drží, šev vysvětlí asi polovinu, velikostí odpovídá pravidlu řádku ve čtvrtině slov). I60 zúženo (značky stojí jako krátká slova, těsněji než dlouhá) a opraven počet značek; I58 zúženo.
- **7. 10. 2026, v pět ráno. Odstup značek na kole.** Značky na f57v stojí od sousedů stejně jako slova na kole; osamělé znaky textu s jistými mezerami taky. Odstup značku od krátkého slova neodliší. I60.
- **7. 10. 2026, před pátou ráno. Dosah prvního znaku řádku.** Stopa u ruky 1 z I57 sedí na druhém slově řádku a od čtvrtého slova dál mizí: řetěz přes první slovo, ne nastavení řádku. I59.
- **7. 10. 2026, v půl páté ráno. Desátá recenze a třetí lamač.** Recenze I53 až I57: dvanáct nálezů, žádný vážný; opraveno, že u ruky 1 předchozí slovo začátek řídí (slaběji), že „stránka +3 až +5“ není zisk hádání a u začátků je to hlavně rozdíl rukou, že osamělý znak s jistými mezerami má odstup v rozmezí značek na kole, a že I53 mluví o slovech na arch. U ruky 1 slabá stopa prvního znaku řádku u začátků slov. Třetí lamač najde nastavení stránek jen někdy a čísla jednoho běhu kolísají o desítky bodů (I58).
- **7. 10. 2026, před čtvrtou ráno. Začátek slova podle stavu.** Bod 5: začátek slova plně daný koncem předchozího slova a zbytkem není (69 % proti 94 % u plného pravidla); u ruky 1 konec předchozího slova nepřidá nic. I55. K I50 a I51 doplněny kontroly síly, k I45 doměření znaků s oběma jistými mezerami.
- **7. 10. 2026, ve dvě ráno. Devátá recenze, délka textu, druhý lamač.** Recenze nočních výsledků: čtrnáct nálezů, jeden vážný (I48: „řádek o jednom slově znak navíc nemá“ byla chyba měření, korpus jednoslovným řádkům znak nepřiděluje; staženo). Zúženo I45 (osamělé znaky), I44 (sloupce nad jiné seznamy nevyčnívají), I47 (čtyřikrát, ne desetkrát), I50 až I52. Nově: zkouška obou kol naráz by potřebovala dvakrát až čtyřikrát víc textu (I53); druhý lamač vlastní pomůcku zčásti rozlouskne z návaznosti (I54).
- **7. 10. 2026, v půl druhé ráno. Došetření ruky 1 a hledání dělení.** Cyklus tří u ruky 1 se nepotvrdil (na půlkách stránek +0,1 až +1,6, náhodná číslování až +3,1). Dělení archů se hledáním najít nedá, hledání nenajde ani zasazené kolo; ověřit jde jen dělení řečené předem. I52.
- **7. 10. 2026, po půlnoci. Rozvrh po řádcích.** Číslo řádku v cyklu dvou až sedmi jako stav: u rukou 2 a 3 nic (zasazený cyklus +13,4), u ruky 1 cyklus tří +2,5 až +3,8 tam, kde test sílu nemá. I51. K I50 doplněna kontrola síly proti náhodným dělením zasazeného textu.
- **7. 10. 2026, po půlnoci. Kolo stránky jako dělení stránek.** Devět jednoduchých dělení stránek do skupin místo devatenácti archů: u rukou 2 a 3 žádné nevyčnívá nad šestnáct náhodných dělení, zasazené kolo o čtyřech polohách test vidí (+2,9 až +5,0). Padá slabě; ruka 1 nerozhodnuta. I50.
- **7. 10. 2026, v noci. Zdvojený začátek.** „Kde začátek chybí, zdvojil by“ platí pro `o` a `s` (`o` po `-o` čtyřikrát řidčeji, poměr šancí 0,10), pro `y` jen u ruky 1, pro `d` nestále; šev má i jiná stejně silná vyhýbání (I47). Viz [zápis](#chybi-zacatek-slova-tam-kde-by-zdvojil-znak-pred-sebou).
- **7. 10. 2026, v noci. Začátek řádku proti řádku nad sebou.** Vyhýbání platí i na korpusu a u všech rukou (230 stejných místo 434), ale patří prvnímu znaku řádku jako takovému, ne znaku navíc (I46). Viz [zápis](#vyhyba-se-zacatek-radku-zacatku-radku-nad-sebou-a-ktera-jeho-cast).
- **7. 10. 2026, po půlnoci. Osamělé znaky v textu proti skenům.** Mezery změřené z inkoustu na 68 stránkách: nejistá mezera je stejně úzká jako mezera uvnitř slova a osamělý znak stojí zvlášť z obou stran jen v 9 % případů. Značky jako na kole to nejsou (I45). Viz [zápis](#stoji-osamele-znaky-v-beznem-textu-zvlast-jako-znacky-na-kole).
- **6. 10. 2026, v noci. Kolo jako abeceda nastavení.** Čtení RemoteFox: na kole je omezená sada znaků a je to sada znaků, které v knize stojí na okraji. Test s kontrolou: shoda u 21 druhů z 23, náhodou 0,01 %; výklad otevřený, „plná písmena proti tahům“ vysvětluje totéž (I44). Viz [čtení](#je-sada-znaku-na-kole-taz-jako-sada-znaku-ktere-v-knize-stoji-na-okraji) a [test](#je-sada-znaku-na-kole-taz-jako-sada-znaku-ktere-v-knize-stoji-na-okraji).
- **6. 10. 2026, v noci. Vrstvy teorie jednotlivě a uvnitř archu; šev jako pootočení.** Znak na začátku řádku, místo v řádku a arch jako stav tabulky u rukou 2 a 3 nejsou; tabulku, která se mění s archem i švem naráz, test přes celou ruku nevidí a uvnitř archu jen slabě, takže ta zůstává otevřená (I42). Šev není jedno rozdělení posunuté po kruhu (I43). Viz [vrstvy](#meni-stav-to-co-nasleduje-po-slove-vrstvy-teorie-jednotlive-a-uvnitr-archu) a [šev](#je-sev-pootoceni-kola-jedno-rozdeleni-zacatku-posunute-po-kruhu).
- **6. 10. 2026, pozdě večer. Osmá recenze.** Patnáct nálezů, jeden vážný: I38 nerozliší značku jako nastavení od prvního znaku slova psaného zvlášť a nesou ho čtyři položky ze třinácti. Opraveno šestnáct vět o I37 až I41 a o skenu (společný paprsek platí pro prstence 2 až 4, ne pro první; řada pokryje 55 % znaků textu, se čtvrtým prstencem 65 %). Viz [recenze](docs/pozorovani/recenze_2026-10-06_e.md).
- **6. 10. 2026, večer. Značka před slovem se chová jako konec předchozího slova** (po recenzi zúženo). Slovo za skupinou značek začíná tak, jak v textu začínají slova po slově končícím poslední značkou (13 položek, náhodou do 1 %); bez značek to nevyjde (I38). Viz [zápis](#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri).
- **6. 10. 2026, k večeru. Sken f57v v plném rozlišení a pět hypotéz hlavní relace.** Všechny čtyři prstence začínají na jednom paprsku, slova z růžice míří na hranice čtvrtin a hlavy sedí uprostřed nich. Oprava: na kole se neopakuje obsah, opakuje se index (čtyři tabulky pod jednou řadou). RemoteFox čte střed jako transpozici, ne jako návod k použití. Neměřeno. Viz [sken](remotefox_analyza_kola.md#the-wheel-on-the-scan-and-in-the-transcription) a [hypotézy](remotefox_analyza_kola.md#hypotheses-to-verify).

- **6. 10. 2026, večer. Bucket korpus postaven.** Šestá podoba textu: slovo ze dvou bucketů rozdělené, dvanáct kusů bez jádra přilepených k dalšímu slovu. Prošla kontrolami i zkouškou podoby. Jádro v ní má 19 stejně častých voleb, ne 13: šest desetin poklesu po řezu dělaly kusy bez jádra. Viz [oddíl](docs/pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out) a [dokument](docs/pozorovani/bucket_korpus.md).
- **6. 10. 2026, k večeru. Bity jednotky po podobách textu a návrh bucket korpusu.** Jednotka po posledním rozdělení nese 7,94 bitu, tolik co prostřední slabika; jádro se v ní chová jako 13 stejně častých voleb, začátek jako 4, koncovka jako 5 (rychlý počet, mimo skripty). Návrh RemoteFox: šestá podoba textu, kde je každá jednotka právě jeden bucket. Viz [bity](docs/pozorovani/bucket_korpus.md#how-much-one-unit-carries-by-form-of-the-text) a [bucket korpus](docs/pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out).
- **6. 10. 2026, k večeru. Časté tvary jako stopa po chybě.** Úvaha RemoteFox obrácená: co je v textu moc časté, není důvod proti šifře, ale místo, kde ji pokazili. K hypotéze zapsáno osm pozorování, která už v projektu stála (procento použitých nastavení, počítadlo `e`, málo různých věcí pod značkami kola, značky ze začátku řady, drobné knoflíky archu), výklad „slévání a stav“, jeho věta, že šifra není neefektivní, a tabulka jiných vysvětlení. Oddíl hypotézy se přestěhoval za popis listů a měření. Viz [oddíl](remotefox_analyza_kola.md#why-more-wheels-do-not-suffice-and-what-the-frequent-forms-say).
- **6. 10. 2026, odpoledne. Rešerše literatury a poloha listů v knize.** Listů si všímali od Tiltmana (1967) a D'Imperio (1978) jako „řad podobných klíči“, soustavně s nimi pracoval jen Brumbaugh, a test s kontrolou nikdo nezveřejnil. Z rešerše a z hlaviček přepisu: f57v a f66r jsou dvě vnitřní strany téhož archu, kolo na něm psala ruka 1 a zbytek ruka 5; sloupec na f66r má 34 = 2 × 17 znaků. Viz [poloha](remotefox_analyza_kola.md#folio-opposite-the-wheel-f66r) a [literatura](remotefox_analyza_kola.md#what-the-literature-says-about-the-wheel-and-columns).
- **6. 10. 2026, odpoledne. Teorie kola přestěhována sem a doplněna.** Na přání RemoteFox stojí hypotéza v čele spisu. Přibylo, co k ní dodal: znak na začátku a zdvojení, popisky jako hlavní opora, měřit hlavně na normalizovaném korpusu. Sloupec `p o r y e ɔ` na f49v prověřen řádek po řádku: značka stojí u každého řádku, i před slovem na `q`, a řádky té stránky začínají jako slova uvnitř řádku (na `y`, `d`, `s` 12 % proti mediánu 38 %). Viz [oddíl](remotefox_analyza_kola.md#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it).
- **6. 10. 2026, odpoledne. Co RemoteFox myslí transpozicí.** Ne přehazování slov v řádku, ale úpravu slova: nahrazený kus (`qo-` → `y-`), přidaná koncovka „nebo něco takového“. Noční a dopolední měření (F25, F26, F30) tedy zkoušela jiné čtení středu, než jaké říkal. Zapsáno jako krok 2 v [teorii kola](remotefox_teorie.md); neměřeno.
- **6. 10. 2026, dopoledne. Střed jako „prohoď dvojice“ a skladba řádku.** Lamač tabulkové šifry puštěný na text s vráceným prohozením slov po dvou, po čtyřech a pozpátku nenašel nic (F30). Skladba řádku: koncovka, začátek ani druhý znak slova nejsou v řádku vyvážené, jak by je nechala písmena, ať slova stojí jakkoli; pro tabulku přes celá slova to rozhodnout nejde (F28). Viz [zápis](#je-stred-kola-navod-k-preskladani-slov).
- **6. 10. 2026, ráno. Tabulka otáčená švem.** Položky „značky a slovo“ čtené jako příklady k tabulce se stavem: slovo se čte tabulkou, kterou určí poslední znak slova před ním. Změřeno na celém textu se zasazenou kontrolou: u rukou 2 a 3 nic, u ruky 1 test nerozhodl (I36). Viz [zápis](#otaci-tabulku-posledni-znak-predchoziho-slova-stav-ze-svu).
- **6. 10. 2026, nad ránem. Střed jako návod k přeskládání.** Čtení RemoteFox: postavy, které na sebe ukazují, a řetězce kolem nich znamenají „prohazuj řetězce“. Trasa přes mřížku 4 × 17 a 17 × 4 v proudu slov není (F26). Volné přeházení slov v řádku vyloučit nejde: u ruky 3 se skutečné pořadí vnitřních slov od přeházeného neliší víc, než test rozliší (F25), a stará námitka proti přeházení (E7) stála na švu. Viz [zápis](#je-stred-kola-navod-k-preskladani-slov).
- **6. 10. 2026, v noci. Sázka RemoteFox: kolo je návod, i kdyby nebylo převodník jedna ku jedné.** Hlavní relace si f57v, f49v a f66r poprvé prohlédla na skenech (pásy f57v narovnané, sloupec s číslicemi na f49v, oba sloupce na f66r). Dvě zkoušky na celém textu, obě se zasazenou kontrolou: kolo jako pomůcka se skrytou polohou (F22) a znaky řady jako písmena s výplní kolem, i obráceně (I35). Obojí padlo v podobě, kterou šlo změřit; čtení kola jako návodu k něčemu jinému zůstává otevřené. Viz [Stroje a kola](remotefox_analyza_kola.md#machines-and-wheels).

- **5. 10. 2026, pozdě večer. Spis přestavěn.** Na přání RemoteFox je stránka seřazená podle témat místo podle dnů: stav, popis listů, měření, stažená čtení, kroky, pokusy. Dlouhé zápisy deníku jsou rozpuštěné do oddílů výš.
- **5. 10. 2026, večer. Všechno o kole na jednom místě.** Přání RemoteFox: nemít to rozházené. Čtrnáct zápisů pokusů je přestěhováno z `EXPERIMENTY.md` do oddílu [Pokusy](remotefox_analyza_kola_pokusy.md); tam po nich zůstal seznam s odkazy a odkazy z ostatních dokumentů míří sem.
- **5. 10. 2026, večer. Oprava čtení středu f57v.** Pět čtenářů naslepo odpolední čtení nepotvrdilo (I33). Popis je v oddílu [f57v: kolo](remotefox_analyza_kola.md#second-ring-the-row-of-seventeen), stažené čtení v oddílu [Co se nepotvrdilo](remotefox_analyza_kola.md#what-was-not-confirmed-and-what-we-withdrew).
- **5. 10. 2026, večer. Kolo postavené podle f57v, zkušební běh.** Přesná kopie prstenců a rodina výkladů nad ní; skutečné kolo nedopadlo líp než kontrolní (I32). Viz [Stroje a kola](remotefox_analyza_kola.md#machines-and-wheels).
- **5. 10. 2026, večer. Položky „značky a slovo“ přečtené proti kontrole.** Souřadnice slova to nejsou; vyšly dvě slabší věci (I31). Čtení „značky jsou záznam stavu po slově před nimi“ předáno do stavby kol. Viz [Text vedle značek](remotefox_analyza_kola.md#folios-marks-and-the-text-beside-them).
- **5. 10. 2026, večer. Sloupec na f49v jako rozvrh po řádcích.** Otázka RemoteFox, jestli `p o r y e ɔ` není výchozí nastavení kola. Z přepisu nově: cyklus sloupce běží přes hranice odstavců. Předáno do stavby kol jako volitelný parametr se zkouškou přímo na 26 řádcích f49v. Popis je v oddílu [f49v](remotefox_analyza_kola.md#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it), otázka v [Co dál](TODO.md).
- **5. 10. 2026, odpoledne. Střed f57v a půlky kola.** Domněnka RemoteFox, že střed je návod k použití kola. Jedna čtenářka nad výřezem středu, bez měření: jedna postava otočená čtyřikrát a ruce ukazující dokola (večer staženo). Z přepisu: devátá značka řady je ve dvou čtvrtinách `f` a ve dvou `p`, což opravilo starší větu o jedné čtvrtině.
- **5. 10. 2026, odpoledne, po čtvrté recenzi.** [Recenze](docs/pozorovani/recenze_2026-10-06_b.md) našla chybu ve skriptu k začátku za kresbou (`sh-` počítané jako `s`). Čísla opravena a dva závěry o sloupci na f49v staženy. Viz [Znak navíc na začátku řádku a sloupec na f49v](remotefox_analyza_kola.md#extra-sign-at-the-start-of-a-line-and-the-column-on-f49v).
- **5. 10. 2026.** Dvě opravy po [druhé recenzi](docs/pozorovani/recenze_2026-10-05_b.md) (A25 není nový jev; pravidlo pro znak navíc je spolehlivé jen u `y`, `d`, `s`) a jedna nová věc: za kresbou se začíná znovu (A35). Závěr o sloupci na f49v, který jsme z toho ten den vyvodily, je mezi staženými.
- **4. 10. 2026, pozdě v noci, podruhé.** Námitka RemoteFox: ozdoba se nedělá nahodile u čtvrtiny řádků. Počítáno obráceně (A25): řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů. Druhý den opraveno recenzí.
- **4. 10. 2026, pozdě v noci.** Druhý tip RemoteFox: dva klíče, znak řádku a stránka. Změřeno uvnitř stránky a archu, nepotvrdilo se (A24).
- **4. 10. 2026, v noci.** Tip RemoteFox: písař si na začátku řádku vymyslí náhodný znak a od něj šifruje dál. První půlka drží, druhá ne. Nové pozorování: řádek skoro nezačíná holým `ch`, `sh` nebo `a`.
- **4. 10. 2026, později večer.** Znak navíc není ani „konec slova, které tam není“ (A23).
- **4. 10. 2026, večer.** Test řady jen na oddělených znacích navíc: řada to není (A23). Domněnka „sloupec na f49v je znak řádku psaný zvlášť“ tím zeslábla.
- **4. 10. 2026.** Spis založen. Shromážděno, co bylo rozepsané ve čtyřech dokumentech a deseti zápisech pokusů. Nový úhel: znak navíc na začátku řádku jde oddělit (A21) a staré testy řady ho míchaly s obyčejnými začátky slov. Test T6 ověřen ve skriptu: bral první znak každého řádku.

## Podklady

- **Rozbory:** `docs/pozorovani/rada_znacek.md` (tři místa, srovnání tvarů a pořadí), `docs/pozorovani/f57v_kotouc.md` (úhly, zarovnání prstenců, čtvrtiny), `docs/pozorovani/f57v_nakres_kotoucu.md` (f57v jako nákres kotoučů), `docs/pozorovani/skeny_dluhy.md` (sken f49v v plném rozlišení, číslice, stupnice v kresbách), `docs/pozorovani/cisla.md` (tvary znaků), `docs/pozorovani/znacky_nastaveni.md` a `docs/pozorovani/okraje_skenu.md` (hledání dalších míst), `docs/pozorovani/ocima_kontroly.md` (sloupec na f66r prohlédnutý na skenu, oddíl 2). Z 5. 10.: `docs/pozorovani/f57v_polozky_cteni.md` (položky „značky a slovo“ proti kontrole) a `docs/pozorovani/f57v_kola.md` (kolo jako pomůcka, zkušební běh).
- **Recenze:** [druhá](docs/pozorovani/recenze_2026-10-05_b.md) (znak navíc, A21 a A25), [třetí](docs/pozorovani/recenze_2026-10-06.md) (meze testu kola po řádku, nález 6), [čtvrtá](docs/pozorovani/recenze_2026-10-06_b.md) (začátek za kresbou).
- **Stroje podle f57v:** [F1 až F3, tři pomůcky postavené doslova podle f57v](docs/archiv/hypotezy_agenti/mechanismus.md#f1-to-f3-three-aids-built-literally-after-f57v) s nákresy v `images/stroje/` (například [řetěz postav](images/stroje/f57v_04_retez_postav.svg)), stroje M8 až M11 nad řadou sedmnácti značek tamtéž, testy T5 a T6 tamtéž, a z 5. 10. [přesná kopie kola s rodinou výkladů](docs/pozorovani/f57v_kola.md) (`images/znacky/f57v_kolo.svg`).
- **Znak navíc na začátku řádku:** [Vlastnosti, Řádek a odstavec](PROPERTIES.md#line-and-paragraph), [normalizovaný korpus](docs/pozorovani/normalizovany_korpus.md), zápisy v `EXPERIMENTY.md` ([T6](EXPERIMENTY_do_2026-10-29.md#jdou-zacatky-radku-pod-sebou-po-kruhu-t6), [pevné pořadí](EXPERIMENTY_do_2026-10-29.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi), [dva klíče](EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky), [čím řádek začíná](EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), [za kresbou](EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku)). V `EXPERIMENTY.md` je i [seznam zápisů přestěhovaných sem](EXPERIMENTY_do_2026-10-29.md#kolo-na-f57v-a-sloupce-znacek-na-f49v-a-f66r-prestehovano).
- **Skripty:** `scripts/column_f49v.py`, `scripts/column_f66r.py`, `scripts/column_ring_order.py`, `scripts/margin_key.py`, `scripts/numerals_hunt.py`, `scripts/setting_marks.py`, `scripts/f57v_device.py`, `scripts/f57v_drawing.py`, `scripts/ring_strips.py`, `scripts/glossary_f66r.py`, `scripts/cipher_marks.py`, `scripts/mark_figures.py`, `scripts/f57v_items.py`, `scripts/readers_f57v.py`, `scripts/f57v_wheel.py`, `scripts/f57v_wheels.py`, `scripts/line_initials.py`; testy T5 a T6 jsou v `scripts/todo_mechanism.py`. Ke znaku navíc: `scripts/marks_order.py`, `scripts/marks_page.py`, `scripts/drawing_restart.py`.
- **Data:** `data/f57v_prstence.tsv` (každé slovo a znak čtyř prstenců s úhlem), `data/f57v_polozky.tsv` (skupiny znaků se slovem za nimi), `data/f66r_sloupce.tsv` (polohy slov a znaků na f66r), `data/f57v_wheels.tsv` (výsledky zkušebního běhu kol), `data/readers_f57v/` (zadání a odpovědi čtenářů), `data/corpus/tokens.tsv` (sloupec `letter`: oddělený znak řádku a odstavce). Výpisy běhů jsou uvedené u každého zápisu v oddílu Pokusy.
- **Literatura:** [rešerše k f57v, f49v a f66r](docs/reserse/f57v_literatura.md) (6. 10. 2026): kdo si listů všiml, výklady, číslice na f49v, co se nenašlo. Námět na článek z toho je v [námětech](docs/clanky/NAMETY.md), číslo 21.
- **Skeny:** `data/scans/f57v.jpg`, `data/scans/f49v.jpg`, `data/scans/f49v_full.jpg` (dvojnásobné rozlišení), `data/scans/f66r.jpg`; výřezy v `images/cisla/` a `images/znacky/`.
