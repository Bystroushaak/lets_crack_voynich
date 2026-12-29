# Log

Starý log (vyprávění po nocích a záznamy měření do 13. 10. 2026) je doslova v archivu, rozdělený na kusy v původním pořadí. Nečíst celé, hledat grepem. Kde se liší od `docs/FACTS.md`, platí FAKTA. Nové záznamy se píšou do `CHANGELOG.md` (časovaná odrážka) a sem pod nadpis „Záznamy“ ve tvaru `### 13. 10. 14:05 · název`.

| kus | velikost | od | do |
|---|---|---|---|
| [`log_01.md`](archiv/log_01.md) | 128 kB | Log | Značka na začátku řádku — line_start.py + ad-hoc |
| [`log_02.md`](archiv/log_02.md) | 130 kB | Dobové korpusy — data/period/ (4 agenti) + period_battery.py → pe | Je gallows oddělovač? (RemoteFox: „to H je tam podezřele často“) — sc |
| [`log_03.md`](archiv/log_03.md) | 128 kB | Celé síto na každém skutečném textu (scripts/sieve_scan.py) — „chová | Popisky zodiaku jako číselná řada 1–30 (scripts/zodiac_order.py) |
| [`log_04.md`](archiv/log_04.md) | 93 kB | ČTVRTÁ RECENZE (nad síty písem a testy ke gramatice) a opravy | 4. 10. 23:47 · Indická písma proti znakům rukopisu, očima (docs/pozor |
| [`log_05.md`](archiv/log_05.md) | 115 kB | 5. 10. 2026, noc: popisky, řádek, zbylá vyloučení | 7. 10. 19:13 · Kolo a přepis prstenců na stránce teorie (scripts/theo |
| [`log_06.md`](archiv/log_06.md) | 106 kB | 7. 10. 2026 večer a noc na 8. 10.: grafické vztahy v kole, znak v, s | 9. 10. 16:58 · Pozorování o kole promítnutá do dalších dokumentů (bez  |
| [`log_07.md`](archiv/log_07.md) | 80 kB | 9. 10. 17:02 · Znak dvanáctého místa řady kola jinde v knize: znak 19 | 13. 10. 03:15 · Smoke test rychlého sudoku a start nočního běhu (stat |

## Záznamy

### 13. 10. 13:35 · Sudoku po stavech, noc (`state_sudoku_fast.py`, `data/state_sudoku_fast_ee_*_run.txt`; voynich-fa)
- 250 řádků, 2 M tahů, lavice `e e`; kontrola prošla 7/7 na bity; zisk stavů nad náhodnými +0,06 (latin, oldczech, frm), +0,12 (ofr), +0,13 (mhg); místo ve slově latin +0,15, ofr +0,24; kontroly +0,26 až +1,50
- slovník 0,22–0,52, slova `sssiii`, `iiii`, `uuen`; i jeden klíč dá 3,06–3,29 bitu (čistý jazyk 3,0–3,3) → I113: ne; lavice jako `e e` je alternativa (RemoteFox)

### 13. 10. 13:35 · Nový lamač `scripts/archive/lamac.py` a start první vlny (voynich-fa)
- lavice a rodina `a` jako znaky, políčko 0–3 písmena, cena za popis klíče (MDL) a za políčko lišící se od společného klíče znaku, omezení per stav (různé řetězce, písmeno nejvýš dvěma znakům, vyhozených do čtvrtiny), skóre bity na znak, vyhození stojí entropii písmene bez kontextu
- smoke 30 řádků: bez cen lamač našel klíče pod čistým textem a špatné (14 %, 7 %, 13 %, 26 % políček); s cenami kontrola bity 3,40 proti 3,35, zisk +0,17; kritérium kontroly: bity do 0,25 a zisk ≥ 0,1
- běží: states64 a states144 × ofr, latin, mhg (720 tahů/s na kontrole, x86); position × ofr; checkpointy `data/checkpoints/`, stav `data/lamac_status/`

### 13. 10. 13:41 · Primitivní pravidla z párů značek kola (`wheel_pair_rules.py`; voynich-fa)
- 21 475 slov rukou 2 a 3, 7 022 typů knihy; nula 200 párů z 15 nejčastějších glyfů: průměr 0,186, sd 0,209, medián 0,099
- `d`→`o` 0,498 (20/200), `s`→`y` 0,554 (12/200), `m`→`l` 0,610 (6/200, 105 slov); `o`→`d` 0,200, `l`→`o` 0,284, `a`→`r` 0,006; okna ±6 bez řádu → I114: ne

### 13. 10. 18:42 · Lamač s klíčem po stavech proti třídní nule (`lamac.py`; voynich-fa)
- volná nula: 64 stavů ofr +0,14, latin +0,16, mhg +0,19; 144 stavů +0,20 / +0,14 / +0,19; rozpětí nul 0,01–0,06
- třídní nula: 64 stavů −0,03 / +0,03 / +0,07; 144 stavů +0,06 / +0,06 / +0,05; třída × půlka +0,01 → I115: ne
- stránka (12 stránek): +0,02 / +0,02 / +0,05, kontrola 35–59 % písmen → ne
- kontroly (zasazený klíč po stavech): zisk +0,21–0,33, písmen správně 64 stavů 20–49 %, 144 stavů 18–28 %, místo ve slově 16–18 %, homofony 8–23 % (neprošly)
- volná nula ještě: místo ve slově ofr +0,28, latin +0,33, frm +0,32, oldczech +0,30; klíč jiný v každém stavu ofr +0,16, latin +0,09, mhg +0,19; třídní nuly pro ně ve frontě


### 13. 10. 19:35 · Latinka na řadě: postup šifrování, hypotéza RemoteFox (čtení `seam_table_figure_run.txt`; voynich-73)
- postup: písmeno → místo řady (1 až 17) → položka čtvrtého prstence po natočení → slovo nebo značky prstence 3 nebo 1; klíč na začátku řádku, uvnitř řádku se obchází
- abecedy: latinka se samohláskami 17 (`k`, `q` → `c`, `z` → `s`, bez `h`, `x`, `u` = `v`); do 13 jen čtyři samohlásky a slitá znělost; futhark 16, arabská kostra 15 (počty z hlavy)
- šev, ruce 2 a 3, první znak dalšího slova: po `-o` `l` 3,91, `d` 3,39, `r` 5,60 (460 dvojic); `-l` → `d` 1,17, `-l` → `r` 0,81, `-d` → `r` 0,74; dozadu nejvýš 1,24, tentýž znak 0,23 až 0,78
- `a` po `-s` 4,72, `-r` 3,28, `-d` 2,34, `-e` 0,44, `-y` 0,14: 170 a 171 sedí s háčkem na 12. místě, 172 proti, `169v` ne
- `r` proti `s`: po `-o` 5,60 / 2,34, před `a` 3,28 / 4,72, před `o` 1,24 / 1,16, před `y` 1,19 / 1,27 → šev je nerozliší
- čtvrtý prstenec: `l` 5krát, `y` 3krát, `s` 3krát, 35 položek na 68 míst řady
→ hypotéza zapsána, neměřeno proti náhodě; krok po řadě vysvětlí jen řádek `-o`

### 14. 10. 13:50 · Hrubá síla a teorie `_s6` dopočítané (`lamac_hruba.py`, `lamac_teorie.py`; voynich-fa)
- hrubá síla: 384 564 programů, 111 859 tabulek; prožíháno 3 909 (1 031 jednoduchých, zbytek dvojice s krytím ≥ 40 %; 114 873 vynecháno); nad bez kola 0 z 3 909, nejlepší −0,443; nad nulou medián −0,018, 90. percentil +0,325, nejvyšší +1,067; slovník do 0,07
- nula hrubé síly třikrát: permutace položek (klíč ji vstřebá, zisky ±šum), permutace per otočení (sken otočení dostane 17 náhodných tabulek, nula poráží program o 0,5), nakonec program na kole se zpřeházeným textem položek po obloucích
- teorie `_s6` (6 stránek, 300 000 tahů), kontrola / rukopis bez kola / kolo / přeházené: o2 v3 page latin prošla 4 ze 6 / 3,327 / 4,689 / 4,209; o2 v3 pageline ofr prošla 248 z 248 / 3,270 / 4,137 / 4,620; o2 v3 page ofr ne 5 ze 6 / 3,244 / 4,646 / 4,358; o2 v3 pageline latin ne 127 z 248 / 3,356 / 4,573 / 4,531; o4 v13 page ofr ne / 3,184 / 4,015 / 4,437; o4 v13 page latin ne / 3,288 / 4,221 / 4,347; o4 v1 page ofr ne / 3,213 / 4,472 / 4,557; o4 v1 page latin ne / 3,231 / 4,439 / 4,454; o4 v3 page ofr ne / 3,351 / 4,517 / 4,553
- řada → řada pageline: step0 ofr 520 z 520 / 3,070 / 4,323 / 4,295; step1 ofr 520 z 520 / 3,039 / 4,234 / 4,326; step1 latin 484 z 520 / 3,210 / 4,348 / 4,387; postup (b) pageline: prstenec 13 ofr 101 ze 146 / 3,326 / 4,566 / 4,891; 13 latin 52 ze 150 (ne) / 3,344 / 4,573 / 4,881; 1 ofr 52 ze 154 (ne) / 3,225 / 5,165 / 4,808; 3 ofr 101 ze 148 (ne) / 3,191 / 4,616 / 4,860
- paměť: 12 střípků po 3 GB (každý si stavěl všech 112 000 tabulek) bylo moc; tabulky teď v souboru mimo synchronizovaný strom (676 MB, `VOYNICH_TABLES`), střípek 300 MB

### 14. 10. 01:10 · Rozpočet informace slova, kolové běhy dopočítané (`information_budget.py`; voynich-fa)
- H(slovo) 9,99; H(rám) 5,85; H(jádro) 6,30; H(jádro | rám) 5,07; H(rám | jádro) 4,48
- rám | šev 5,69, | místo 5,74, | šev, místo 5,68, | rám před 5,78; jádro | šev 6,37, | rám, šev, místo 5,54, | jádro před 6,51 → volný obsah 10,75
- jazyky písmeno samo / v textu: latin 4,01 / 3,15, ofr 3,97 / 2,98, italianmed 4,01 / 3,15, mhg 4,12 / 3,19, oldczech 4,25 / 3,34; slabika: 8,61 / 6,49, 8,55 / 6,49, 7,78 / 6,12, 9,30 / 7,70, 8,41 / 6,63; slovo: 12,01 / 11,22, 9,49 / 8,22, 10,30 / 8,88, 10,81 / 10,10, 11,14 / 9,59
- kolo řada → řada, zbylých sedm: naproti krok 0 ofr kontrola 43 z 62 (prošla), rukopis 3,06 / 3,80 / 3,93, +0,13; naproti hledaný ofr 27 z 62 (ne), 3,87 / 3,78, −0,09; posun hledaný ofr 15 z 62 (ne), +0,06; posun hledaný latin 17 z 62 (ne), −0,10; posun krok 0 `s` latin 10 z 62 (ne), −0,02; naproti krok 0 latin 14 z 62 (ne), −0,03; naproti hledaný latin 15 z 62 (ne), +0,07
- žánrové kontroly (`--control-text`): herbář pod modelem latiny bez něj zisk +0,24, receptář pod italianmed +0,33, obě prošly

### 14. 10. 22:45 · Jádro slova jako písmeno nebo slabika (`lamac_jadro.py`; voynich-bf)
- písmeno (kontrola / rukopis zisk nad nulou): ofr +0,266 / +0,012, latin +0,552 / +0,011, mhg +0,619 / +0,026, oldczech +0,303 / +0,048; rozpětí nul 0,006 až 0,011
- slabika: ofr +0,383 / +0,001, latin +0,373 / +0,017, italianmed +0,369 / −0,003, oldczech +0,199 / +0,034, mhg +0,414 / +0,028; rozpětí nul 0,002 až 0,012
- slovník rozluštěného rukopisu 0,03 až 0,16 (kontroly 0,03 až 0,42)
- → závěr: jádro není písmeno ani slabika (I121); zbylých 6 jazyků doběhne

### 14. 10. 00:40 · Lamač jednotek: kontrola zapíná falešná sloučení (`lamac_jednotky.py`; voynich-fa)
- smoke test 40 řádků, 16 kroků po 4 000 tazích: glyfy samy 3,115, s jednotkami 2,580 (čistý text 3,02), zpřeházený text získá 0,298, zisk +0,237; zasazené skupiny zapnuté 1 z 8, písmen správně 16 %
- cesta sem: bity na glyf se dají ošidit sloučením → ∅ (opraveno váhou zahození podle délky), bity na symbol jsou ploché (pravá skupina ušetří 1,2 bitu na 1 800 pozic), teplý start klíče `allowed` odmítal (opraveno: přenesená políčka přímo); zbývá, že sloučení dvou písmen do jednoho symbolu zkrátí výstup a trigram to odmění stejně jako pravou skupinu
- rozhodnutí: neběží; chce míru, která vidí slova (slovník), nebo úplný model glyfů

### 13. 10. 23:35 · Rám a jádro slova, lamač jednotek (`frame_core_counts.py`, `lamac_jednotky.py`; voynich-fa)
- rámy 123 typů (H 5,85), jádra 1 904 (H 6,20, 281 s ≥ 5 výskyty); I(rám; jádro) 2,294 proti 0,973 ± 0,005 → závislé
- stejný rám ve vzdálenosti k: 1: 0,0399 (z +2,1), 2: 0,0426 (+5,3), 3: 0,0400 (+2,3), 4: 0,0383 (+0,7), 5: −0,9, 6: −0,7, 7: 0,0300 (−3,7), 8: 0,0313 (−2,6) → žádná perioda 4
- I(rám; pořadí řádku na stránce) 0,2067 proti 0,1963 ± 0,0033 (z +3,2); mod 17 0,0667 → bez cvaknutí na řádek
- lamač jednotek: kandidáti 40 dvojic + 20 trojic glyfů, vnější žíhání zapíná a vypíná jednotky, vnitřní klíč s teplým startem, bity na glyf, nula glyfy zpřeházené v řádku; kontrola = rozvláčná záměna (prefix-free skupiny 1 až 3 glyfů)

### 13. 10. 22:50 · Kolo řada → řada dopočítané, lamač teorie napsaný a ve frontách (`lamac_kolo.py`, `lamac_teorie.py`; voynich-fa)
- kolo řada → řada per stav, ofr, krok 0: bez kola 3,061, kolo 3,723, přeházené 3,741 (rozpětí 0,176), zisk +0,018; dvanácté místo `s`: 3,061 / 3,588 / 3,805 (0,214), +0,218; kontroly: všechna otočení, zisk +0,543 / +0,398 → kolo čte hůř než žádné kolo: ne
- postup (b) s volným otočením per řádek, ofr: prstenec 3 kontrola 15 ze 153 řádků, prstenec 3 + 1 15 ze 143 → kontrola neprošla; rukopis −0,37 a +0,04 (nic neříká)
- lamač teorie, smoke testy na 3 stránkách a 150 000 tazích: per řádek 4 z 30 otočení (ne); per stránka 2 ze 3, zisk +0,47; stránka + řádek 111 ze 111, +0,20; kusy prstence 3 nad mezerou kola 4 v rukopisu 912 z 2 381 (38 %)
- cesta ke kontrole, která projde: kus patří jedné položce (45 z 210 kusů se vracelo jinam), kontrola píše jen kusy, které se vrátí; mezery přísně; kontrola se stavbou řádků jako rukopis (3 stavy × 1 řádek = 111 kusů nestačí); nepoložená písmena pevným glyfem (29 %), ne šumem; otočení zarovnaná bez klíče z četností symbolů přes společně krytá místa (25 z 30 u pěti stavů), žíhání odtud

### 13. 10. 21:30 · Zbytek rodiny „klíč podle stavu“ a slovo = písmeno (`lamac.py`, `lamac_slovo.py`; voynich-fa)
- místo ve slově s nulou třída × část slova: ofr 2,881 proti 2,865 (−0,02), latin 3,087 proti 3,113 (+0,03), oldczech 2,911 proti 2,936 (+0,02) → I117: ne; dřívější +0,33 byla špatná nula
- klíč jiný v každém stavu (tie0) s třídní nulou, mhg 2,908 proti 2,922 (+0,01) → ne
- stav = stránka: frm 3,095 proti 3,127 (+0,03), oldczech 3,099 proti 3,130 (+0,03) → ne
- slovo = písmeno (nula zpřeházená slova): latin 3,273 proti 3,319 (+0,05), ofr 3,091 proti 3,118 (+0,03); kontrola ofr 79 % písmen, latin 1 % (bity prošly) → ne
- kolo řada → řada s otočením po stavech, kontrola ofr: krok 0 zisk +0,54 nad přeházeným kolem, dvanácté místo `s` +0,40, všechna otočení trefena; rukopis: kolo s otočením 3,72 proti jednomu klíči bez kola 3,06, nuly dopočítávají
- volná otočení per řádek (kontroly 3 až 13 % otočení) odloženy, místo nich pageline (posun stránky + pořadí řádku)

### 13. 10. 20:16 · Tabulka pravidel po úhlu a další třídní nuly (`wheel_table_rules.py`, `lamac.py`; voynich-fa)
- tabulka: směr A (slovo → znaky) rozdíl proti zpřeházené tabulce r3 +0,02, r1 −0,02, r4 −0,04, r31 +0,01, r314 0,00, alt_parity −0,05, alt_class +0,04, alt_quarter −0,03; směr B (běh → položka) r3 +0,09, r1 −0,01, r4 0 (nic zasaženo), r31 −0,07, r314 −0,03, alt_parity −0,07, alt_class −0,02, alt_quarter −0,03 → I116: ne
- klíč jiný v každém stavu (tie0) s třídní nulou, ofr: +0,01 → ne
- další jazyky, 64 stavů, volná nula: enhg +0,17, me +0,13, occitan +0,09, italianmed +0,10, castilian +0,09 (kontrola neprošla) → stejný obrázek jako I115
- místo ve slově: třídní nula ofr dala +0,33, ale míchala tabulku začátku s tabulkou koncovky a podle špatně očíslovaných skupin (test); nová nula třída × část slova běží (ofr, latin, oldczech)
- postup RemoteFox (b): dvojník na kole 4, nad ním prstenec 3: 15 ze 17 znaků řady má dvojníka, 10 až 17 výstupů na natočení; slova knihy z kusů prstence 3 ve 43,5 %, půlky 20 náhodných slov knihy 27 až 74 % (medián 41,5 %) → kusy nejsou zvláštní; lamač `lamac_prstenec3.py` přesto ve frontě (prstenec 3 / 1 / oba × ofr, latin)

### 15. 10. 00:27 · Síto programů kola: nula přes bránu, integrační test se zasazenou šifrou (`lamac_sito.py --plant`; voynich-bf)
- zasazený `k2 below proj_below` jako kniha, 60 náhodných programů + on: 1. ze 44 posouzených, zisk +11 (27/36 proti 16), slova knihy 37,1 % proti 11,2 %; druhý +0 → síto šifru najde
- známý program přes bránu druhů ×0,2: nejnižší poměr přes 5 seedů × 3 klíče ×0,25 → projde, těsně
- stará verze: 8 457 z 29 487 záznamů s nulou bez slov knihy (zdegenerovaný text „ototeo teoteo“, nula „d d d“); žebříček „+39 b.“ artefakt → záznamy v2, 39 střípků zastaveno a přepočítává se
- nula bez verdiktu i ve v2 u 16 z 61 programů vzorku

### 15. 10. 09:18 · Jádro slova jako písmeno nebo slabika, zbylých 11 běhů (`lamac_jadro.py`; voynich-bf)
- písmeno: italianmed 3,848 / nula 3,856 / +0,01 (kontrola +0,69, slovník 0,05); frm 3,549 / 3,578 / +0,03 (+0,21, klíč nevrácen; 0,03); enhg 3,746 / 3,759 / +0,01 (+0,53; 0,14); occitan 3,706 / 3,738 / +0,03 (+0,50; 0,11); me 3,926 / 3,931 / +0,01 (+0,66; 0,12); castilian 3,765 / 3,795 / +0,03 (+0,41, klíč nevrácen; 0,07)
- slabika: frm 3,585 / 3,576 / −0,01 (+0,39; 0,03); occitan 3,710 / 3,733 / +0,02 (+0,33; 0,11); castilian 3,786 / 3,790 / +0,00 (+0,42, klíč nevrácen; 0,09); me 3,905 / 3,931 / +0,03 (+0,36, klíč nevrácen; 0,11); enhg 3,717 / 3,751 / +0,03 (+0,41, klíč nevrácen; 0,16)
- rozpětí nul 0,003 až 0,018; práh 0,10 → I121: ne (15 běhů s prošlou kontrolou), slabé (5 bez vráceného klíče); tabulka 20 z 20 hotová

### 15. 10. 12:50 · Síto programů kola, první seznam celý (`lamac_sito.py`, `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/lamac_sito_summary_run.txt`; voynich-bf)
- řezy 2/3; 2/3 + 1/2; 2/3 + 3/4: s mírami 58 911 / 70 772 / 70 546, zdegenerovaných 52 948 / 41 041 / 41 313, nula bez verdiktu 28 504 / 27 120 / 25 779
- nad nulou 9 146 z 30 407 / 14 181 z 43 652 / 13 763 z 44 767; nejlepší zisk +7 / +9 / +9 měr (7/36 proti 0; 11/36 proti 2; 11/36 proti 2); zasazená šifra 27/36, rukopis 36/36
- slova knihy nejvýš +26,1 / +32,3 / +28,4 b. nad nulou; vedou opisy celé položky (`whole`) a průmětu
- → I122: ne pro první seznam; druhý seznam (opisy 1 až 3 znaků, slepení, 631 256 tabulek) neměřen

### 15. 10. 14:20 · Kontrola lamače kola (`lamac_teorie.py`, `lamac_kolo.py`; voynich-bf)
- díra v kvótě zahazování: 26 z 23 výstupních znaků smělo pryč; kontrola od ~1 000. tahu prázdný text, 3,833 bitu u všech seedů i strojů; rukopis 11 až 14 z 18 znaků zahozeno → opraveno, čtvrtina z výstupních znaků v textu (commit 71548582)
- po opravě, kontrola `o2_v1_page_s6_ofr`, 75 000 tahů: zahazování jak je 3,825 (2/17 písmen), vypnuté 3,993 (0/17), 2× 4,256 (1/17), 4× 3,952 (0/17); seed 1 3,721 (2/17); 300 000 tahů 3,792 (2/17); zasazený klíč ve stejném skóre 3,129
- → hledání, ne cena: I120 a teorie ⚠ do přepočtu; jádra a síto neovlivněny

### 15. 10. 16:35 · Stroj podle teorie po kusech, opravený lamač (`lamac_teorie.py`; voynich-bf)
- kontrola (kolo / nula / zisk, klíč zpět): v1_page ofr 3,01 / 3,40 / +0,39, 13 ze 17; v13_page ofr 3,03 / 3,48 / +0,46, 6 z 6 otočení; v13_pageline ofr 3,03 / 3,53 / +0,50, 248 z 248; v13_page latin 3,27 / 3,69 / +0,42, 6 z 6 → všechny prošly
- rukopis (bez kola / kolo / nula / zisk, rozpětí nul): 3,19 / 3,35 / 3,35 / −0,01 (0,10); 3,23 / 3,25 / 3,28 / +0,02 (0,05); 3,28 / 3,30 / 3,35 / +0,05 (0,01); 3,36 / 3,42 / 3,43 / +0,01 (0,10)
- → I123: tři ne, pageline nerozhodnuto; kolo všude čte hůř než jeden klíč bez kola

### 15. 10. 19:25 · Síto programů kola, první seznam dopočítán (`lamac_sito.py`, `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/lamac_sito_summary_run.txt`; voynich-bf)
- každý program jednou; s mírami 58 866 / 70 774 / 70 575, zdegenerovaných 52 993 / 41 032 / 41 284, nula bez verdiktu 27 013 / 25 093 / 25 014
- nad nulou 9 499 z 31 853 / 14 511 z 45 681 / 14 026 z 45 561; nejlepší zisk +8 / +9 / +9 měr (10/36 proti 2; 11/36 proti 2; 11/36 proti 2)
- slova knihy nejvýš +26,1 / +32,3 / +28,4 b.; → I122 ✖, druhý seznam běží

### 15. 10. 21:20 · `o2_v13_pageline_s6_ofr` s 12 seedy (`lamac_teorie.py`; voynich-bf)
- rukopis: stavy 3,30 / nula 3,33 / zisk +0,04, rozpětí nul 0,02 (4 seedy: +0,05 / 0,01) → ne; I123 = čtyři ne

### 16. 10. 02:39 · Reverzní solver, brána (`reverzni_solver.py`, `data/results/2026-10-16_reverzni_solver/reverzni_solver_run.txt`; voynich-bf)
- 25 receptů × rukopis / nula slov / nula prstenců: řádků s ≥ 1 čtením nejvýš 1,7 % / 1,4 % / 4,1 % (`k3 prev above proj_below`), ostatní 0 až 1,4 %; medián čtení 0 všude; slov vysvětlených nejvýš 78,1 %
- kontrola: zasazený text s pevným otočením řádku, 67 z 67 řádků drží otočení u tří receptů; zúžení jen u řídkého (medián 2, jediné čtení 22 z 67)
- → I125 ✖: pro jeden recept a jedno otočení na řádek vazba nemá zuby

### 16. 10. 03:23 · Stroj podle teorie, osm dalších jazyků (`lamac_teorie.py`, přehled po kusech; voynich-bf)
- 16 běhů `o2_v13_page` / `pageline` × mhg, oldczech, frm, enhg, me, castilian, occitan, italianmed; 8 fází × 4 seedy, frm `page` 12 seedů
- kontrola (zisk): page 0,59 / 0,45 / 0,62 / 0,62 / 0,42 / 0,32 / 0,42 / 0,16 (castilian, enhg, frm, italianmed, me, mhg, occitan, oldczech); pageline 0,62 / 0,41 / 0,54 / 0,67 / 0,41 / 0,41 / 0,41 / 0,20; otočení 6 z 6 a 248 z 248; me neprošla (stavy 3,36 > 3,08 + 0,25)
- rukopis (zisk, rozpětí): page −0,01 (0,06) / +0,04 (0,08) / +0,06 (0,03) / +0,05 (0,02) / +0,06 (0,09) / +0,01 (0,08) / −0,00 (0,03) / +0,00 (0,03); pageline +0,01 (0,05) / +0,02 (0,05) / +0,05 (0,02) / −0,00 (0,06) / +0,00 (0,08) / +0,01 (0,05) / −0,02 (0,03) / −0,00 (0,07)
- bez kola 3,03 až 3,40, kolo 3,23 až 3,54: kolo všude hůř
- → I123: 12 ne, nerozhodnuto page frm a page italianmed (pod 0,10), me slabé

### 16. 10. 03:34 · Reverzní solver, žebřík (`reverzni_solver.py --ladder`, `data/results/2026-10-16_reverzni_solver_ladder/reverzni_solver_ladder_run.txt`; voynich-bf)
- řádků s čtením / medián otočení, rukopis / nula slov / nula prstenců: stupeň 2: 21,6 % / 0 · 17,9 % / 0 · 12,5 % / 0; 3a strop: 67,4 % / 13 · 66,9 % / 4 · 47,3 % / 0; 3a žíhané: 63,8 % / 3 · 64,6 % / 1 · 42,4 % / 0; 3b: 100 % / 13 · 100 % / 17 · 100 % / 6; stupeň 4 slovník: 96,7 % tokenů, 91,8 % různých slov
- kontrola: stupeň 2 pár drží 66/66, ale medián 17 otočení; 3a tabulka drží 67/67, medián 1, žíhač 52/67; 3b pár drží, žíhač 15/67, nuly 100 %
- → I126 ✖; slabé: 13 proti 4 otočení na stropu 3a bez nuly pro podobnost slov v řádku

### 16. 10. 03:41 · I126 staženo k přeměření (voynich-bf)
- nepostavitelná slova 165 různých / 858 tokenů, všechna s `ckh`/`cph`; prstence f57v 0 výskytů; po kánonu (`ckh` → `e k e`, `cph` → `e p e`) 0 nepostavitelných
- řádků s takovým slovem 708 z 2 328 (30,4 %) → bez čtení na všech stupních
- → žebřík znovu s kánonem (pořadí `ete`/`eet`/`tee` jako parametr); u síta prověřit totéž na straně rukopisu

### 16. 10. 03:56 · Síto, lavicové šibenice a reference brány (`sito_lavice_check.py`, `data/results/2026-10-16_sito/2026-10-16_sito_lavice_check/sito_lavice_check_run.txt`; voynich-bf)
- `ckh`/`cph`: 918 slov z 27 485 (3,3 %), 758 z 2 478 řádků; v druzích začátků/koncovek/rámů 0, v jádrech 81 z 907
- `k2 below proj_below`, seed 7, proti rozsahům rukopisu: řez 23 / 23+12 / 23+34 = 4 / 3 / 3 měr (nula 4 / 5 / 4), po rozvinutí ete/eet/tee nejvýš +1
- `--plant` měří proti třetinám zasazeného textu, ne proti rukopisu: odtud 23 až 27/36
- šifra nesloučená (`t` 15×, `f` 9×, `sh` 7× na kole): slova knihy +5 bodů po sloučení u programu i nuly, měry beze změny
- → strop brány lavicemi ne; věta o 27/36 proti 36/36 opravena v FAKTA

### 16. 10. 04:12 · Reverzní solver, brána žebříku s kánonem (`reverzni_solver.py --ladder --bench ete|eet|tee --rungs 1,2,ceiling,4`, `data/results/2026-10-16_reverzni_solver_ladder/reverzni_solver_ladder_run.txt`; voynich-bf)
- `ckh`/`cph` → `e k e` / `e p e` (a `eet`, `tee`) v rukopisu, nulách, zasazených textech i kouscích kola; nepostavitelných slov 0, strop slovníku 100 % slov i různých slov
- řez 2/3, řádků s čtením / medián otočení, rukopis · nula slov · nula prstenců: 1) 17,3 % / 0 · 14,9 % / 0 · 17,3 % / 0; 2) 29,7 % / 0 · 24,9 % / 0 · 17,5 % / 0; strop 3a 96,5 % / 17 · 96,4 % / 17 · 68,4 % (eet 68,3, tee 67,5) / 1; 4) 100 % / 17 všude
- kontrola: zasazené otočení 67/67 (stupeň 1, tři recepty), pár 66/66 (stupeň 2), zasazené texty 100 % (stupeň 4); běh 388 / 411 / 323 s
- medián 13 proti 4 z 03:34 byl artefakt 708 mrtvých řádků
- → brána prošla; do fronty 3 řezy × `ete`/`eet`/`tee` × žíhané 3a/3b s mnoha seedy, seznamy v1 a v2; I126 ⚠ do jejich doběhnutí

### 16. 10. 04:21 · Stroj podle teorie, italianmed `page` s 12 seedy (`lamac_teorie.py`, přehled po kusech; voynich-bf)
- 32 kusů navíc (stavy + 3 nuly, seedy 4 až 11) spojeno se 32 kusy seedů 0 až 3 ze `zpracovano/`; z fáze nejlepší seed
- rukopis: stavy 3,464 / nuly 3,464, 3,466, 3,477 (průměr 3,469) / zisk +0,00, rozpětí 0,013; jeden klíč bez kola 3,38
- kontrola (seedy 0 až 3): stavy 3,14 / nula 3,76 / +0,62, otočení 6 z 6, prošla
- → I123: italianmed `page` ne (dřív nerozhodnuto +0,05 při 0,02 ze 4 seedů); nerozhodnuté zůstává jen `page` frm

### 16. 10. 10:24 · Reverzní solver, žebřík 3a z poolu (`lamac_solver.py`, 144 střípků; voynich-bf)
- 3 řezy × `ete`/`eet`/`tee` × v1/v2 × seedy 0 až 7, žíhaná tabulka ≤ 10 receptů, rukopis + nula slov + nula prstenců + zasazená šifra v každém
- řádků s čtením / medián otočení, rukopis · nula slov · nula prstenců: 2/3 v1 90,9–94,6 % / 11–15 · 88,8–94,3 % / 11–15 · 48,5–63,3 % / 0–1; 2/3 v2 100 % / 17 všude; 2/3+1/2 v1 98,2–100 % / 36–132 · 97,0–100 % / 35–118 · 99,5–99,9 % / 21–68; 2/3+1/2 v2 100 % / 267–289 · 240–289 · 252–289; 2/3+3/4 v1 92,0–95,0 % / 187–244 · 90,9–94,8 % / 183–254 · 52,0–64,9 % / 1–17; 2/3+3/4 v2 100 % / 289 · 289 · 272–289
- zasazená šifra drží 144 ze 144; odděleno 1 ze 144: `c23-12 eet v1 s6` (rukopis 100 % / 94, nula slov 96,9 % / 35, nula prstenců 99,7 % / 21; ostatní seedy nula slov 68–118, rukopis 70–123)
- → I126 ✖; rozsekatelnost jako míra odložena, assembly jen s dopřednou mírou

### 16. 10. 10:24 · Homofonní síto (`lamac_sito.py --homophones`, 180 střípků; voynich-bf)
- 29 298 programů v1 nad nulou, řez 2/3, ofr; H2/H3 × `cycle`/`prev`/`pos`, každá varianta celá
- nejlepší zisk měr (míry proti nule): H2 cycle +8 (9/1), H2 prev +7 (9/2), H2 pos +8 (10/2), H3 cycle +7 (7/0), H3 prev +7 (10/3), H3 pos +7 (11/4)
- slova knihy nad nulou: +16,8 / +17,1 / +16,4 / +17,8 / +17,8 / +21,6 b.; nad nulou 5 690 až 6 896 z 18 612 až 20 262 posouzených; nula bez verdiktu 5 773 až 6 324
- bez homofonů, týž řez: +8 měr (10/2), +26,1 b.; v1 přes řezy +9 / +32,3 b., v2 (70 %) +10 / +38,3 b.
- → I124 ✖: žádná varianta nepřevýší síto bez homofonů

### 16. 10. 16:32 · Síto v2, kontrola síta, síto se stavem, Stateful Wheel na f66r (`lamac_sito.py`, `sito_check.py`, `sito_stateful.py`, `f66r_stateful_wheel.py`; voynich-95)
- síto v2, řez 2/3, 631 256 programů (m2): s mírami 365 438, zdegenerovaných 265 818, nula bez verdiktu 160 263, nad nulou 70 512 z 205 175; nejlepší +10 měr (13/3, `k2 below facing half1 + prev below last2`), slova knihy +38,3 b. (47,9 / 9,6 %); v1 +9 / +32,3 b.; dva řezy v2 nepočítány → I122 ✖
- kontrola síta (m3, abeceda kola): neviděný text P první z 201, 29/36 proti nule 21, o 7 před druhým; zamíchaná reference P třetí; rukopis: liché v rozsazích sudých 36/36, P 5/36 při nule 9, nejlepší z 200 8/36, zisk ≤ +3 → I127 ✔; I122 a I124 = ne pro rodinu písmeno = položka, ne pro kolo
- síto se stavem: zasazená `k2 below whole | char+17` 27/36, nula 27/36, pravidlo 126. ze 145, program 1. ze 117; proti rukopisu 30 kombinací 1–6/36; střípek 15 konfigurací, nejlepší 10/36 při nule 5 (`quarter/word`, `end_rev`); rukopis 35/36 → I128 ⚠ (36 měr otáčení nevidí; kód zatím mimo main)
- Stateful Wheel: 370 678 programů × 77 / 145 pravidel × 68 startů; Rosetta kontrola našla zasazenou konfiguraci, vzorek každý 2000. program 0 zásahů na rukopisu i nulách; Parallel Line kontrola prošla, vzorek 0 / 0; Page Key soudce zasazený klíč nenajde (5,95 proti 3,06 bitu) → I129 ⚠; plný běh Rosetty běží
- → stav nutný; bez stavu vyloučeno ve 36 měrách; další soudce = otisky mechanismu (šev, drift po řádku, dvě složky stavu)

### 17. 10. 06:41 · Nápis latinkou na f66r, čtení písmeno po písmenu (`kostra_inscription_variants.py`, `kostra_inscription_report.py --variants`)
- čtení RemoteFoxe: `[uacdj][ea][nu]`, `m[uv][os]`, `[gca][lI][ea][fp]`; main 1 920 čtení → 41 vzorů; abbr (nula = 1 až 3 neznámá písmena) 2 880 → 123
- main words / main merged / abbr words / abbr merged: 2 950 272 konfigurací každý, nemožné 125 796 / 148 668 / 125 796 / 148 668, otevřené 0, skládající 0
- celkem 11 801 088, nemožné 548 928, skládající 0; kontroly 55 916 / 0 minuto / 3 988 bez zasazení; kontrolní úloha 39/39
- dobové texty (12 jazyků): slovo 1 a 2 skoro všude, slovo 3 třídí (`clef` 12× střední francouzština)
- → I131 ✔; na řadě substituční tabulka z prstenců 1 a 3 (`kostra_p4s`)

### 17. 10. 16:14 · Rosetta, plný běh Stateful Wheel na f66r (`f66r_rosetta_summary.py`, `f66r_rosetta_summary_run.txt`)
- kusy: kruh 2 625/625, kruh 4 90/90, nedokončené 0; programy kruh 2 205 926 (jeden kus bez počtu), kruh 4 164 422
- na cíl (`ykeeschem`, `ykeischem`): rukopis 1 940 870 008 konfigurací slitě, 3 654 885 080 po slovech, skládajících 0
- celkem slitě / po slovech: rukopis 0 z 3 881 740 016 / 7 309 770 160, zamíchaná kola 0 z 11 645 220 048 / 21 929 310 480, náhodné cíle 0 z 9 704 350 040 / 18 274 425 400
- kontrola: kusy ji nenesou; zasazená konfigurace nalezena v běhu `plant` (`f66r_stateful_wheel_run.txt`)
- → I129 Rosetta ne (jedno čtení latinky, jedna cesta, klíč písmeno → položka, řez 2/3)

### 18. 10. 18:52 · Tichá písmena, spojené zařízení patra 2, co patro 2 nechá stát (`kostra_alphabet.py --silent`, `silent_vowels_calibration.py`, `kostra_p2v2_join.py`, `kostra_p3v2/estimate_cost.py`)
- tichá sada samohlásek: kontrola patra 3 (`k2c23copy4wholernearest` g2-4 B, latina, vword e0) 12 ze 13 švů, písmen správně 31 až 57 %, neprošlo `seamrevov80`; bez sady 0 ze 4, 2 až 13 %
- kalibrace (latina drženě stranou, 4 000 písmen, 100 zamíchání): odstup trigram +1,24 / +1,16 / +0,96 / +0,69 / +0,29 při p 0 / 0,1 / 0,3 / 0,6 / 1, bigramy +0,99 / +0,95 / +0,85 / +0,72 / +0,59; se sadou při p 1 +0,38 / +0,30
- spojené zařízení `k4c23copy3proj_abovernearest` g2-4 B: 336 kusů, 6 032 konfigurací; bez kroku 0 p 0,60, odstup −0,081; kontroly 13/13, odstup ≥ 1,537; pokrytí 7 až 9 %
- patro 2 nearest: 358 ze 370 shardů hotových, stojí 0; next / over4 po patře 1: 124 991 stojí (8 487 blízko) v 575 z 1 090, patro 3 nad nimi ~35 804 jádro-h na sadu
- → I132 ✔, I133 ✔, I134 ⚠; patro 3 nearest prázdné, napřed patro 2 nad next / over4 („blízko“)

### 19. 10. 13:51 · Pokrytí rukopisu v patře 2 kostry, míra v2 (`kostra_p2v2_coverage.py`, `kostra_p2v2_coverage_run.txt`)
- 797 zařízení: bez měřitelné větve 626, nejlepší pokrytí pod 0,05 62, 0,05 až 0,15 63, 0,15 až 0,30 31, 0,30 až 0,50 15, 0,50 a víc 0; nejvýš 0,479
- 24 spojených zařízení (2 465 kusů, 44 192 konfigurací): pokrytí 0,008 až 0,477 (2 / 14 / 6 / 2 v pásmech výše); kontroly 123 ze 123, všechny s pokrytím 1,000
- míra dává nerozsekanému slovu pevnou pokutu, p a odstup tedy měří šum; kontrola to nevidí, zasazený text šifruje samo zařízení
- → I133 ⚠, I134 ⚠ neměřitelné, N19; patro 2 a 3 mírou v2 zastavené do dopředné brány (`kostra_gate.py`)

### 19. 10. 14:56 · Dopředná brána kostry (`kostra_gate.py`, `kostra_gate_summary.py`, `kostra_gate_run.txt`, `kostra_gate_summary_run.txt`)
- 1 536 běhů = 384 zařízení × podoba A, B × sloučení `p`/`f`, `r`/`s` ano/ne; otočení po slově, bez švu, skupina 2 až 4, `q` sejmuté; 32 částí, strop rukopisu 36/36 v každé
- IN 0, OUT 1 536: bez zasazení 280 (nemá dost píšících položek pro 20 písmen); pokrytí pod prahem 1 202 (nenapíše 16,2 až 100,0 % slov); tvar pod polovinou 54 (pokrytí 0,760 až 0,969, tvar 4 až 9/36, nuly 2 až 10), všech 54 `proj_above`/`proj_below` řez 3/4, z nich 26 s pokrytím ≥ 0,90
- pokrytí `one`, všechny běhy: < 0,05 560, < 0,15 426, < 0,30 226, < 0,50 256, < 0,70 8, < 0,90 34, ≥ 0,90 26
- nejlepší tvar 20/36 (`k4c34copy3last2` B sloučeno, nuly 11 a 12, pokrytí 0,135); tvar ≥ 18 8 běhů, pokrytí ≤ 0,174; nad oběma nulami 478 z 1 256 se zasazením
- `any` nad prahem u 6 běhů pokrytím OUT (`proj_below` řez 3/4, tvar 7 až 11)
- → I135 ✔; kostra uzavřená, patra 1 až 3 nemají co měřit, I133 a I134 neměřitelné (pokrytí ≤ 0,479)

### 19. 10. 15:18 · Slotový stroj s obsahem (`wheel_assembly.py`, `wheel_assembly_summary.py`, `wheel_assembly_run.txt`, `wheel_assembly_summary_run.txt`; Claude)
- stroj: 13 (kolo 1) a 16 (kolo 2) parametrů; sady z tréninkové půlky B (sudé stránky), rozsahy `even`/`q0`/`q2`, strop liché stránky 34/36; 24 měr řídí, 12 odložených
- rukopis, 24 seedů × 600 tahů: kolo 1 všech měr 10 až 16 (medián 14), kolo 2 12 až 20 (medián 15,5), nejlepší 16/24 + 4/12, pokrytí 0,952
- nula (zamíchané glyfy ve slovech), 8 seedů × 400: 12 až 17 (medián 13,5) a 10 až 17 (medián 14)
- kontrola zasazeným strojem, 8 seedů × 400: prošla 4 z 8 a 5 z 8 (≥ 30/36), medián 28,5 a 32, parametrů shodných medián 8/13 a 10/16
- blokátory kola 2 (z 24 seedů): čtyři nejčastější jádra 24, předpona × koncovka 24, návrat ob jedno 22, poslední znak jako prediktor 20, shluky 20, mimo vzorec 20, hlava slovníku 19, hapaxy 17
- → I136 ✔ ne; rodina `docs/distributed/rodiny/stroj_slotovy.md`

### 19. 10. 21:10 · Části slov z položek kola (`wheel_part_gate.py`, `wheel_part_gate_run.txt`; Claude)
- rukopis A 11 630 tokenů, B 25 884; tři části neprázdné 0,218 / 0,281; jader 628 / 840 typů, začátků 6, koncovek 15
- pokrytí slov celým kolem, přesně / kanon / dvojice: A 0,334 / 0,336 / 0,485, nula 0,359 / 0,365 / 0,523; B 0,363 / 0,363 / 0,433, nula 0,402 / 0,406 / 0,477 (100 losů, z −0,5 až −1,0)
- přihrádky (kolo, kanon): začátky typ/tok 0,667 / 0,812 A, 0,673 B; jádra 0,032 / 0,431 A, 0,026 / 0,601 B (nula tok 0,448 / 0,615); koncovky 0,333 / 0,512 A, 0,527 B; dvojicí koncovky 0,600 / 0,880 A, 0,689 B
- chybějící jádra: `kee` 1 206 A / 951 B, `eeo`, `eee`, `pee`, `ke`, `eekee`, `ai`
- prstenec 3: A 0,277 proti 0,151 (z 2,2), dvojicí 0,345 proti 0,164 (z 2,8); B z 1,6 až 1,7; ostatní prstence na nule
- kontrola: zasazený stroj 1,000 (jedna položka i dvojice), s 5 % šumu 0,910 / 0,894 / 0,857
- → I137 ✔ ne; položka jako text části neprojde, jen jako výběr

### 19. 10. 21:21 · Co nese stopa prstence 3 (`wheel_ring3_parts.py`, `wheel_ring3_parts_run.txt`; Claude)
- opatrný přepis, kanon: A 0,277, nula 1 0,161 ± 0,062 (z 1,9), nula 2 0,090 ± 0,042 (z 4,5); B 0,264, z 1,4 / 2,5; dvojicí A z 2,5 / 5,9, B 1,4 / 2,7
- příspěvky A / B: `ain` (položka 27 `aiin`) +0,062 / +0,059, `y` (14) +0,044 / +0,020, `l` (7) +0,023 / +0,064, `o` (4, 8) +0,028 / +0,042, `d` (5) +0,040 / +0,011, `s` (13), `ch` (22 `sh`), `k` (16) +0,009 až +0,020; dvojicí `ol` (8 + 7) +0,065 / +0,015; 90 % v 6 až 8 částech
- vyřazení položky: `aiin` z 0,1 / −0,1, `l` B −0,2, `d` A 0,2; dlouhá slova ≤ 0,002
- pět podob × půlky: nula 1 A z 1,8 až 2,6, B 1,2 až 1,4, ruka 2 1,4 až 1,5, ruka 3 1,2 až 1,3; nula 2 A 4,5 až 7,2, B 2,5 až 4,2; půlky se liší ≤ 0,1
- ostatní prstence proti nule 2: 1 z 0,7 až 1,7, 4 z 1,2 až 2,2; syrově prstenec 4 0,290 / 0,348 nad prstencem 3
- kontrola (zasazené nejčastější části): nad nulou 1 A z 2,2 až 2,9, B 4,0 až 6,5; nad nulou 2 5,7 až 11,8
- šev: A 0,263 informace při 0,477 dvojic, z −1,3; B 0,549 při 0,411, z 0,6; `edy`/`eedy`/`ey` → `qo` nepokryté
- předpověď: položky a půlky sedí, „padne pod nulou 2“ ne
- → I138 ⚠ zčásti; skutečné, ale jen nejčastější krátké části, se švem ne

### 19. 10. 22:58 · Přepočet I133, I135, I137, I138 ve čtení lavic (kostra_canon_sh, wheel_part_gate, wheel_ring3_parts)
- čtení: staré `sh` jako glyf (kostra) nebo sloučené do `ch` (části slov), lavice jedním pořadím; nové `sh` = `e` + `s`/`r`/`d` + `e`, pořadí lavice otevřené (`--sh bench --bench-order open`, kód 7ca300ab)
- I133, 10 nejlepších zařízení: 0,331 až 0,468 → 0,362 až 0,501; zamíchané kolo (5 nul) u 9 z 10 přesně totéž, výjimka `k4c23copy3first1rnearest` A +0,065
- I133, `k2c34copy4wholernearest` A: slova se `sh` (1 252, 0,108 slov) rozsekaná 0 → 389 (0,311; nula 0,311); slova délky 2 0,651 → 0,868, na nule totéž
- I135, vzorek 20 běhů (skupina 2 až 4): IN 0 z 20 ve starém i novém čtení, pokrytí +0 až +0,033 (nejvýš 0,501 při prahu 0,675)
- I137 kanon: A 0,303 / 0,305 / 0,387, nula 0,345 / 0,355 / 0,490; B 0,353 / 0,358 / 0,399, nula 0,396 / 0,405 / 0,468; holé `ch` kolo nekryje; kontrola 1,000, s 5 % šumu 0,828 až 0,902 (staré čtení 0,857 až 0,910)
- I138 kanon: `sh` 22 dává `see` +0,009 / +0,002 a `eed` +0,000 / +0,003 místo `ch`; nula 1 A z 1,4 až 2,0, B 1,2 až 1,4; nula 2 A 3,9 až 5,8, B 2,4 až 3,9; kontrola A z 2,2 až 3,0, B 4,5 až 6,0; šev beze změny
- → verdikty drží: pokrytí kostry dělá tvar kostry, ne kolo (I133 ⚠, I135 ⚠ pro tyto tvary), části slov z položek ne nad nulou (I137 ✔), stopa prstence 3 zčásti a o něco slabší (I138 ⚠)

### 19. 10. 23:14 · Stažení I133 až I138 (dokumenty, nic se neměřilo; RemoteFox ukončil větev bran a testů tvaru)
- FAKTA: řádky I133 až I138 z oddílu I do N (N20 až N25); EXPERIMENTY: poznámka o stažení nad každým zápisem, těla a kotvy beze změny
- důvod: testy chtěly část slova jako jednu položku kola, sousední dvojici nebo pevné skupiny kusů, nebo četly rukopis jedním čtením na knihu; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže jejich „ne“ je vlastnost testu, ne kola; I136 jen čtení na knihu a pevné sady
- → kostra: ne zůstává jen pro slovo jako jednotku a nápis na f66r (patra 0 a 4), patra 1 až 3 bez verdiktu; slotový stroj a části slov z položek kola bez verdiktu

### 20. 10. 00:04 · Kontroly pater kostry v abecedě jednotek (kostra_fingerprints, kostra_unwind, kostra_alphabet --check; Fable)

- patro 1: 13 ze 13 větví × vword/char e1 passed, síla 11 až 12 %
- patro 2 v2 bez pokuty: 13 ze 13 passed, zasazený 3,23 až 3,93 bitu, nuly 4,02 až 4,54, síla 100 % (seamrevov80 75 %)
- patro 3: 10 ze 13 passed, písmen správně 44 až 57 %; neprošly seamfwdpr100 (7 %), seamrevov100 (33 %), seamnone (44 %, ne pod nulami)
- → I139 platí; patro 1 se jako síto vynechává (síla 11 až 12 %), p2v2 `--all` a p3v2 s příponou `_sb` do fronty za hrubou sílu

### 20. 10. 08:28 · Noční výsledky hrubé síly a kostry `_s8` (lamac_hruba, lamac_hruba_read, kostra_unwind; denní update stránek)

- kontroly se zasazeným programem `k3 prev whole + next next proj_above`, 9 jazyků: stupeň 1 rank 1 zhruba z 50; stupeň 2 `cap1` 16 až 19 z 19 písmen, `cap2` 5 až 16 z 19 (homofony ztratí g, f, h)
- otočení jednou na stránku, `cap1` i `cap2`, 9 jazyků: po vyřazení 4 996 programů bez závislosti na otočení nejlepší zisk nad čtením bez kola +0,125 (`cap2` +0,111), čelo `k2 proj_below + proj_above` (tvar kusů); zasazený program +0,59 až +0,96
- kandidát `k4 opposite proj_above` (střední francouzština, +0,14): druhý stupeň „iii iii iii s“; program má 20 kusů a na otočení nezáleží, je to pevná tabulka; výběr pro stupeň 2 odteď bez takových programů a podle zisku nad čtením bez kola
- indikátor + krok po kusu: kontroly se 4 % písařských chyb 102 ze 102 rank 1 z 46 až 55, zisk nad čtením bez kola +0,51 až +0,85 (jiné programy nejvýš +0,06), 15 až 19 z 19 písmen; rukopis kroky 0 až 2 hotové po 180 úlohách, krok 3 má 103 ze 180, nejlepší +0,160 (17 kusů, podezřelé), jinak +0,12 až +0,14, pod prahem 0,40
- data indikátoru (`line_initial_units.py`): první jednotka řádku stojí v řadě prstence 2 u 71 až 73 % řádků; zbytek řádku na ní závisí asi 0,003 bitu
- otočení z posledního znaku předchozího slova: 1 080 úloh a 54 kontrol čeká na běh
- kostra `_s8`: skupina `word` 298 hotových dílů, vnitřní kontrola na zasazeném textu bity 0 a pokrytí 0 (pravé kolo, nuly i špatné kroky) → díly slabé, nic nevylučují, 203 čekajících nepuštěno; skupina 2 až 4 kontrola 13 ze 13, běží
- → (oprava 20. 10. večer: slabé, skóre s2 částečnou šifru nevidí, I140) tvar stroje: pevná tabulka s otočením jednou na stránku rukopis nečte a indikátor s pevným krokem zatím také; o kole to verdikt není (kroky 3 a −2 až −1, obě strany řady a předchozí slovo ještě nedoběhly)

### 20. 10. 23:14 · Skóre s2 a s3 hrubé síly, kostra g2-4 (lamac_hruba, hruba_score_summary, hruba_s2_family_best, kostra_p2v2_s8_g24_summary)

- s2, program A, replace: F 0,4 rank 1 z 60 (10/16), F 0,5 5 z 59 a 4 z 61, F 0,7 20 z 62, 38 z 60, indikátor useknutý (z řádků 32 z 63); druhý stupeň F 0,7 6/16
- s2 insert F 0,7 (starý tvar, useknuté 7 200 s): z řádků 2 z 47 a 2 z 62; msh insert F 0,7: s2 2 z 48 (+0,062), s3 1 z 16 (+0,297)
- bity (insert F 0,7): D 3,919; A píše v otočení 0,185, 3,898 (nula 3,921); `k2 quarter proj_above` 0,837, 3,715 (nula 3,797); bod zlomu (D − 3,715) / (D − 3,289) ≈ 0,32
- řídké žíhání: pravý klíč 3,924 bitu na kus, žíhaný 3,898, 10/16 při 20 000 i 200 000 tazích
- tvar plantu: 18,68 glyfu na slovo (starý) proti 4,61 rukopis, msh 7,64 (F 0) a 5,91 (F 0,7)
- rodiny s2 na rukopisu, 20 × 180 střípků: vs single stránka +0,125 / +0,111, indikátor +0,138 až +0,160, prevword +0,186 až +0,200; na +0,40 nic
- s3 kontroly: msh F 0 1 z 35 (+0,679, 16/16); nsh s6 F 0,8 2 z 42 (+0,153), F 0,85 1 z 42 (+0,170); s18 F 0,8 1 z 44 (+0,232, 12/16), F 0,85 1 z 43 (+0,262, 10/16)
- s3 rukopis: s6 7 programů (filtry), max +0,101; nula s6 49 programů −0,038 ± 0,108, max +0,123; s18 nsh 47 programů diff medián +0,006, p90 +0,064, max +0,108
- kostra s8 g2-4: 512 z 512, 256 zařízení, 334 z 512 větví bez položek, 1 530 konfigurací, pokrytí max 0,4665, měřeno 0, vystupuje 0; kontroly švů 220 ze 476; „stands out“ ve výpisech se jménem `g2-4` patří starým rodinám (p2 v1, p2v2 bez `_s8`)
- → I140 platí (s2 slepé, rodiny s2 slabé), I141 platí pro kontrolu (rukopis bez verdiktu), I142 nerozhodnuto (nic měřitelného)

### 21. 10. 01:53 · Skóre s3b: kontroly hrubé síly po opravě nuly (`lamac_hruba.py --score s3`, `data/results/2026-10-19_hruba_old/2026-10-21_hruba_s3b_controls/hruba_s3b_controls_run.txt`; agent s3b)

- nula s3: buňky plněné od největšího deficitu → obsazení nedrženo; nejvyšší outlier prevword k0 `k2 prev proj_above + next opposite proj_below`: 2 225 kusů ve 3 buňkách místo 16, nula 3,90, zisk +0,30
- s3b (88fa76e5): od největšího typu kusu, každý do náhodné buňky, kam se vejde; tentýž outlier zisk −0,017, π-nula 20 losů −0,041 až +0,034 (medián +0,002)
- kontroly s18, latina, cap1, střípek 1/75, rank = min(zisk, diff): page F 0 A 17 334 kusů, 1 z 50, +0,587, 16/16; page insert F 0,8 A 3 426, 1 z 44, +0,236, 12/16; prevword insert F 0,8 + 4 % chyb A 3 343, 1 z 45, +0,234, 12/16; totéž k3 `--min-cover 0.2` 5 104, 1 z 70, +0,478, 17/19
- jiné programy: nejlepší +0,053 / +0,038 / +0,045 / +0,090, medián −0,005 / −0,005 / −0,008 / −0,009
- → I141 platí pro kontrolu ve znění s3b; práh pro druhý stupeň rank ≥ +0,15; znění s3 do N26

### 21. 10. 03:50 · Otočení jednou na stránku s3b, kontrola indikátoru a homofonů (`hruba_s3b_family_check.py`, `hruba_cap2_plant_try.py`; agent s3b)

- page s3b: 9 jazyků × 100 střípků, 899 dojelo (střední angličtina 99); kontroly msh F 0 9 z 9 rank 1 (+0,270 až +0,468, jiný ≤ +0,092), insert F 0,8 latina 1 z 44 (+0,236)
- rukopis, rank = min(zisk, diff): všechny 30 953, medián −0,013, MAD 0,020, p99 +0,055, max +0,175, na +0,15 dva; bez tabulek 27 016, medián −0,017, MAD 0,023, p99 +0,055, max +0,145, na +0,15 nic
- tabulky nad +0,15: kastilština `k4 facing prev proj_above` +0,175, střední angličtina `k2 opposite proj_above` +0,172; nejvyšší s otočením střední francouzština `k3 above opposite proj_below + above facing whole` +0,145 (1 364 kusů)
- indikátor k0, insert F 0,8 + 4 % chyb, latina: A 1 z 45 (+0,211, 11/16, jiný +0,054); k3 `--min-cover 0.2` 1 z 61 (+0,447, 16/19, jiný +0,063)
- plant A s homofony (e i u a po dvou buňkách), insert F 0,8, otočení na stránku: hledání cap1 1 z 43 (+0,145, jiný +0,021), cap2 1 z 43 (+0,121, jiný +0,036)
- → I143: otočení jednou na stránku ne (bez homofonů, pokrytí ≥ 0,4), pro homofony slabé; I141 platí i pro indikátor

### 21. 10. 04:50 · Kostra v3, tabulka švu v abecedě kola, krok po řadě (`kostra_unwind.py --measure v3`, `seam_table_canon.py`, `seam_row_step.py`)

- kostra p2 v3, `k2c23copy4wholernearest` g2-4 B `_s8`, 40 konfigurací, 5 nulových kol: rukopis nejlepší d −0,080 (k 3, šev dozadu), nulová kola −0,100 až −0,078, p 0,83; skutečné minus nejlepší nulové (k > 0) medián +0,013, pod nulou 4 z 35
- dno (zamíchaný text): d −0,014 až +0,068, medián +0,005, p 0,83; pod −0,014 rukopis 21 ze 40, minima nulových kol 31 ze 40; mediány k > 0 šev dozadu −0,058 proti +0,005, dopředu s přepsáním −0,037 proti +0,026
- kontroly F 0 a F 0,25: 5 z 5 švů, síla 100 %; k 0 se švem „stands out“ s d shodným s nulami na 3 místa (šum)
- → I144 ne; posun pod dno nese pořadí slov přes švy, ne kolo
- tabulka švu, bucket, ruce 1 až 3, 28 393 dvojic: začátek 0,093 (nula 0,008), první jednotka 0,212 (0,021), koncovka 0,062 (0,034) bitu; ruka 1 první 0,143 (0,034), ruka 2 0,281 (0,042), ruka 3 0,292 (0,035)
- nejsilnější buňky: `-s`>`aiin` 7,53 (z 16,2, 72), `-air`>`al` 5,88, `-ar`>`am` 5,28, `-e`>`k` 4,87 (z 10,2), `-r`>`aiin` 4,16 (z 13,5), `-o`>`r` 3,66 (z 12,2), `-o`>`l` 2,95 (z 11,9)
- staré EVA top 15 (ruce 2 a 3): drží 13, pryč `-d`>`a`, `-y`>`r`; ruka 1 nově `-o`>`l` 6,54, `-o`>`r` 4,42
- I90: 12 ze 14 (ruka 1 12 ze 13); háček `r`/`s` 13 z 15 (ruka 1 10 z 12), `-s`>`aiin` 7,53 → 4,99, `-r`>`aiin` 4,16 → 4,99, první jednotka nad nulou 0,188
- → I145 platí; rozdíl řádků `-r`/`-s` stojí na přepisu
- krok po řadě, kontrola přímo: F 0,02 z(b) 1,8 až 7,3 (ruka 1 1,8 až 3,4), F 0,05 6,6 až 13,6; skrytá poloha F 0,05 ruka 2 nejlepší k 1, z +37,3 nad (b)
- rukopis přímo: d = 1 nad (b) i (c) nikde; ruka 3 standing 5,4 %, z 3,8 / 3,3 / 1,5 (s háčkem 4,2 / 3,8 / 1,8); nad (b) i (c) stojí jen d 5, 6, 8, 9, 12, 14 v podobách careful, loose, standing, bucket
- začátek řádku standing: ruka 3 d = 1 24 % (19 %, z +5,1), ruka 2 14 % (10 %, z +4,1), ruka 1 25 % (23 %, z +2,3); nese hlavně znak navíc `y` před lavicí
- skrytá poloha: nejlepší k 13 ve všech rukou a podobách (standing ruka 2 +0,0158, z 14,7 / 17,9; ruka 3 +0,0159, z 7,3 / 15,3; ruka 1 +0,0120, z 9,3 / 22,0); nad (a) mají zisk všechna k kromě 0
- → I146 ne pro krok +1; k = 13 nerozhodnuto (nuly (b), (c) trhají řádek)

### 22. 10. 16:34 · Měkký solver nad kolem, varianty B a Bs (`solver_kolo.py`, `data/results/2026-10-21_solverkolo/2026-10-22_solverkolo_B_summary/solverkolo_B_summary_run.txt`, `data/results/2026-10-21_solverkolo/2026-10-22_solverkolo_Bs_summary/solverkolo_Bs_summary_run.txt`)

- kontrola (ruka 2, standing, písařské skluzy): rám B F 0,5 (přepsáno 0,357 slov) stupeň 2 k 1, otočení o čtvrtinu vedle, kolo 19/19, nuly 3/3 → found; Bs rámy F 0,5 k 1, otočení 23 přesně, 19/19; F 0,3 (0,216 slov) k 53, kolo 4/19 → not found; stupeň 1 sám zasazený krok nenajde ani při F 0,5
- B ruka 2, bucket / careful / clean / loose / standing / written: stupeň 1 +0,0262 / +0,0302 / +0,0275 / +0,0245 / +0,0265 / +0,0439, nejlepší zamíchané kolo +0,0212 / +0,0219 / +0,0211 / +0,0213 / +0,0194 / +0,0394; stupeň 2 +0,0307 / +0,0337 / +0,0299 / +0,0280 / +0,0288 / +0,0475 proti +0,0250 / +0,0242 / +0,0243 / +0,0221 / +0,0243 / +0,0441; volný model 2,81 až 2,88 bitu; vše FINDING
- B otočení ruky 2 ve stupni 2: 58, 57, 58, 58, 33, 42; ruce 1 a 3 ve stupni 1 a 2 bez nálezu 12 z 12, otočení na stránku přejde jen loose ruka 3 (+0,0400 proti +0,0399) a written ruka 1 (+0,0235 proti +0,0233)
- B nejlepší k 34 ve všech blocích kromě standing ruka 1 (k 17) a bucket ruka 1 stupeň 1 (k 0); zamíchaná kola s úplným stupněm 1 v dílčích výpisech: k 34 v 5 z 11, k 0, 17, 51 v dalších 5 (násobek 17 = totéž místo řady)
- Bs: no finding 18 z 18 (stupeň 1, 2 i otočení na stránku); nejlepší k 0 v 17 z 18; ruka 2 stupeň 2 pravé kolo nad 10 / 7 / 11 / 12 / 10 / 9 z 19 zamíchaných (8. až 13. místo), stupeň 1 nad 15 až 18; zisky stupně 2 +0,0305 až +0,0807 při volném modelu 5,06 až 5,83; otočení ruky 2: 0, 60, 60, 60, 60, 26
- → I147 ne pro krok k po slově (kontrola jen F 0,5); stopa ruky 2 v B nejspíš náhoda (6 podob = čtení téhož rukopisu, náskok 0,003 až 0,010, Bs ji nezopakuje)

### 22. 10. 17:00 · Dorovnání zápisů 21. a 22. 10.: verdikt s3b, rám = stav, Rosetta p4s, šev jako filtr, síto, prevring, I75/I81 (Claude)

- verdikt s3b ráno (`data/results/2026-10-19_hruba_old/2026-10-21_hruba_family_verdict/hruba_family_verdict_run.txt`): čtení A 13 z 540 nad prahem (27 buněk × top 20), čtou běhy jednotlivých písmen; plant A projde práh jen v menšině buněk; π-nula planty 36 z 36, rukopis 22 ze 180, zisky 0,0005 až 0,014
- verdikt s3b podle zisku (`data/results/2026-10-19_hruba_old/2026-10-21_hruba_family_verdict_gain/hruba_family_verdict_gain_run.txt`): nových v top 20 čtení A 0 z 93, π-nula 27 z 244
- → I148 ne (A pro řídkou šifru slabé)
- rám = stav `cap1` (`data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_check/lamac_ramstav_check_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_latin/lamac_ramstav_cap1_latin_run.txt`, `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_cap1_castilian/lamac_ramstav_cap1_castilian_run.txt`, `data/pool/lamac_ramstav_cap1_*_run.txt`, `data/results/2026-10-21_ramstav_check/ramstav_check_0627.txt`): kontrola plant30 8 z 8, plant50 5 z 8, zamíchaný 0; rukopis zisk −0,019 až +0,011, rozpětí nul 0,003 až 0,011
- → I149 ne; `cap2`, `unit`, `frame` kontrolou neprošly
- Rosetta f66r `kostra_p4s` (staré čtení): 768 z 769 dílů, 5 879 328 konfigurací, rukopis 0, nulové tabulky 11 785, kontroly 27 961 / 0 minuto; znaky cíle umí 105 z 384 zařízení (kanon 87)
- → I150 slabé; přepočet `kostra_p4c` běží
- šev jako filtr (`data/results/2026-10-22_navrh_sev_jako_podminka_2026-10-22/navrh_sev_jako_podminka_2026-10-22.md`, prototyp): nosič medián 8,4 z 25, závislost na otočení = `turn_matters` 100 % / 99,7 %, směs G 0,3 1 z 6, G 0,6 5 z 6, G 1,0 6 z 6; 38 % dvojic švu končí mimo řadu
- → I151 ne jako filtr
- síto patra 1+2 (`data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot/sieve_pilot_run.txt`): patro 1 343 z 1 576, patro 2 893 z 1 233, přežije 340 (21,6 %), prevword 47 %
- síto patro 3 (`data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_check3/sieve_check3_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3/sieve_pilot3_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-22_sieve_pilot3_noM20/sieve_pilot3_noM20_run.txt`): kontrola zasazených ≥ 95 %, vyřazeny M3a, M19, M22, M22cv; 150 ze 150 ven, M20q ve všech; bez M20 60 z 60, M27x 65 % (jediný důvod 30), M27t 32 %
- → I152: gramatika nedosáhne `q` na začátku slova ani podílu hapaxů; model písaře
- prevring (zkoušky lamače, latina): planty 3 ze 4 rank 1 (+0,243, +0,112, +0,340), čtvrtý přeskočen pokrytím 28 %; rukopis změřeno 4 z 1 119 (+0,002 až +0,040)
- → I153 nerozhodnuto, zaparkováno
- I75/I81 v kanonu (`data/results/2026-10-22_seam_ring_place/seam_ring_place_run.txt`): test B průměrné p 0,20 až 0,89, test A 0,13 až 0,99
- → I154 ne (bez zasazené kontroly)

### 22. 10. 22:20 · Rosetta p4c průběžně, solver pohybu, geometrie řady, čtení zpět, začátek řádku, `q`, popisky a stav (zápis výsledků; Claude)

- Rosetta f66r `kostra_p4c` (`data/results/2026-10-22_kostra_p4c/2026-10-22_kostra_p4c_candidates/kostra_p4c_candidates_run.txt`, checkpointy): 2 082 ze 4 005 dílů (782 sloučených), 3 774 773 konfigurací, skládá 2 778, všechny `k2c34`/`k4c34copy4proj_above*` (176 + 484 + 484 + 718 + 718 + 198); s nulou chyb 0, s jednou chybou bez uklouznutí (`slips` prázdné) 0; kontrola metody: s uklouznutím vzorek 31 ze 40; zařízení 317 až 340 kusů, 30 nulových tabulek p 0,26 až 0,58, součet 0,77
- → I155 ✖ pro zařízení `copy4proj_above` (stav se nesmí rozhodit); celek běží
- solver pohybu (`data/results/2026-10-21_solver/2026-10-22_solver_kolo_motion/solver_kolo_motion_run.txt`, kontrola `data/results/2026-10-21_solver/2026-10-22_solver_kolo_motion_check/solver_kolo_motion_check_run.txt`): M1 nad koly + švem + místem 3 z 18 (h1 0, h2 1, h3 2), zisk 0,037 až 0,040, náskok 0,0002 až 0,0024; M2 řádky = sloučená tabulka, nad švem h2 1 ze 6, h3 4 ze 6; M3a h3 3 ze 6, mezera 0,007 až 0,020 při zisku ~0,8, posun 6 0,42 až 0,46; M3b kontrolou neprošel (32 % pohybů)
- → I156 slabé; poslední jednotka předchozího slova pohyb neřídí
- geometrie řady (`data/results/2026-10-22_row_shift_geometry/row_shift_geometry_run.txt`): `o` 0, `l` 1, `r` 3, `k` 6, `t` 10; posuny nesou `ol` 90 až 98 %, `or` 91 až 99 %, `ok` 96 až 99 %, `ot` 86 až 96 %; sada {1,3,6,10} z −0,1 až +0,2 proti 19 zamíchaným řadám, rostoucí krok z −1,2 až +1,8 (kontrola +5,4 až +7,0)
- → I157 vlastnost kola, ne textu
- čtení zpět (`data/results/2026-10-22_sieve_readback/2026-10-22_sieve_readback_check/sieve_readback_check_run.txt`, `data/results/2026-10-22_sieve_readback/2026-10-22_sieve_readback_pilot/sieve_readback_pilot_run.txt`): kontrola 2 ze 2, planty síta 1 z 23; přeživší pater 1 až 3 13 z 15 ven, patro 1 344 z 381 (90,3 %); aritmetika: 2,42e5 až 3,32e5 strojů, 18,3 až 25,1 dne
- → I158 řeže silně, ověřit na homofonech
- začátek řádku (`data/results/2026-10-22_line_start_state/line_start_state_run.txt`): all3 nad švem h1 +0,0045 až +0,0057 (z 3,3 až 4,4), h2 +0,0069 až +0,0081 (z 5,3 až 7,5), h3 +0,0005 až +0,0017 (z 0,4 až 1,5); plant +0,0247
- → I159 slabé, ruce 1 a 2
- `q` (`data/results/2026-10-22_q_origin/q_origin_run.txt`, 5 stránek): prev_end 0,111 bitu p < 0,003, next_unit 0,214 p < 0,003; po `-y` 91 ze 148 slov `q o` proti 103 z 293 `o`; podpis volné předpony mlčí; lexikální plant spouští značku 0,93
- → I160 `q` není volná předpona, šev přes `q`
- popisky a stav (`data/results/2026-10-22_label_state/label_state_run.txt`): vzdálenost bez stavu 6,1, oddíl 12,3, stránka 19,8, výskyt 34,5; multi_kind 53 proti 72,8 ± 12,9; kind_same 0,441 proti 0,336 / 0,335; kontrola 0,72 až 0,95
- → I161 popisky stav nepotřebují; stav nulovaný na řádku nevyvratitelný

### 23. 10. 08:25 · Noční výsledky 22./23. 10.: word_link, Rosetta p4c celá, síto v poolu, značka, automat čtvrtin, fyzický šev (zápis výsledků; Claude)

- word_link na strojích síta (`data/results/2026-10-23_word_link_check/2026-10-23_word_link_check_machines/word_link_check_machines_run.txt`): `language` při klíči 100 / 50 / 25 / 0 % 21 / 9 / 8 / 5 z 23, klíč 0 % s pravým stavem 21, stav 0 % s pravým klíčem 5, šifrový text 1; jazyky (`data/results/2026-10-23_word_link_check/word_link_check_run.txt`) přirozená slova 23 z 27, přeřezaná na délky rukopisu 5 z 27; kaše `degenerate`, cyklus `garbage`
- → I162 platí jako míra stavu, slepá ke klíči
- síto (`data/results/2026-10-23_word_link_check/2026-10-23_word_link_sieve/word_link_sieve_run.txt`): M28 planty 23 z 23 ve 100 %, venku 13 ze 102 náhodných; M28c 30 až 100 %, nepoužitelná; M28w 2 ze 102 jako M13
- rukopis proti švové nule: 5 stránek slovo −0,034, vnitřek +0,014; kniha slovo +0,039 (z 6,4), vnitřek +0,069 (z 10,1), jádro +0,011, délka +0,011 (z 15,0); retro (`data/results/2026-10-23_word_link_check/2026-10-23_word_link_retro/word_link_retro_run.txt`) 17 čtení rukopisu `degenerate`, nová čtení `try_lamac-hruba-read_20261023T0325*` 6 z 6 `degenerate`; checkpointy hruby s3c od v54: 1 325 souborů, 18 140 záznamů, vše `degenerate`
- → I163 slabé; šev dvě jednotky hluboko, třída `language` knihy stojí na nule bez švu
- Rosetta p4c (checkpointy, proudový souhrn): 4 005 dílů hotových, 5 900 544 konfigurací, 9 252 zásahů jen `k2c34`/`k4c34copy4proj_above*` (merged 7 410, words 1 738; 104 bez prázdných položek); kontroly 73 293 / 1 / 30 836 bez plantu, bez plantu 630 merged + 350 words dílů; readback (`data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_readback/kostra_p4c_readback_run.txt`): klíčů při 0 chybách 0, přečteno 0,646 / nuly 0,606 / náhodné 0,609, zasazená latina klíčem z nápisu z −1,33
- → I164 ✖ slabé ne / slepé
- síto v poolu (`data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_pilot_l2/sieve_pool_pilot_l2_run.txt`): 13 podmínek, M1 vypadl, čtení zpět 22 z 23; pilot 240 jader: patro 1 14,6 %, řez 91,2 %, patra 2+3 95,1 / 99,5 / 97,1 %; 139,7 jádro-s / ~50 dní / 5,83 % bez řezu, 11,0 jádro-s / ~4 dny / 1,67 % s řezem
- → I168 kontrola prošla; ve frontě řez, pak doplněk
- značka (`data/results/2026-10-22_marker_position/marker_position_run.txt`, `data/results/2026-10-22_sieve_grammar/2026-10-23_sieve_pilot_marker/sieve_pilot_marker_run.txt`): 5 stránek word_first, word_last `driven` 12 z 12, line_first nerozlišitelné; síto 15 → 31 z 200 s některou značkou
- → I165 žádná pseudonáhodná značka
- automat čtvrtin (`data/results/2026-10-22_quarter_automaton/quarter_automaton_run.txt`): f/p 81 výskytů nerozlišitelné; HMM 7. / 8. / 11. z 20; Mealy p 0,073; K/FP/T v buňce z +12,8; přítok do 1 kontrolou neprošel, rukopis 20. / 18. / 11. z 20
- → I166 ne nebo nerozlišitelné, test uzavřen
- fyzický šev (`data/results/2026-10-22_seam_physics/seam_physics_run.txt`): kontrola 2 ze 3 (čtvrtina ne); kniha 0 ze 102 pravidel s p ≤ 0,01, pět stránek 1 + 1 v různých podobách
- → I167 ne (čtvrtina slabé)

### 24. 10. 08:25 · Zápis výsledků 23./24. 10.: periodický skip, lavice, pevná náhoda na stránku, síto (M11, zrychlení, dvoufázové, inverzní, přeživší ruky 2, dvě vady, měření 2) (denní update; Claude)

- skip (`data/results/2026-10-22_kostra_p4c/2026-10-23_kostra_p4c_skip_readback/kostra_p4c_skip_readback_run.txt`): nápis s 0 chybami 64 rozvrhů (perioda 56, latinka 8) vše s klíčem uklouznutí; nulové tabulky 269 (202 / 41 / 26), žádný; pět stránek bez skipu z +7,35, se skipem +5,82 (max +12,66), nuly a náhodné se skipem +1,22 (max +5,57); kontrola (`*_control*_run.txt`) neprošla: plný klíč +0,68 / −0,41 proti náhodným až +2,66 (seeded +1,22 / +0,35, čtení RemoteFoxe +1,13 / +0,43); pilot síta (`data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_skip_pilot/sieve_pool_skip_pilot_run.txt`) 240 párů, patra 2+3 +11,8 % nad šumem ze 17 párů (šum 17,6 %)
- → I172 nerozhodnuto: osa algoritmu nevyvrácená, jen neodlišitelná
- lavice (`data/bench_reading_axis*_run.txt`): kolo A / B / C +0,343 / +0,287 / +0,296, kontrola 9 / 11 / 11 / 10 z 18; kniha 9 981 : 158 (63 : 1), pět stránek 412 : 5; síto v56 (historie `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`) prošlo, 16 podmínek, plant s `e` jen přes obal 95 % (samotné 55 / 15 %)
- → I173 kolo nerozliší, síto bere obojí
- pevná náhoda na stránku (`data/*_seeded*_run.txt`): I159 plant +0,0207, ruce +0,0044–0,0056 / +0,0071–0,0079 / +0,0005–0,0017; I164 0,646 / 0,606 / 0,611; I165 line_first s 30 planty síla 90 / 91 %, rukopis pseudonáhodně 8 / 7 z 12 přes `rest_w1`; I166 Mealy p 0,092 / 0,089, K/FP/T z +12,5 / +13,0
- → I174 žádný verdikt se neobrátil; I99 nerozhodnuto
- síto: M11 u ruky 2 jen značka (RemoteFox, I175); dvoufázové síto (`data/results/2026-10-24_sieve_two_phase/sieve_two_phase_run.txt`) nejvýš 15 ze 175 (I176 ne); zrychlení bit po bitu, C ×5,7 až ×7,9 (`data/sieve_profile*_run.txt`, I177); inverzní síto (`data/inverse_sieve_*_run.txt`) vazba slov první 0 z 16, pokrytí 10, `cover_x` 6 (I178 ne); přeživší ruky 2 (`data/results/2026-10-24_hand2_survivor_read/hand2_survivor_read_run.txt`) nečtou, čtení zpět 0,0 u 671 z 914 slepé ke klíči (I179); dvě vady (`data/sieve_fix_impact*_run.txt`) 1 081 → 297, 1 638 → 732, 215 → 108 (I180); kontrola měření 2 (`data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`) prošla, 16 podmínek (I181)
- → síto měření 2 běží; přeživší po doběhnutí ověřit luštěním se zasazenou kontrolou

### 25. 10. 08:29 · Zápis výsledků 24. 10. odpoledne a noci: ověření přeživších síta (verze 1 a 2), osa abecedy, audit čtení zpět, měření 3 a osa výstupu od vstupní jednotky (denní update; Claude)

- ověření v1 (`data/results/2026-10-24_sieve_survivor_read/sieve_survivor_read_run.txt`): 597 skupin, 1 163 jader (263 / 891 / 9); nečte 93 / 289 / 1, neověřitelné 170 / 602 / 8; max z ruky +2,7
- → I183 slabé: nikdo nečte, většina neověřitelná (výplň měření 2 půlí zisk pravého stroje)
- ověření v2 (`data/results/2026-10-24_sieve_survivor_read/2026-10-25_sieve_survivor_read2/sieve_survivor_read2_run.txt`, kontrola `data/results/2026-10-24_sieve_survivor_read/2026-10-24_sieve_survivor_read2_check/sieve_survivor_read2_check_run.txt`): 320 z 320 úloh; nečte 154 / 512 / 5, neověřitelné 109 / 379 / 4 (+248 rozhodnutých, vše „nečte“); dl − povrch nejméně +0,283, medián +0,732, 0 z 597 pod povrchem, 86 pod nejlepším strojem z poolu; kontrola planty 12 → 19 z 28, skupiny 3 → 9 ze 14, druhá latina 9 / 9, přeházená 0 / 9, náhodný kandidát 3 / 216
- → I184 ne: žádné jádro nečte svou ruku
- osa abecedy (`data/sieve_alphabet_*_run.txt`): 8 z 12 vstupů < 19 buněk; ztrátové planty fold 0–45 %, merge / drop 100 %; regres 0 z 29 se liší
- → I185 platí
- audit čtení zpět (`data/sieve_readback_audit_*_run.txt`): 480 vyříznutých jader, amb2 ≤ 0,1 0, lmcer ≤ 0,1 147 (30,6 %), navržený klíč 166 (34,6 %); řada sedmnácti 12–19 ze 40, znaky 1–4 ze 40
- → I186 zčásti artefakt: „ne“ pro řadu sedmnácti a znaky jen pro čtenáře bez jazyka (výhrada u I180, I181)
- měření 3 (`data/results/2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3/sieve_pool_check_m3_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-24_sieve_pool_check_m3u/sieve_pool_check_m3u_run.txt`): 88 variant, čtení zpět 100 %, chybný klíč padá 100 %, 15 podmínek bez M2, fold = měření 2 bit po bitu; osa `l2u` 40 variant, čtenář bez osy padá 100 %
- → I187 kontrola prošla; `l2u3` běží (25. 10. ráno 1 496 z 4 666 úloh, 2 499 z 397 358 jader = 0,63 %, stav běhu)

### 25. 10. 17:48 · Horní mez pokrytí rukopisu kolem (`scripts/wheel_coverage_bound.py`, `data/results/2026-10-25_wheel_coverage_bound/wheel_coverage_bound_run.txt`; voynich-24, audit)

- libovolný podřetězec kterékoli položky, pět stránek / ruce 1 / 2 / 3: jednotky 98,9 / 98,3 / 98,1 / 97,4 %, celá slova 95,1 / 93,9 / 92,1 / 88,9 %; nepokryté `ain` 14 / 228 / 594 / 773, `air` 32 / 85 / 103 / 281, `i`, `n`, `an`, `aiiin`
- jednoznakové položky prstence 4: 90,8 / 93,5 / 90,5 / 89,2 % jednotek; všechny jednoznakové 92,2 / 94,7 / 91,5 / 90,7 %; řada 85,5 / 88,4 / 86,1 / 84,3 %; celé položky 94,3 / 95,2 / 92,8 / 91,8 % jednotek, 75,3 / 81,3 / 71,0 / 67,1 % slov
- kusů na celé slovo (libovolný podřetězec) 2,02 / 1,82 / 1,93 / 1,96, nejdelší kus 3,06 / 3,12 / 3,07 / 3,09
- nula „slova knihy“ (položky nahrazené náhodnými slovy rukou 1–3 stejné délky, 20 losů): pět stránek kusů 2,02 vs 1,99 ± 0,05 (z +0,7), nejdelší 3,06 vs 3,11 ± 0,06 (z −0,9); ruka 2 kusů 1,93 vs 1,78 ± 0,03 (z +4,8), nejdelší 3,07 vs 3,26 ± 0,05 (z −3,7)
- nula „rozdané jednotky“: pět stránek z −7,0 / +8,6, ruka 2 z −5,5 / +6,6 (měří jen I88)
- kontrola míry: vlastní text kola celými položkami 100 %; ruka 2 s přeházenými jednotkami 2,80 kusu místo 1,93
- → I188: inventář jednotek pokrývá text, 0,11 až 0,18 z I140 je model programů; delší kusy kolo nedává líp než náhodná slova knihy

### 26. 10. 08:45 · Noc 25./26. 10.: kolo po písmenu, rám a jádro, tabulka švu na kole, atlas, síla hrubé síly, návaznost slov, barva stránky, záměny po písmenech, síto měření 4, kódový plant, zákon zkratky (zápis výsledků; Claude)

- kolo otočené po každém písmenu (`data/results/2026-10-25_wheel_letter_turn/2026-10-25_wheel_letter_turn_blocks/wheel_letter_turn_blocks_run.txt`, `_counter_run.txt`): písmenový stroj 0 z 13 824 textů drží bloky s H a I; počítadlo 9 až 25 typů jader na 1 000 proti 58,5 až 86,0 → I189 ne
- rám nebo obsah (`data/results/2026-10-25_cipher_units_slots/cipher_units_slots_run.txt`): začátek nese šev u 25 až 50 % slov, není nezávislý na zbytku slova, konec zčásti z jádra, úplné přemapování po slovech vyloučeno → I190 zčásti
- rám = stav, jádro čte klíč otočený po třídě rámu (`data/results/2026-10-21_lamac_ramstav/2026-10-26_lamac_ramstav_shift/lamac_ramstav_shift_run.txt`): rukopis nic nečte do 60 % slov výplně, nad tím test slepý → I191 ne
- tabulka švu na kole (`data/results/2026-10-26_wheel_inversion_seam/wheel_inversion_seam_run.txt`): I90 s nulou 12 ze 14 proti 6,2 (p 0,004); kolo celé 10 švů z 34 proti 9,6 → I192 ne; dvojice značek po směru 5 z 9 při liftu ≥ 2 → I193; inverze substitucí 18 z 34 proti 58 ze 103 (p 0,84) → I194 ne; „nic“ na místě `v`, `x`, 169–172 39 % proti 22 % (p 0,11) → I195 slabé
- slovník jader bez švu (`data/results/2026-10-26_core_vocabulary/core_vocabulary_run.txt`): M1 1 646 až 2 217 typů na 10 000 proti latině 3 549 až 4 253 → I196 slabé
- atlas kola: sdílené pravidlo skládání nejlépe z 3,1 v jedné nule ze 184 testů → I197 ne; posun řady na stránku 0,81 proti 0,80 ± 0,03 → I198 ne
- síla hrubé síly (`data/results/2026-10-19_hruba_old/2026-10-26_hruba_replace_strength/hruba_replace_strength_run.txt`): zasazený program od F 0,4 nežíhá, protlačený rank 1 jen při F 0,5 (latina +0,094, klíč 5 z 19) → I199; „ne“ z I143, I148, I184 nerozhodnuto, rodina s3c zastavená
- návaznost slov (`data/results/2026-10-26_word_order_operations/word_order_operations_run.txt`): F1 po přeházení od řádku výš 0,000, základna 0,070; H uvnitř 2,06 až 2,22 proti 3,1 až 3,4 nevysvětlí žádný kandidát z jazyka → I200 zčásti
- barva stránky (`data/results/2026-10-26_page_colour_core_echo/page_colour_core_echo_run.txt`): po přeházení jader se stejným předním rámem zůstane 0,20 až 0,26 barvy jádra → I201; počet `e` a `k`/`t` stránka 1,05 až 1,13× nuly i u slova bez `e`, řádek 1,02 až 1,12×, paměť na sousední stránku → I202
- záměny po písmenech (`data/results/2026-10-26_low_entropy_substitution/low_entropy_substitution_run.txt`): žádný z pěti tvarů netrefí H uvnitř, délku a typy naráz → I203 ne; poměr hláskovací cena / H typu 1,22 až 1,25 = strop bigramu jednotek, 0,4 bitu na přechod proti 1,2 až 1,8 → I204
- síto měření 4 (`data/results/2026-10-23_sieve_pool/2026-10-26_sieve_pool_check_m4/sieve_pool_check_m4_run.txt`, `data/results/2026-10-23_sieve_pool/2026-10-26_sieve_pool_negative_m4/sieve_pool_negative_m4_run.txt`): rozházený stroj v rámci plantů projde 9 z 23, substituce 8 z 23, cizí planty se stejným písařem 43,5 % → I205 kontrola neprošla
- kódový plant (`data/results/2026-10-26_codeword_grammar/codeword_grammar_run.txt`): žádný ze 14 bodů nesedí ve všech 11 sloupcích; rámy kola A a náhodná gramatika B stejná značka v 7 až 10 sloupcích z 11, bity na přechod 0,33 až 0,47 (ruce 0,40 až 0,42); Zipfem podle délky délka 2,8 až 3,4, H uvnitř 2,8, s-e 0,09 až 0,11; slabika 3 724 typů, H typu 10,9 → I206 ne
- zákon zkratky (`data/abbreviation_law_run.txt`, `data/results/2026-10-26_abbreviation_law_a_glyphs/abbreviation_law_a_glyphs_run.txt`): ρ ruce −0,308 / −0,244 / −0,273, latina −0,277 [−0,366 −0,175]; bez hapaxů −0,18 až −0,20; rodina `a` po glyfech −0,335 / −0,294 / −0,334 → I207 platí, předpověď voynich-24 nesplněna
- → co po noci platí o slově: (1) úprava není po písmenech: 0,4 bitu nad H typu na přechod proti 1,2 až 1,8 u záměn písmen a 0,85 až 1,0 u libovolného krátkého kódu; (2) převod slova na slovo poziční gramatiky, který drží pořadí délek (zákon zkratky jako latina), mírně slučuje (typy 1 678 až 2 304, H typu 9,0 až 10,0), volí přední a zadní rám spolu (s-e 0,18 až 0,23 proti 0,09 až 0,11 u plantů) a v němž geometrie kola nic nenese (čtvrté „ne“ pro kolo jako materiál: I182, I188, I197, I206); (3) pořadí slov smaže jakékoli přeházení od řádku výš, stránka nastavuje jádro (vysoký znak a počet `e`) s pamětí na sousední stránku, nastavení šifry proti zvyku písaře nerozlišeno; (4) RemoteFoxova věta ze 6. 10. „převedeš ho po [slovech, slabikách, písmenech], výstup je jedno slovo“ má odpověď: po slovech nebo slabikách, ne po písmenech; tvar výstupu dává gramatika rámů; kódový model a „jazyk + úprava slova“ se sbíhají, rozdíl (slovník proti pravidlu nad slovem) tyto míry nerozliší
- → planty, které padly: písmeno → jednotka a pět tvarů záměny, kódová slova Zipfem podle délky, slabika → strukturovaná jednotka, přeházení samo; nesplněné předpovědi voynich-24: základna F1 0,15 až 0,2 (je 0,070), řádek nechá vazbu (nenechá), vše po písmenech ≥ 1,8 (K3, K5 pod), zkratka ≈ 0 (jako latina)

### 26. 10. 13:54 · Odpoledne 26. 10.: mez vazby slov proti pevnému stavu, paměť stránky po dvojlistech, RemoteFoxova teorie jako jeden dokument a její předtesty (`scripts/word_link_bound.py`, `scripts/bifolio_page_memory.py`, `scripts/column_char_line_info.py` s výpisy; zápis Claude)
- I208: stejným měřidlem na 10 000 tokenech má rukopis vazbu slov (`wl in` 0,071 / 0,130 / 0,067) jako latina šifrovaná s pevným stavem a homofony ze slovníku ruky (0,069, pravda 0,439); F1 vrátí z pravdy ~0,5 %, F1 ≈ 0 nic nevylučuje; okrajová slova řádku dělají exces celých slov záporný → ranní mez „stav se mění aspoň po slově“ stažena
- I209: strany téhož dvojlistu nejsou v počtu `e` u vysokého znaku podobnější než páry jiných dvojlistů ve stejné vzdálenosti, z +0,5 / +1,3 / +0,1, kontrola ruce 1 a 2 prošla → jednotka nastavení je stránka nebo pořadí psaní, ne list; ruka 3 nerozhodnuto
- Teorie RemoteFoxe přepsaná jako jeden dokument (`remotefox/remotefox_teorie.md`): postup psaní s osami, co data vylučují (jiný tvar) a k čemu jsou slepá (inventářová proti stavovým faktům), vlna 1 jako první test, který postup vidí; v `docs/teorie/teorie.toml` řádek `postup_kolo_2026_10_26` (nezkoušeno, otevřené) a řádky os, stará „ne“ označená jako jiný tvar nebo slepé; vlna 1 v TODO
- I210, předtest 1: znak před řádkem pod nulou stránka × poslední jednotka prvního slova S +3,5 sd (p 0,002), S3 +1,4 sd (p 0,089); nadbytek nese jen první jednotka 2. slova (+0,042 bitu, +3,2 sd), přední rám 2. slova +1,2 (pod nulou stránky +3,5); kontrola proti té nule prošla; f66r a f49v pod rozlišením
- I210, předtest 2: popisky za `o` pokračují jako slova v `o` uprostřed řádku (podíl `l d r k t` 0,765 proti 0,767, nula 0,838), bez plantu
- → znak před řádkem: nerozlišitelné za švem, s náznakem u první jednotky 2. slova (+3,2 sd); náznak nejlevněji vysvětlí cesta znak → začátek 1. slova (A23) → začátek 2. slova (žvatlání), kterou nula nedrží; pro vlnu 1 horní mez (stroj s nastavením ze znaku nesmí obarvit celý řádek); popisky od čáry začátku nepodporuje, slabé; žádné měření postupu neříká „ne“

### 26. 10. 14:29 · Šev bez stavu (seam_without_state.py; controller zapsal)

- ruce 0,106 / 0,221 / 0,240 bitu; strop šifer bez stavu po písmenech 0,15 (registrovaný předem); poloha přenesená přes slovo 0,282, reset 0,011
- → ruce 2 a 3: konec slova nese stav (I214 ✔); ruka 1 nerozhodnuto; slabičná nebo kódová jednotka bez stavu otevřená

### 27. 10. 00:05 · Večer 26. 10.: útok na mapu růžic, popisky ruky 4 a mapy, interpret `wheel_vm` na známé odpovědi, zobáčky, `q`, začátky slov, vazba `-y` → `qo-` (zápis výsledků; Claude)

- útok se známým textem na mapu (`data/results/2026-10-26_rosette_known_text/rosette_known_text_run.txt`): mapa 61 popisků proti max nul 62 / 68 (excess −7), první znak jako klíč 48 proti 56 / 59 (−11), tolerance 0 −5 / −1, přísný stroj −3 / 0; `ddss{sh}x` proveditelné při 340 z 340; obrácené hledání cesty (`data/results/2026-10-26_rosette_path_reverse_free/rosette_path_reverse_free_run.txt`) −7,4 / −12,2 / −7,4, cesta −12,6; římské číslo (`data/results/2026-10-26_rosette_roman_read/rosette_roman_read_run.txt`) při 2 z 340 nastavení, nula 0 až 330 → I229: uvnitř nul, ale stroje bez kroku přes jiný prstenec, teorii netestuje; substituce po kroku kola zastavená (84 % kusů je znak řady)
- popisky vlnou 1 (`data/results/2026-10-26_label_readback/2026-10-26_label_readback_floor/label_readback_floor_run.txt`, `data/results/2026-10-26_label_readback/2026-10-26_label_readback_fRos_floor/label_readback_fRos_floor_run.txt`): ruka 4 G 1 195 proti 1 608 (−413), plant +2 870; mapa v jeho čtení 238 proti 341 (−104), plant +711, ale jeho stroj třetí → I227 rozšířené: uvnitř nul, na mapě kontrola padá na identitě vnořených strojů
- `wheel_vm` na známé odpovědi (`data/wheel_vm_known_run.txt`, `data/results/2026-10-26_wheel_vm_known_overlap/wheel_vm_known_overlap_run.txt`): oprava hlavičky A 0,37 → 0,70; díry prstence 4 (místa 10 a 17) dělaly plant C z 20 % vadný; `find` na prstenci ven, 132 192 z 347 004 programů patra 1 (38,1 %); přebytek A 3., B 7., C 4., zpět 0,44 / 0,30 / 0,11, C bez počátku → I230 slabé, víc losů běží
- zobáčky × sekce (`data/results/2026-10-26_beak_window_words/beak_window_words_run.txt`, `data/results/2026-10-26_beak_window_words/2026-10-26_beak_window_items/beak_window_items_run.txt`): kontrola neprošla (plant z 1,95 a 2,63); `qo-` slova lázní na U3 z +2,06, rank 1 ze 73 → I231 nerozhodnuto
- `q` ↔ čtvrtina (`data/results/2026-10-26_q_quarter_sign/q_quarter_sign_run.txt`): (a) z −1,6 / −6,5 / −7,7, (b) v písmenech bez periody 17, (c) `-y` 1,59 / 1,68 / 1,78×, `-e` nic → I232 nepodpořeno, `qo-` po `-y` je hláska `y`
- začátky slov z prstence 1 (`data/results/2026-10-26_word_start_ring/word_start_ring_run.txt`, `_likelihood_run.txt`, `_beaks_run.txt`): z −1,8 / −1,3 / −2,0; prstenec 3 stejně dobrý; okna za zobáčky z nejvýš 1,51; kontrola neprošla → I233 slabé / proti
- vazba `-y` → `qo-` po stránkách (`data/results/2026-10-26_qo_after_y_pages/qo_after_y_pages_run.txt`): z −2,2 / −0,46 / −0,28, plant z 0,98 → I234 uniformní v mezích vzorkování, slabé
- pozorování: `q` na kole jen v `qokar` (prstenec 1, 222,3°), v knize 5 434 z 39 008 slov (13,9 %); f76r.3 `qo-` po `-y` třikrát, přetržené po `-d` → I235; žádný prstenec nemá všech 17 znaků řady → I236; ciferník mapy 8 nápisů po 45° (jeho čtení) → I237
- → večer zúžil hlavně stroje: záměna přiloženým kolem a `find` na prstenci jsou ven podmínkou, ne měřením; statistiky kolem `q` a zobáčků bez prošlé kontroly nic nerozhodly, `q` z `qokar` zůstává kotvou pro síto

### 27. 10. 18:49 · Vlna 2 geometrického hledání, fáze B, B2, C2 (geo_readback2_floor; zápis Claude)

- fáze B (`data/results/2026-10-27_geo_readback2/geo_readback2_run.txt`): P-C jako pravděpodobnost nula ve skóre; 68 % strojů 2aq na −inf na pravém kole, až 92 % na rozdaném; tři ze čtyř kontrol nan → FAIL, čtení zpět 0,37 → nevyhodnotitelné
- kotva (RemoteFox 27. 10.: „beru q jako úkon teď, 66 jako tabulku zatím ne“): 2aq 307 152 z 734 832, `q` = skok na `qokar`, rozdaná kola jen ta, kde dávka `qokar` vybere (10, f66r 20); podlaha z pěti Timmů pod kotvou medián +9,5, 90 % +124,5, nejvýš +722,9 bitu
- B2 pod d0e4b037 (`data/results/2026-10-27_geo_readback2/2026-10-27_geo_readback2b2/geo_readback2b2_run.txt`): 4 z 5; u plantA2 vyhrál týž stroj s nití (zpět 0,992), pravý 213., mezera 1 647,6 bitu; příčina: `Wheel.write_cell` píše `psis[0]` (čára niti); pod 5ad18b1c (`data/results/2026-10-27_geo_readback2/2026-10-27_geo_readback2b2_floor2/geo_readback2b2_floor2_run.txt`) 5 z 5
- planty: excess +2 043 / +1 876 / +1 141, nad podlahou +1 993 / +1 826 / +1 091, zpět 0,42 / 0,35 / 0,47; Timm vynechaný −859 až −255,5
- C2 f66r (`data/results/2026-10-27_geo_readback2c2/geo_readback2c2_run.txt`): G wheel 331,7 / max nul 996,8, signs 314,4 / 316,5, lines 209,1 / 289,3; excess −665,1, nad podlahou −715,1, pravé kolo 21. z 21; nejlepší `letter beak after step cipherclass T34 out alt31`, read 0,71; verdikt weak (síla nan)
- síla z fáze A (bez kotvy): 2 299 plantů 2a, jejichž stroj píše `q`, nad 302 z 540 tříd, práh 2 062,3 bitu; „ne“ 105, pod rozlišením 197
- → f66r ani pod kotvou `q` nepřečtena, slabé (I238); zbývá síla pod kotvou, pravítko jako samostatný písař (vlna 3), 2b bez verdiktu

### 27. 10. 18:58 · Počet `i` a koncovka `n` / `r` jako instrukce kola (icount_instruction; zápis Claude)

- tokeny `a` + 1–3 `i` + `n`/`r`: ruka 1 1 600 na 111 stránkách, ruka 2 1 676 na 46, ruka 3 2 528 na 31; text `box.sources` (jeho čtení f49v, jinde ZL), f66r v testu není
- E (koncovka po stránkách | kmen, počet `i`): z 1,807 / 4,184 / 10,888, `rs_hook` 1,729 / 5,313 / 9,597; plant 0,2 medián z 1,739 (K1 FAIL), 0,4 z 6,03 → pod rozlišením, věcně jako I220
- K (spolu / zvlášť, vážené r): ruce 2+3 r 0,7152 proti nule 0,2671, z 4,265 (síla 0,29); ruka 1 / 2 / 3 z −1,426 / 2,78 / 2,974; plant jednoho knoflíku 0,4 r 0,575 (z 3,331), dvou 0,230; K1, K2 prošly → nerozhodnuto, ruce 2+3 spíš jedno nastavení
- J (nula ze zadání, popis): N1 z +14,9 / +17,5 / +43,6, N2 −2,1 / +9,2 / +17,9 → `i` a koncovka svázané uvnitř jednotky; na „spolu / zvlášť“ neodpoví
- prstenec dalšího slova: z −1,195 / −0,660 / +3,742, síla 0,93 / 0,95 / 1,00; plant prstence z 4,249 (prošel); ruka 3 přebytek 0,0133 proti 0,0577 u plantu
- posun mod 17: z −1,69 / −1,29 / +0,31; plant kroku z 0,43 (FAIL; krok vlny 2 žije ve švu, nula ho drží); směr `n`/`r` z 0,40 / 0,61 / 0,73 bez plantu
- předpověď agentky (dva knoflíky, K pod 3 v rukou 2+3; prstenec pod 3 všude) nesedí v K a v ruce 3
- → zčásti: I239 (koncovka po stránkách slabé, jedno nastavení nerozhodnuto), I240 (prstenec v rukou 1 a 2 ne); krok o počet `i` jen strojem (osa do vlny 3 / interpretu)

### 27. 10. 20:36 · Lavice jako značka přechodu mezi prstenci (bench_switch; zápis Claude)

- text `box.sources`, ruce 1–3 (jeho čtení f49v, jinde ZL přes kanon): lavic 2 266 / 2 048 / 1 626 (0,216 / 0,190 / 0,139 na slovo); na kole umístěno (mark) 7 732 / 7 313 / 7 556 slov; f66r z papírových bloků vedle (39 lavic)
- mark 24 (jeho přesná varianta): podíl 0,2302 / 0,1100 / 0,1379 proti nule 0,2297 / 0,1040 / 0,1359, z 0,131 / 1,551 / 0,464, síla 1,00 všude; plant medián z 7,707, K1, K2 prošly → ne
- mark any: podíl 0,6536 / 0,5590 / 0,5727 proti nule 0,6527 / 0,5529 / 0,5789, z 0,187 / 1,276 / −1,107, síla 0,97 / 0,96 / 0,87; plant z 5,258, K1, K2 prošly → ne
- canon any: z 1,649 / 1,209 / 0,076, síla 0,58 / 0,92 / 0,38 → slabé / ne / slabé, nerozhodnuto; plant z 6,55 prošel
- canon 24: plant 0 míst (zapisovač vlny 2 tu variantu nevyrobí), K1 FAIL; rukopis z 1,51 / 2,02 / 1,48 bez verdiktu
- `rs_hook` vedle verdikt nemění; f66r mark any z −0,516, mark 24 −0,278, bez verdiktu
- `sh` = s|r|d|y: `y` ručně, `box.sources.CANON` ho nečte (TODO P1 kanon `sh` 4 × 3)
- → ne (I241): lavice stojí na místech (začátek slova, předpona, I218), kde se prstenec mění tak jako tak; pro hrubou sílu lavice není kotva stavu (na rozdíl od `q`)

### 28. 10. 10:33 · Gramatika tahů na q-řádcích f66r, střed jako mapa skoků, přepočet I240 a I241 pod kanonem `sh`+`y` (qline_moves, jump_map, bench_switch, icount_instruction; zápis Claude)

- qline_moves: 8 q-řádků f66r (jeho papírové bloky), gramatika „obojí, skok 2“: skóre 562, vysvětleno 66/75, z a +1,585; zisk +60,316 proti negativům +38,234 ± 11,590, z +1,905, síla 0,17; plant z ≥ 3 v 10 z 10, negativ 1 z 10 → slabé (I242)
- qline_moves vedle: nit skok 2 z +3,233, nit skok 1|2 +3,129, pravítko +0,508 / +0,377 (6 gramatik bez korekce); start z `qokar` u znaku `y` deficit 8 / 10 / 8 (jiné znaky průměr 6,44); nula b z +3,95 (s restartem na `q` +1,31)
- jump_map: spouštěč lifty `sh` proti `q` r −0,52 / −0,48 / −0,30; `q` za sebou proti nule švu 0,35 / 1,16 / 1,19×; skok `q` z 0,637 / 0,315 / −0,051 (síla 0,04 / 0,13 / 0,09), `sh` −0,398 / −1,464 / −3,055; K1 q 4,24, `sh` 4,405; `so` `dk` `ot` `pch` K1 FAIL → text skok nepotvrzuje (I243)
- bench_switch pod kanonem `sh` = s|r|d|y z `box.sources`: mark 24 z 0,571 / 1,045 / 0,162 (síla 1,00), mark any 0,233 / 1,255 / −1,359 (0,98 / 0,96 / 0,87) → ne; canon any 0,657 / 1,071 / −1,638 (0,44 / 0,78 / 0,19) → slabé (dřív nerozhodnuto); canon 24 K1 FAIL
- icount_instruction pod týmž kanonem: E a K beze změny (I239); prstenec z −1,051 / −0,503 / 3,679, síla 0,90 / 0,93 / 1,00; posun −1,76 / −1,07 / 1,647, plant kroku 0,27 FAIL → I240 verdikt stejný
- → I242 slabé, I243 slabé (sh ≠ q), I241 opraveno (canon slabé), I240 nová čísla; I238 se přepočítává (kontroly vlny 2 5/5, `data/results/2026-10-27_geo_readback2/2026-10-28_geo_readback2c_controls/geo_readback2c_controls_run.txt`)

### 28. 10. 19:37 · Vlny 2 a 3 geometrického hledání na f66r pod kanonem `sh`+`y`, síla pod kotvou a osa qonly (geo_readback2_floor, geo_readback3_floor; zápis Claude)

- vlna 2 kontroly (4c5f5ad4): 5/5; planty nad rozdanými koly nejhůř +1 142, nad podlahou + 50 nejhůř +1 092, zpět nejhůř 0,35; Timm vynechaný nejvýš −266,4; podlaha po strojích medián +12,2, 90 % +181,7, nejvýš +1 388,3
- vlna 2 f66r 2aq: G wheel 336,2 proti max 1 043,2, signs 306,7 / 298,1, lines 215,9 / 288,1; excess −707,0, nad podlahou −757,0, rank 21, kandidát 0; nejlepší `letter beak after step cipherclass T34 out alt31`, read 0,706
- vlna 2 síla 2aq pod kotvou (3 060 plantů, T + 50 = 2 122,0): A2 (kus jen `q` = prázdné slovo) „ne“ 86 / pod rozlišením 220; qonly `q` 86 / 220, qonly `piece` 86 / 220 (89fb33bb); tvar × kus: pravítko po / před / celé 0,00 / 0,01 / 0,26, nit celé 0,99
- vlna 3 kontroly (a2ab5bf4): 5/5; planty C1–C4 nad podlahou +2 253,5 / +2 839,1 / +2 082,4 / +2 529,1, zpět nejhůř 0,483; Timm vynechaný nejvýš −197,3
- vlna 3 f66r 3aq (478 656 strojů): G wheel 365,8 proti max 917,6, signs 267,6 / 319,9, lines 290,2 / 394,5; excess −551,8, nad podlahou −601,8, rank 21; nejlepší `letter beak after step icount [i from state x1] T34 out alt31`, read 0,671; na cizích plantech nejvýš +997,4 (T + 50 = 1 610,9), čtečka struktury ne
- vlna 3 síla (2 720 plantů): bez qonly „ne“ 233 / 39, qonly `q` 231 / 41, qonly `piece` 232 / 40 (332c25ec); krok rozlišen (told apart ≥ 0,8) v 271 z 272 tříd; `ecount` „ne“ 57 z 68 tříd (`q`)
- `ain` v jeho čtení f66r 1× (rodina `a` s `n` jinak `aiin`)
- → I238 (vlna 2: ne v 86 z 306 tříd, jinak slabé), I244 (vlna 3: ne v 231 z 272, jinak slabé); meze vstup na 2, pravítko = nit, kotva `q` pracovní volba, i-krok na f66r slabý

### 29. 10. 10:31 · Otočení disku podle znaku u řádku f66r (line_sign_turn, měřeno 28. 10. večer; zápis Claude, denní update)

- registrace 7d59ac5a před měřením; gramatika nit + skok 2 z I242, δ 0–67, 32 řádků, 287 slov (jeho čtení, papírové bloky)
- kontrola: plant z ≥ 3 v 10 z 10 (medián 5,58, 3,45 až 6,72), negativ 0 z 10 (medián 0,09) → prošla
- f66r: 12|34 z −0,23 (síla 0,05), 1|234 +0,09, 123|4 +1,44; `qokar` přesunutý jinam −0,55 až +1,30
- řádky se znakem `y`: nejlepší δ 49 / 64 / 58 / 0, společné δ 60; ř. 5 nejlíp δ 64 = −21° (`oteeody` pod `qokar`)
- blok (RemoteFox 29. 10.: slovo sloupce jako nastavení bloku), dopočet z tabulky po řádcích 12|34: průměrná vzdálenost nejlepších δ v bloku 10,95 proti 12,88 ± 1,98 při blocích rozdaných, z −0,98 (controller −0,95, jiný los nuly)
- → I245 slabé, v praxi ne; slovo sloupce jako nastavení bloku jen náznak; otáčen jen vnitřní disk (který disk nese klíč řádku a který stránky, otevřené)

### 29. 10. 14:41 · Vlna 2 geometrického hledání se vstupem na prstenci 4 (geo_readback2 `--space 2aq4`, geo_readback2_floor; zápis Claude)

- prostor 2aq4: 291 600 strojů v 1 674 dávkách, písmeno na abecedě prstence 4 (17 jednoznakových znaků na 30 položkách), kotva `q`, kanon `sh`+`y`, jeho čtení f66r; pravidlo 57d4336c registrované před měřením
- kontroly 5/5: planty nad rozdanými koly nejhůř +203,4, nad podlahou + 50 +571,3 / +153,5 / +718,6, zpět nejhůř 0,365; Timm vynechaný nejvýš −275,5
- f66r 2aq4: G wheel 238,1 proti max 755,1, signs 219,6 / 290,5, lines 194,6 / 271,2; excess −517,0, nad podlahou −567,0, rank 21, kandidát 0; nejlepší `letter ruler after step cipherclass T4 in 4 out alt31`, read 0,95; předpověď „f66r uvnitř nul“ sedí
- síla pod kotvou (2 520 plantů, T + 50 = 1 379,3): qonly `q` i `piece` „ne“ 11 / pod rozlišením 241 (10 z 11 jednotka `verbose`); tvar × kus: pravítko po / před / celé 0,00 / 0,00 / 0,14, nit celé 0,89, zobáček celé 1,00; od vstupu 2 rozlišeno v 248 z 252 tříd (planty 2 495 z 2 520)
- srovnání se vstupem na řadě (I238, `data/results/2026-10-27_geo_readback2/2026-10-28_geo_readback2d/geo_readback2d_run.txt`): −707 / −757, „ne“ 86 z 306, planty nad podlahou +1 092 až +1 947
- → I246 slabé (vstup 4 ve vlně 2: „ne“ jen v 11 z 252 tříd); vlna 3 se vstupem 4 (3aq4) běží; T120 otevřená

### 29. 10. 19:00 · Vlna 3 geometrického hledání se vstupem na prstenci 4 (geo_readback3 `--space 3aq4`, geo_readback3_floor `--space 3aq4`; zápis Claude)

- prostor 3aq4: bloky 2aq4 × 16 kroků (počet `i` / `e`), 516 672 strojů v 2 968 dávkách, písmeno na abecedě prstence 4, kotva `q`, kanon `sh`+`y`, jeho čtení f66r; pravidlo bd3ea022 registrované před měřením; měřeno v 4b0d4f5d
- kontroly 5/5: planty nad rozdanými koly nejhůř +1 464, nad podlahou + 50 +1 444,6 / +1 413,7 / +1 628,6 / +1 645,5, zpět nejhůř 0,729; Timm vynechaný nejvýš −408,9; dvojčata se vstupem 2 všechna rozlišena (C3 vstupem 2 `qokar` nevybere)
- f66r 3aq4: G wheel 307,3 proti max 805,9, signs 200,8 / 288,2, lines 214,5 / 336,5; excess −498,6, nad podlahou −548,6, rank 21, kandidát 0; nejlepší `letter beak after step ecount [e from place x17] T34 in 4 out alt13`, read 0,88, od klíče bez kroku odstup −20,8; předpověď „f66r inside the nulls in most classes“ sedí
- síla pod kotvou (2 240 plantů, T + 50 = 1 280,1): qonly `q` i `piece` „ne“ 67 (`letter` 15, `verbose` 52) / pod rozlišením 157; pravítko klik 1 po / před / celé 0,12 / 0,07 / 0,69, klik 17 0,14 / 0,10 / 0,65, nit 0,99 až 1,00; read back medián 0,74; od vstupu 2 rozlišeno ve 224 z 224 tříd (planty 2 240 z 2 240); verdikt krabičky weak (síla nedeklarovaná)
- srovnání: vlna 2 vstup 4 (I246) −517 / −567, „ne“ 11 z 252; vlna 3 vstup 2 (I244) −551,8 / −601,8, „ne“ 231 z 272
- → I247 slabé (vstup 4 ve vlně 3: „ne“ v 67 z 224 tříd); vstup 4 má obě vlny hotové, f66r ve všech v nulách; T120 otevřená (pod rozlišením 241 / 157 tříd)
