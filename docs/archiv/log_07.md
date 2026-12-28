### 9. 10. 17:02 · Znak dvanáctého místa řady kola jinde v knize: znak `192` přepisu (`scripts/f57v_sign_192_figure.py`, `data/f57v_sign_192_figure_run.txt`; hlavní relace 9. 10. 2026; našla kopie na pozadí při čtení dokumentů)

- přepis má `@192;` čtyřikrát: `f49v.21` a `f49v.35` (popisky, sloupec znaků), `f1r.19` (`@192;chy`, páté slovo), `f72r3.6` (`oto@192;aiin`, popisek)
- výřezy: f49v z většího skenu u řádků 22 a 36 (rámečky řádků 728, 1364 až 1784, 1487 a 785, 2035 až 2624, 2164), f1r řádek 19 (567, 2147 až 2481, 2258) a páté slovo zvětšené (rámeček slova odhadem od oka); f72r3 nemá rámečky řádků, nekresleno
- na f49v je před oběma řádky tvar dvojky jako na dvanáctém místě řady; na f1r začíná slovo znakem se smyčkou nahoře, tahem šikmo doleva dolů a patkou
- FAKTA E22 už má „otazník“ (4. místo) a „dvojku“ (12. místo) jako dva tvary, které kruh i sloupec f49v rozlišují
- → odstavec a obrázek v oddílu „Geometrie kola“; hledání strojem z 8. 10. (`f57v_sign_search.py`) bylo zbytečné, odpověď byla v E22 a v přepisu

### 9. 10. 20:45 · Znaky sloupce f66r po dvojicích, večer 9. 10. 2026 (pokus 16; relace voynich-f0)

- RemoteFox: znaky před řádky jsou páry nastavení; trojice (`qor`: `y d o`, `ykeol`: `x air d`) vznikly přiřazením podle nejbližší výšky
- `scripts/f66r_sign_pairs.py`: 34 znaků, stranou 7. (`o`, vmáčknuté před druhý odstavec), 18. (`o`) a 25. (`t`), oba bez řádku; 15 dvojic a jeden znak navíc; prvních 13 dvojic má slovo sloupce ve své výšce (vůle 30 bodů), `qolsa` leží mezi dvojicemi `t o` a `x p`, `raral` u posledního `d`
- dva znaky dvojice spolu na kole (vedle sebe na prstenci, na jednom paprsku, naproti přes střed do 3°): 12 z 15; rozdané znovu průměrně 10,69, dvanáct a víc 618krát z 2000
- `s` `sh` mezi dvanácti není a je na hraně míry: `s` čtvrtého prstence má střed na 24,2° (22,4° až 26,0°), `sh` třetího na 201,2° (198,9° až 203,4°), středy dělí 177,0°; čára ze středu `s` končí 0,8° za krajem `sh`, čára z počátku `s` (22,4° → 202,4°) ho trefí (pozorování RemoteFox z pokusu 7 platí)
- srovnání vlastního optického přepisu RemoteFox (`papir_prepis.txt`, 13 řádků) se ZL: tři místa, kde sken dává za pravdu ZL (chybějící `chedy` v řádku 4, opraveno; `qokeeody` na začátku řádku 5; slovo `saly` ve výšce znaku `sh`), u `saly` ale platí čtení po dvojicích (`d`, `sh`)
- tabulka k tisku: `scripts/paper_transcript_pdf.py` → `papir_prepis.pdf` (A4 na šířku, komentáře tmavě šedě)
- → sloupec se čte po dvou; co dvojice nastavuje, se neví

### 9. 10. 20:59 · Čtení kola: značka `g` vnějšího prstence je `m` (`scripts/f57v_reading.py`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: „oprav / přegeneruj ten kruh + všechny obrázky v analýze kruhu a přidružené; není tam g, místo toho je m + scripty“
- `READ[("prstenec1", "g")] = "m"`: položka 12 vnějšího prstence, 11,60° až 13,90°, za `soefchees` a `l`; střed už četl `otodaram` (přepis `otodara[g:m]`)
- jiné `g` na kole není; `m` stojí v řadě sedmnácti na osmém místě
- znovu puštěno 48 skriptů, které čtou přes `joined()`, `in_pieces()` nebo kreslí přes `overlaid()`, a `f57v_drawing`; všechny doběhly, výpisy šly do pracovní složky a porovnaly se s uloženými
- výpisy stejné: 23; liší se jen znakem `g` → `m`: 5 (`f57v_ring1_gaps`, `f57v_ring1_start`, `f66r_letter_play`, `f66r_rewrite_rules`, `theory_page_figures`); liší se víc: 19, protože uložené výpisy nesou ještě `sa` `l` `y` a `a` čtvrtého prstence
- přepsáno šest výpisů: pět výše a `f66r_wheel_parts` (patří k překreslenému obrázku; `y` na kole 5krát místo 4, `a` jednou místo dvakrát, čar by bylo 114 místo 106)
- obrázky: 22 v `images/teorie/` (19 se liší jen v rámečku 22 × 26 bodů kolem popisku, 240 až 289 bodů), `images/cisla/f57v_prepis.svg`, `images/teorie/f57v_kolo_prepis.svg`, `tools/f57v_kolo/` (stránka, `prstenec1.svg`, `prstenec1_popisky.svg`)
- `scripts/scribe_transitions.py`: `MARK_PAIRS` má `l m` místo `l g`; jeho 29 tabulek v `images/spojeni/` a výpis jsem nechala ze starého čtení (liší se i čtením `y`, velikosti tabulek čtvrtého prstence se mění)
- osm skriptů čte `data/f57v_prstence.tsv` přímo (`f57v_mark_pairs`, `f57v_marks_seam`, `f57v_items`, `f57v_device`, `f57v_wheel`, `wheel_alphabet`, `owed_tests`, `ring_strips`): `g` v nich zůstává
- → kolo je bez `g`; měření nad dvojicí `l g` (I37, I76, I87) přeměřená nejsou

### 9. 10. 21:10 · Dvě hypotézy RemoteFox o znacích textu a písmo textu proti kolu, večer 9. 10. 2026 (pokus 17; relace voynich-f0)

- hypotéza 1: `cth`, `ckh`, `cph`, `cfh` nejsou na kole, takže jsou to složeniny; hypotéza 2: `ain`, `air`, `aiin`, `aiir` je jeden znak, proto je `aiin` na kole
- `scripts/f66r_compound_signs.py`: čtyři prstence 185 položek, složený znak v žádné; na listu f57v jen `ocfhor` (lokus 13, paprsek); vysoký znak vedle lavice: `soefchees`, `pchchy`, `shkeal` (1. prstenec), `ofchey`, `tchor` (3.)
- řádky f66r: 18 slov se složeným znakem, 16 různých; rozepsané jako vysoký znak a lavice je slovem knihy 8 ze 16, lavice a vysoký znak 2, `e`, vysoký znak, `e` 5
- kniha: `ckh` 898, `cth` 923, `cph` 211, `cfh` 74 (2106); 2095 slov, 647 druhů; rozepsané tvary, které kniha píše jinde: vysoký znak a lavice 71 % slov (34 % druhů), lavice a vysoký znak 36 % (8 %), `e`, vysoký, `e` 34 % (8 %), vysoký a `sh` 52 % (15 %), vysoký znak sám 74 % (40 %), `o`, vysoký, `o` 13 % (4 %): míra odměňuje krátké tvary a díly neurčí
- slova začínající `e` 137, složeným znakem 822; `cthor` 43 / `tchor` 22, `cthy` 103 / `tchy` 28, `ckhy` 35 / `kchy` 36, `chckhy` 141 / `chkchy` 6
- čtvrtý prstenec od začátku: 27 položek, 25 jednotlivých znaků, `aiin` a `ar`, pak `dar`; sloupec znaků f66r: 34, jediná delší položka `air` (11.)
- samotná slova v knize: `aiin` 504, `ar` 403, `ain` 113, `air` 84, `aiir` 29, `aiiin` 47; některý z `ain`/`air`/`aiin`/`aiir` má 6374 slov z 39 026
- písmo textu (170 037 znaků) proti samostatným položkám kola: má je 69 % (bez `a` 59,9 %); nemá `e` 12,0 %, `n` a čárky 7,9 %, `ch` 6,5 %, `q` 3,2 %, složené 1,2 %; `a` (8,7 %) jen jednou v 1. prstenci před samotným `r`
- obrázky `images/teorie/f66r_slozene_znaky.jpg` (všech 18 slov listu, `c` a vysoké znaky řady, `tchor`, `ofchey`, `pchchy`, `soefchees`, `ocfhor okear`) a `f66r_aiin_jeden_znak.jpg` (`aiin` a `ar` ve 4. prstenci, `aiin` ve 3., `air` ve sloupci listu): `scripts/f66r_compound_signs_figure.py`
- po změně čtení `g` → `m` (voynich-13, `f660bd9`): moje výpisy stejné; tři obrázky od nočních agentů přegenerované z kopií jejich skriptů ve scratchpadu, liší se jen popiskem `l m` (`f57v_ctyri_radky_jedne_tabulky.jpg`, `f57v_stred_dvojcata.jpg`, `f57v_y_pres_stred.jpg`); archiv `data/kolo_pomucka_2026-10-09` zůstal, jak byl
- → rámečky v `remotefox_analyza_kola.md` (list f66r), pokus 17 na pracovní stránce

### 9. 10. 21:59 · Kapitola „Sémantické teorie“ v analýze kola: `v` jako šipka a jako proměnná (`scripts/f57v_v_arrows_figure.py`, `data/f57v_v_arrows_figure_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: podkapitola semantické teorie, pod ní „v jako šipka“ s relevantními teoriemi a obrázkem (zakroužkovat všechna samostatně stojící `v`, nad ně šipku z kola ven, skrz ně čáru ze středu); další: „v jako proměnná“, všechny páry `v` `r` a podobné, hypotéza „něco jako `?` nebo `*` v regexu“; na konci části o kole
- `v` na kole 14; samostatně 8 (4 značky, 4 místa řady); v položce o dvou znacích 6 (`vs`, `vo`, 4× `169v`)
- co čára protne dál od středu: `v` 1. prstence 309,1°: `dairal` (7,9° vedle jeho středu na 317°); 1. prstenec 196,3°: nic; 3. prstenec 294,0°: `c` řady, `sher`; 4. prstenec 307,1°: `daiin`, mezera řady, mezera 1. prstence; řada 329,8° / 65,2° / 155,0° / 235,5°: `soeos`, `ofol`, `pchchy`, `okal`
- sousedé: `saiin` `v` `saly`; `soeos` `vs` `ar`; `karody` `v` `r`; řada `r` `v` `x`; `f` nebo `p`, `169v`, `t`; `deeodal` `vo` `tchor`; `daro` `v` `daiin` (přes nakreslenou čáru); `o` `v` `l`
- slov prstenců 1, 3 a 4: 55; končí na `s` 8, na `r` 10, na `o` 2, na `l` 11; začíná na `s` 6, na `r` 1, na `o` 15, na `l` 1
- všechny prstence jsou psané hlavami písmen od středu, takže špičkou ven míří každé `v`
- `theory_page_figures.overlaid` má nepovinnou velikost obrázku (výřezy jsou z plného rozlišení skenu)
- → hypotézy a obrázky, žádná nula; tvar `v` porovnán jen od oka

### 9. 10. 22:02 · Čím je psané kolo samo: první pohled, večer 9. 10. 2026 (relace voynich-f0)

- otázka RemoteFox: pokud je celý text šifrovaný, čím je šifrovaná šifrovací pomůcka; nejsou slova na ní nešifrovaná, nebo šifrovaná stejně jako popisky
- `scripts/f57v_words_among_kinds.py`: 65 slov kola (prstenec 1 30, prstenec 3 18, prstenec 4 7, střed 9, vně 1) proti 2000 kusům o stejném počtu slov za sebou z každého druhu; druhy mimo f57v, jak je psán, bez slov se vzácným znakem: text ruky 1 10 246 slov, text ostatních rukou 24 144, popisky 1 115 (ruka 1 260), kruhy a paprsky 2 470; slovo kusu se jinde počítá bez kusu samého
- celé kolo: nikde jinde 0,37 (text ruky 1 0,06 / 0,14 / 0,23 při 5 %, středu a 95 %; ostatní ruce 0,05 / 0,11 / 0,22; popisky 0,15 / 0,37 / 0,49; popisky ruky 1 0,35 / 0,46 / 0,55; kruhy 0,11 / 0,18 / 0,31); jinde víc než pětkrát 0,46 (text 0,58 až 0,83 a 0,60 až 0,89; popisky 0,29 až 0,66; kruhy 0,49 až 0,77); jedno slovo vzorce 0,57 (text 0,66 až 0,91 a 0,60 až 0,83; popisky 0,32 až 0,80; kruhy 0,51 až 0,78); začíná na `q` 0,02 (text ruky 1 střed 0,09, ostatní 0,15; popisky a kruhy 0,00 až 0,08); začíná na `o` 0,34; znaků na slovo 4,85
- střed (9 slov): nikde jinde 0,78; znaků na slovo 7,11 (popisky 2,78 / 5,11 / 6,22, popisky ruky 1 do 6,56, text do 5,56); jedno slovo vzorce 0,33
- čtvrtý prstenec (7 slov): nikde jinde 0,00, ale kus sedmi slov textu má při 5 % taky 0,00: sedm slov nic nerozliší
- obrázek `images/teorie/f57v_slova_jinde.jpg` (`scripts/f57v_words_elsewhere_figure.py`): 30 slov jinde víc než pětkrát, 11 nejvýš pětkrát, 24 nikde; počítáno jako tabulky stránky (`f57v_words.lines_elsewhere`)
- meze: bez zasazené kontroly, jedna podoba textu, míry vybrané mnou; měření s kontrolami a ve všech podobách dělá workflow `kolo-cim-je-psane`
- → oddíl „Čím je psané kolo samo“ v kapitole „Sémantické teorie“ stránky analýzy kola (kapitolu založila relace voynich-13)

### 9. 10. 22:20 · Oprava oddílu „`v` jako šipka“: `v` v páru se znakem šipka není (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- oprava téhož večera (RemoteFox: „říkal jsem ať ty párový r neuvažuješ“): `v` v páru se znakem není šipka; `vs` a `v` před `r` mají oranžový kroužek s otazníkem, bez čáry a šipky (`PAIRED`); samostatně stojících `v` je 7 (3 značky, 4 místa řady), všechny tři značky u začátku prstenců (294,0°, 307,1°, 309,1°)
- důvod hypotézy připsán na začátek oddílu: `v` je v celém rukopisu použité jen na tomhle kole

### 9. 10. 22:34 · Úpravy kapitoly „Sémantické teorie“ podle RemoteFox: `vo` s otazníkem, `dairal` jako vsuvka zvlášť, proměnná jen v párech (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026)

- `vo` třetího prstence má oranžový kroužek s otazníkem jako `vs` a `v` před `r` (`PAIRED`); čtyřikrát `169v` označené není, je zmíněné pod obrázkem
- `dairal` jako vsuvka: vlastní oddíl s rámečkem a obrázkem `images/teorie/f57v_dairal_vsuvka.jpg` (začátek prvního prstence postavený svisle, rámeček kolem `dairal`, kroužek kolem `v`, šipka od slova k `v`)
- inkoust `dairal` leží mezi 309,5° a 316,9°, 1 198 až 1 272 bodů od středu (čteno ze skenu od oka); `v` pod ním na 309,1°, tedy pod prvním znakem slova
- oprava mého údaje výš: `f57v_drawing.OUTSIDE` má 317°, to je konec slova, ne jeho střed; věta „čára jde 7,9° vedle středu toho slova“ byla špatně a ze stránky je pryč
- „`v` jako proměnná“: jen tři páry (`soeos` `vs` `ar`; `karody` `v` `r` `okeey`; `deeodal` `vo` `tchor`), výřezy samostatných `v` a `169v` vynechány; za `v` znaky `s`, `r`, `o`
- ze stránky pryč: bod o špičatějším `v` pod `dairal`, odstavec „Meze“ u šipky, odstavec o tvaru `v` od oka

### 9. 10. 22:51 · Rodina znaku `a`: `a` s čárkami a koncem jako jeden znak (`scripts/a_family.py`, `data/a_family_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: „aiin a ain jsou s vysokou pravděpodobností taky samostatné znaky, to samé air a aiir“; `ar` na čtvrtém prstenci kola „skoro jak jeden znak“; „tohle dej někam jako teorii + tuhle tabulku, do gramatiky“
- text, jak je psán, všechny druhy míst: 38 718 slov, `a` 14 715; v tabulce (0 až 3 čárky × `n`, `r`, `l`, `m`) 14 174, tedy 96,3 %
- `n`: `an` 121, `ain` 1 689, `aiin` 3 937, `aiiin` 121; `r`: `ar` 3 447, `air` 595, `aiir` 131, `aiiir` 2; `l`: `al` 3 219, `ail` 32, `aiil` 13, `aiiil` 4; `m`: `am` 806, `aim` 47, `aiim` 10
- mimo tabulku 541: `s` 89, konec slova 82, `d` 53, `k` 38, `ik` 22, `g` 21, `is` 21, `y` 17
- ostatních pět podob (očištěný, opatrně a volně rozdělený, samostatná slova, bucket): `a` 14 512, v tabulce 14 079 až 14 080 (97,0 %)
- končí slovo / slovo samo: `aiin` 3 892 / 504, `ar` 2 790 / 403, `al` 2 109 / 261, `ain` 1 661 / 113, `am` 777 / 86, `air` 473 / 84, `aiir` 117 / 29, `an` 117 / 5, `aiiin` 119 / 47
- běhy `i`: 7 147, za `a` 6 750 (94,4 %); `n` 6 153: za `ii` 4 131, za `i` 1 718, za `iii` 166, za `a` 121; `r` 7 558, v tabulce 55,2 %; `l` 10 609, v tabulce 30,8 %; `m` 1 064, v tabulce 81,1 % (za `o` 173)
- čtyři nejčastější pokračování: `a` 83,5 % (`iin`, `r`, `l`, `in`), `o` 72,2 % (`k`, `l`, `t`, `r`); slovo končí `a` 82krát (0,6 %), `o` 1 342krát (5,3 %)
- po rukou v tabulce: 94,6 / 97,4 / 97,3 / 94,0 / 94,1 %; podíl `ain` z `ain` + `aiin`: 16 / 39 / 36 / 14 / 18 %
- čísla z rozhovoru (14 829 `a`, 14 231 v tabulce) byla z jednorázového čtení přepisu včetně nečitelných slov; platí čísla výpisu
- → teorie s tabulkou na `docs/gramatika/rodina_a.md`, FAKTA P52; počítání bez nuly a kontroly

### 9. 10. 23:16 · `v` v páru čtené jako zkažené `a` (`scripts/f57v_v_arrows_figure.py`, `data/f57v_v_arrows_figure_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: u „v jako proměnná“ přidat teorii, že to může být zmršené `a`; u `vs ar` by se nabízelo spíš `as ar`
- kniha, jak je psána, všechny druhy míst, 38 718 slov: `as` samo 11krát, končí slovo 65krát; `ar` samo 403krát, končí slovo 2 790krát; `ao` samo 0krát, končí slovo jednou
- na kole jako položka: `ar` v prvním a čtvrtém prstenci, `as` a `ao` nikde
- → druhý rámeček v oddílu „`v` jako proměnná“ s tabulkou; tvar jen od oka z výřezu
- týž commit: v oddílu „Dvě hypotézy o znacích textu“ stránky analýzy kola mají obě hypotézy a společná část vlastní nadpisy (RemoteFox: rámečku o `ain` / `air` / `aiin` / `aiir` dát nadpis); odkaz ze stránky rodiny `a` míří na ten nadpis

### 9. 10. 23:22 · Přepis u `v` čtvrtého prstence váhá: `[v:a]` (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026, upozornění pomocného agenta, pokyn RemoteFox „tohle asi zmínit“)

- `f57v.5` v přepisu začíná `o.[v:a].l.r.m.aiin`; projekt bere první čtení, `v`; jiné `v` kola druhé čtení nemá
- je to zelené `v` na 307,1°, jedno ze tří samostatných značek u začátku prstenců
- výřez `images/teorie/f57v_v_ctvrty_prstenec.jpg` (začátek čtvrtého prstence od `o` po `aiin`, třikrát zvětšeno): znak je oblouček otevřený dolů bez smyčky, `a` v `aiin` smyčku má; čteno od oka
- → zmínka v oddílech „`v` jako šipka“ a „`v` jako proměnná“

### 10. 10. 00:24 · Prázdné pásy kola f57v a dvě doložené pomůcky bez druhého kola (`scripts/f57v_empty_bands.py`, `scripts/f57v_empty_bands_figure.py`, `scripts/f57v_row_folded_figure.py`; relace voynich-f0, 10. 10. 2026; otázka RemoteFox „je možné, že nám jedno dešifrovací kolo chybí? proč jsou mezi těma kruhama se znaky na kole mezery?“)

- osm kružnic proložených zvlášť: středy do 6,4 bodu od sebe, poloměry 514,1 / 600,5 / 678,4 / 781,6 / 871,8 / 972,0 / 1068,9 / 1181,1
- sedm pásů od středu: 4. prstenec 86,5 (inkoust 12,47 % plochy), prázdný 77,9 (0,69 %), 3. prstenec 103,2 (10,61 %), prázdný 90,2 (0,49 %), řada 100,2 (9,28 %), prázdný 96,9 (0,87 %), 1. prstenec 112,2 (9,49 %)
- prázdné pásy narovnané dokola se zvednutým kontrastem: jen prosvítající rostlina z f57r a smyčky vysokých znaků z pásu pod nimi; žádné písmo, tečky ani čárky
- 25 dalších kruhových kreseb s psanými prstenci (ruce 4 a 2), jedna výseč 26° z každé: mezi psanými prstenci postavy, hvězdy a popisky, nebo prstence těsně na sobě; f68v3 má prázdná pole mezi rameny spirály
- sloupec znaků f66r jako proužek: 34 znaků, rozteč 68 bodů, stočený 2 275 bodů; obvody prázdných pásů 4 018 / 5 195 / 6 412, pásu řady 5 793; listy jsou na skenech vysoké 3 633 a 3 551 bodů
- čtvrtý prstenec: 35 položek proti 68 řady; mezi 28 samostatnými znaky má znak 15 ze 17 míst řady, chybí 169 a 172
- přeložená řada (místo proti místu přes deváté): `o` 172, `l` `c`, `d` `y`, `r` 171, `v` 170, `x` `r?`, `k` `t`, `m` 169v; podobné tvary jen `d` `y` a `k` `t`
- protějšky spolu jinde: dvojice znaků před řádky f66r 2 z 15 (`y d`, `o 172`; rozdané znovu 0,66, dvě a víc 263krát z 2000); sousedé čtvrtého prstence 2 z 29 (`r 171`, `d y`; 656krát z 2000); značky prvního a třetího prstence 0 z 12 a 0 z 5
- prameny z rešerše agentů (workflow `kolo-cim-je-psane`), obě místa čtena v OCR tisku: Meister 1906, s. 18, kuriální návod 15. století, sedmnáct písmen pozpátku pod sebe a vlastní znak za prostřední; s. 40 až 42, kotouč kurie za Pavla III. podle G. B. Argentiho, čísla 2 až 9 třikrát dokola rozlišená tečkami, číslo nastavení psané před text („3 Ettnidgh…“)
- → pokusy 18 a 19 v kapitole „Kolo je dešifrovací pomůcka“ pracovní stránky; obrázky `images/teorie/f57v_prazdne_pasy.jpg`, `f57v_prazdne_pasy_dokola.jpg`, `kruhy_knihy_vysece.jpg`, `f57v_rada_prelozena.jpg`, `kotouc_kurie_meister1906.jpg`
- `scripts/f66r_sign_pairs.py`: párování sloupce vytažené do funkce `column_pairs`, výpis beze změny

### 10. 10. 00:38 · Čím je psané kolo samo: výsledek šesti agentů (workflow `kolo-cim-je-psane`; relace voynich-f0, zápis kopie na pozadí, 10. 10. 2026; otázka RemoteFox z 9. 10. večer „čím je šifrovaná šifrovací pomůcka?“)

- tři hledači (druh textu, stavba slov, historie pomůcek) a ke každému oponent; verdikty oponentů: druh 2 drží, 5 oslabené, 2 vyvrácené z 9; stavba 5 drží, 9 oslabené ze 14; historie 4 drží, 8 oslabené, 2 vyvrácené ze 14; na stránky jde znění oponentů
- druh: 41 z 65 slov kola přímo slova knihy; 24 vlastních má věrohodnost dvojic znaků −3,322 (slova psaná jednou: odstavce ruky 1 −3,286, popisky ruky 1 −3,337, ruky 4 −3,191; zamíchaná −5,7 až −6,3; cizí −7,125)
- druh: od odstavců rukou 1, 2, 3 kolo 1,06 až 1,72 bitu na slovo, tak daleko 0 z 300 kusů v pěti podobách; se stejně vzácnými slovy 0,0 % (tři prstence nejvýš 1,0 %); ruka 5 0,0 %
- druh: odstavce ruky 4 (544 slov, 10 stránek s kruhy) hledačka mezi třídami neměla; s nimi tři prstence řečeny jako ony ve 3 / 4 / 5 podobách z 5 (čtenář všech rysů / tvaru / dvojic znaků); celé kolo tak daleko jako 22,3 / 12,0 / 0,0 / 20,0 / 21,3 % jejich kusů
- druh: stranu popisku dělá střed (náskok celku 53 bitů, střed sám 73); střed 7 slov z 9 na `o`, žádné s lavicí; 4 z 9 nápisů řetízky (stejně dlouhé popisky 17,2 a 30,8 % devític, odstavce ruky 1 4,0 %, kruhy 3,5 %)
- druh, vyvráceno: „ruka se mezi druhy nepřenáší“ (čtenář tvaru 72 až 81 %), „tvar posledního slova řádku“ (stejně čteno 37 až 54 % kusů běžného textu ruky 4)
- stavba: model sousedních glyfů 3,390 bitu na krok; stejně nebo výš 11,9 / 66,9 / 32,2 / 39,9 % losů (odstavce / popisky / kruhy / ruka 1); čtvrtina přeházených slov poznána v 91 až 95 %; latina znak za znak (Egerton 747, 7,26 bitu) při desetině slov v 62 až 66 %, při čtvrtině v 96 až 98 %
- stavba: z řady sedmnácti 58,9 % glyfů slov kola; vlastních slov prstence 34,0 % (odstavce 14,6 %, kruhy 24,0 až 25,5 %, popisky 38,5 %)
- stavba: slovo, které kniha nemá, před skupinou značek 12 z 21 (rozdání 7,35; 0,5 %; uvnitř čtvrtiny 2,4 %; po opravě na 16 pohledů 3,5 %), za ní 9 z 21 (24,6 %), aspoň z jedné strany 15 ze 17 (2,7 %); s `vs`, `ar`, `yf`, `vo` jako slovy 9 z 18 (17,4 %), v dělení přepisu 9 z 20 (23,0 %)
- stavba: dvojice sousedů 31 + 21 + 9, stejné pořadí tříd jen `okal` `okal`, stálý posun 0, značky jako klíč −1 / −2 / −5; zasazená čtvrtina poznána v 79 až 100 %; podoba sousedů 11,34 proti 8,73 (2,0 %, po opravě 4,3 %)
- korpus: kus `d` opatrného řezu jen díky f57v (9 z 98 proti 4 z 93, práh 5 %); 118 řádků z 38 540 a `vor`; druhý počet 115 z 37 975, 101 kusů místo 102
- historie: klíče kanceláří otevřeně a v úschově; Fontana BSB Cod. icon. 242 f. 1r řada 21 znaků šifry bez latinky; Trithemius, Steganographia III, klíč i ukázky šifrou; Mantova 1401 abeceda pozpátku pod sebou; milánský nomenklátor s obyčejnými slovy na straně šifry; kuriální návod se 17 písmeny a kotouč kurie jsou v pokusu 19
- archiv `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/`: 133 souborů, 5,6 MB (skripty, výpisy, poznámky, `vysledek.json`, tři obrázky z dat projektu); nevzato: `stazene/` a texty vytažené z cizích článků, obrázky z článků a ze skenů knihoven, mezipaměti, 42 prázdných souborů, 23 kopií výpisů do bajtu stejných s původními
- → oddíl „Čím je psané kolo samo“ na stránce analýzy kola přepsaný podle měření (teorie v rámečku, oprava prvního pohledu, co platí, co je slabé, co padlo, co testy nevidí, prameny); obrázky `images/teorie/f57v_slova_kola_a_neslova.png` a `f57v_vlastni_slova_u_znacek.jpg`; `remotefox_analyza_kola_pokusy.md` dva zápisy a deník; `docs/FACTS.md` I88, I89 a dvě odrážky v oddílu J; `TODO.md` dva body
- obrázek hledačky `druh/kolo_druh.png` na stránku nešel: nemá třídu odstavců ruky 4, která závěr změnila

### 10. 10. 01:03 · Kresba v levém dolním rohu f66r: ležící postava, dva kruhy a válec (`scripts/f66r_corner_drawing_figure.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „pro chybějící kolo mluví ten obrázek dole naproti. je to ležící člověk, a u něj dvě kola a nějaký hrnec nebo něco“)

- poznámka v přepisu (ZL3b-n, hlavička f66r): „a picture of a woman lying down (dead?). To the left of the woman are two circles and a cylinder. Above her are four words in Voynich text. To the far left are four words in a different hand and a different alphabet.“
- rozsah inkoustu na skenu: menší kruh 51 × 55 bodů, větší 72 × 62, válec 77 × 82; menší kruh 0,71 většího, válec 1,07 většího kruhu
- menší kruh: tenký obrys, uvnitř tečky; větší: silný obrys, uvnitř čárky; hrdlo válce vybarvené okrově
- popisek nad postavou: `otcheo,daiin chty ykees,cheg` (lokus f66r.82)
- znak „jako dvojka na boku“ vpravo dole, o kterém přepis taky píše: na skenu leží na listu pod ustřiženým rohem f66, ne na f66r; neřešeno
- → obrázek `images/teorie/f66r_kresba_dole.jpg` a odrážky v pokusu 20

### 10. 10. 01:03 · Kolo f57v jako dvě kola po dvou pásech (`scripts/f57v_two_wheels.py`; relace voynich-f0, 10. 10. 2026; RemoteFox nad kresbou f66r: „to jsou dvě kola… dva pásy po dvou, nikoliv pět nebo čtyři… abeceda je tam 2x, 4x v kruhu 2 a 1x v kruhu 4… nemá smysl posouvat cokoliv dalšího… jeden ten kruh je menší než druhý“)

- řez v prázdném pásu: mezi 4. a 3. prstencem dá vnitřní kolo 0,51 až 0,57 vnějšího (středem 0,54), mezi 3. prstencem a řadou 0,66 až 0,74 (0,70), mezi řadou a 1. prstencem 0,82 až 0,90 (0,86); kresba f66r: kruhy 51 a 72 bodů, menší 0,71 většího
- vnější kolo: 1. prstenec 51 položek, řada 68; vnitřní: 3. prstenec 31, 4. prstenec 35
- vnitřní kolo jako pevná tabulka (položka 4. prstence a co má nad sebou 3. prstenec): ve výpisu; okem `dar` pod `deeodal`, `teodar` pod `tchor`, `l` pod `lkeeol`, `s` `y` nad `ar` `o`
- vnitřní kolo (3. a 4. prstenec a střed) otáčené vcelku po 0,5°, stejná položka proti stejné na jednom paprsku přes obě kola: medián 3, 95 % 6, nejvíc 8; nakreslená poloha 5 (`l`, `r`, `y`, `d` 4. prstence pod řadou, `d` pod `d` 1. prstence); osm při 253,5° a při 309,0° až 310,5°
- zobáčky: `v` 4. prstence pod `v` řady při 21,0° až 24,5°, 116,5° až 120,0°, 206,0° až 209,5°, 286,5° až 290,0°; `vo` a `v` 3. prstence pod `v` a 169v řady naráz při 61,0°, 154,5° až 155,0°, 247,0° až 248,5°; nejblíž jsou si na 34,5°
- → pokus 20 v kapitole „Kolo je dešifrovací pomůcka“; obrázek `images/teorie/f57v_dve_kola.jpg`; polohy z pokusů 5, 6 a 15 (prstence točené zvlášť) pod touhle hypotézou neplatí tak, jak jsou zapsané
- → táž hypotéza s třemi obrázky i jako oddíl „Kolo jako dvě kola po dvou pásech“ v kapitole Sémantické teorie stránky analýzy kola (RemoteFox: „dala jsi do analýzy? kapitola sémantická analýza co tam už je“)

### 10. 10. 01:42 · Hra na dvou kolech: srovnané `y` a `o` a co stojí pod znaky řady (`scripts/f57v_aligned_pair.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „hackni to teď… srovnáš písmena, dekonstruuješ slova a skáčeš po segmentech“, „xmy dar lvk mi vypadlo z prvních 3 slov u rary/y“)

- `y` 4. prstence pod `o` řady a `o` pod `y` naráz: vnitřní kolo o 21,0° až 24,0°, 105,5° až 110,0°, 189,5° až 191,5° a 194,0°, 292,0° až 292,5°
- při 22,5° pod `f`/`p` řady ve 4. prstenci `m`, `l`, `y`, `sheky`; pod `t` `aiin`, mezera, `dar`, mezera; pod `d` mezera, mezera, `t`, `otodal`, ve 3. prstenci `lkeeol` (a do 3° `v` a `k`); celá tabulka 17 × 4 ve výpisu
- míst řady s celým slovem 4. prstence pod sebou: 14 při tomhle natočení; přes všechna natočení medián 15, rozsah 12 až 17
- `y` a `d` (`qor`) naráz při 32,5° až 35,5°; `s` `sh`, `f` 169, `x` `air`, `d` `sh` žádná poloha (`sh`, 169 a `air` nejsou samostatné znaky 4. prstence)
- předtím ve scratchpadu (bez skriptu v repozitáři): psané dvojice jako znak řady nad znakem 4. prstence přes 720 poloh: dvojice sloupce medián 2, 95 % 5, nejvíc 6 ze 14 (192,5°, 243,5° až 245,5°, 294,0°), zobáček pod zobáčkem 5; podobná slova obou kol proti sobě: nejvíc 15 společných znaků, slova 1. prstence rozdaná znovu medián 15, 95 % 19
- → pokus 21 v kapitole „Kolo je dešifrovací pomůcka“; obrázek `images/teorie/f57v_srovnane_y_o.jpg`
- oprava téhož dne: RemoteFox to tak nedělal („já to nedělal z té tabulky, otáčel jsem disk“; snímek otočného kola): první `o` 4. prstence (300,6°) pod `y` první čtvrtiny řady (29,6°), vnitřní kolo o 89,0°; slovo řádku bez přidaného začátku se najde na 3. prstenci a čte se znak řady nad ním; druhé `daiin` leží pod `x` `k`, `otey` pod `o` `l`, `ofchey` pod `r` `v` `x`, `shes` pod `k` `m`; celý seznam ve výpisu, obrázek `images/teorie/f57v_o_pod_y.jpg`
- položek 3. prstence pod znakem řady, kterým začínají, při 89,0°: 4 (`otey`, `dkedar`, `x`, `dal`); přes 720 poloh medián 3, 95 % 5, nejvíc 7 (ve scratchpadu)

### 10. 10. 02:21 · Znak před řádkem jako nastavení dvou kol, a řádek jako úsek prstence (`scripts/f66r_setting_by_sign.py`, `scripts/f66r_ring_stretch_of_line.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „rozděl si to do tabulek a crackuj, odpočítej po znacích, různé hypotézy normalizace… je aiin jeden znak nebo jedno slovo? hraj si“)

- řádky: 32, prvních 13 z přepisu RemoteFox (`papir_prepis.txt`), zbytek čtení projektu; 26 má znak, který stojí v řadě
- nastavení: značka vnitřního kola (první `o` 4. prstence, `v` 4. prstence, `v` 3. prstence) pod znakem řádku v řadě, čtvrtina 1 až 4; směr 4. prstenec → řada a řada → 4. prstenec; místo první od značky / další po směru hodin po slovech / po řádku; jak je psáno / `a` s čárkami a koncem jako jeden znak: 144 způsobů
- míra: index koincidence výstupu slitého přes všechny řádky; nula: znaky rozdané mezi řádky znovu, 300krát; kontrola: zasazený list (znaky řady s četností 1/pořadí zapsané přes kola při nastavení znaku řádku), 100 rozdání
- skutečný list: nejmenší podíl rozdání se stejně vysokým indexem 19,7 %, žádný způsob pod 5 %; index 0,061 až 0,118
- zasazený list poznán (podíl nejvýš 5 %): 72 ze 72 ve směru 4. prstenec → řada, 49 ze 72 opačně
- úsek prstence v řádku (slovo prstence celé ve slově řádku, nejvýš jedna změna ze čtyř glyfů; běh slov po pořádku, po směru i proti; nula: slova prstence rozdaná po svých místech, 200krát), sloučené čtení: řádek 1 a 3. prstenec, běh 6,4, 0 z 200 (`daiin` `otey` `ofchey` `shes` `okeeod`); řádek 14 a 3. prstenec, běh 3,4, 0 z 200 (`daiin` `otal` `daro` `daiin`); jak je psáno: řádek 1 a 1. prstenec (`daiir` `otey` `dshdy` `dkals`), 0 z 200, řádek 8 a 1. prstenec 1,0 %; s `aiin` jako jedním znakem jen řádek 1
- ve scratchpadu: po sloučení má slova 3. prstenec `otey`, `okeeod`, `daiin`, `otal` v sobě většina řádků bez ohledu na znak
- → pokus 22 v kapitole „Kolo je dešifrovací pomůcka“

### 10. 10. 02:25 · Obrázek dvojic značek s `l m`, sbalený oddíl o čáře, hypotézy na konec (`scripts/f57v_pair_shapes_figure.py`; relace voynich-13, 10. 10. 2026; RemoteFox: „tady je pořád lg, žádný g není, je to m, přegeneruj“)

- `images/znacky/f57v_dvojice_tvary.jpg` (commit `7d5833d`, 6. 10.) neměl v repozitáři skript; přegenerování po změně `g` → `m` z 9. 10. šlo po skriptech, a tak ho minulo
- nový skript bere skupiny značek z `f57v_reading.joined` přes `f57v_ring_order.things` a `mark_groups`; kreslí 11 skupin (`SHOWN`): 1 `o d` `soefchees`, 3 `o d` `okeeod`, 1 `s y` `daiir`, 3 `s y` `chedaiin`, 1 `l m` `sos`, 3 `l o` `lkeeol`, 1 `f o` `rkedam`, 1 `a r` `opaiin`, 1 `v r` `okeey`, 1 `d o l` `shkeal`, 1 `o k` `sher`
- výřez: pás prstence (1: 1066 až 1190, 3: 672 až 788 bodů od středu) od 40 bodů skenu před první značkou po 40 bodů za koncem slova, narovnaný, zvětšený 2,5krát; skupina `l m` začíná na 9,45°, slovo `sos` končí na 20,50°
- nekreslené skupiny značek dnešního čtení: 1 `sh`, 1 `v`, 1 `vs ar`, 3 `@172;`, 3 `k`, 3 `sh`, 3 `v`, 3 `vo`, 3 `x`, 3 `yf`
- stránka analýzy kola: v tabulce hypotéz u deváté `l m` (měřeno jako `l g`, I76); věta o čáře na začátku je nadpis čtvrté úrovně se sbaleným obrázkem; kapitola „Hypotézy k ověření“ přesunutá na konec souboru, kotva stejná
- beze změny: `images/znacky/f57v_dvojice.jpg` (skript `f57v_mark_pairs.py` čte tabulku přepisu, měření I37) má `l g` dál
- oddíl „Poznámka k hypotézám 3 a 4“ přesunutý z konce stránky do kapitoly „Prstence 1 a 3: rewrite rules“ za „Dva příklady pravidla“ (RemoteFox: „tohle dává smysl u těch rewrite rules“); kotva stejná, z řádku 4 tabulky hypotéz na něj vede odkaz

### 10. 10. 07:36 · Tabulka švu proti kolu: nastavení řádku, třináct čtení skupiny značek (`line_setting.py`, `f57v_mark_readings.py`, `seam_table_figure.py`; relace voynich-b8, 10. 10. 2026 ráno)

RemoteFox chtěl z gramatiky a z četností odvodit, jak se kolem pracuje: tabulka „poslední znak → další slovo“ má být vidět na kole. Nejdřív jsem místo toho změřila, jestli je v textu nastavení řádku (jeho slova: „ujetá na dělání statistik a psaní paperů“, „je to šifra, slova se k sobě nehodí a nikdy hodit nebudou“). Potom to, co chtěl: tabulka proti skupinám značek. Do skillu `voynich` je na jeho pokyn zapsaná celá tabulka švu a dvě věci, které se neměří znovu (kolo je šifrovací pomůcka; že se slova k sobě nehodí, je výchozí bod).

- tabulka švu, bucket korpus, `data/seam_table_figure_run.txt`: konec slova říká o prvním znaku dalšího slova 0,264 bitu (ruce 2 a 3; 19 799 dvojic) a 0,136 (ruka 1; 8 594), o začátku 0,116 a 0,045, o koncovce 0,031 a 0,017
- nastavení řádku, `data/line_setting_run.txt`: ruce 2 a 3, vlastní řádek minus sousední na 4 až 8 míst −2,4 až +1,5 odchylky (7 rysů, 6 podob); zasazené do poloviny slov +3,9 až +17,0 u začátku, jádra a prvního znaku, do čtvrtiny −0,3 až +4,1; sousední minus ostatní řádky stránky +4,1 až +6,1 (slovo, koncovka); ruka 1 začátek +1,6 až +2,1, šev +1,5 až +2,5; ruka 5 rychlý počet +0,6 a −0,4 proti +6 až +9
- předpověď u nastavení řádku vyšla pro ruce 2 a 3 (daleko do dvou odchylek kromě koncovky, která je pod: −2,4); že blízko bude nad nulou u slova, jádra a koncovky, proti sousednímu řádku nevyšlo (−3,6 až +1,9)
- hrubá síla „znak proti znaku“ (scratch, bez výpisu): 5 794 čtení kola, všechna horší než žádné; brala jen první znak položky, takže `ch` uvnitř slov nenabízela; není to výsledek
- třináct čtení skupiny značek, `data/f57v_mark_readings_run.txt`: A (poslední značka je konec) 12 ze 14, ruka 1 11 ze 13; B (první značka) 4 z 9; C (konec slova před skupinou) 12 z 18; D 5 ze 7, E 3 z 5; H 1 z 5; J 1 z 12, K 0 z 12
- čtení A pro každé slovo: první prstenec po značce 8 z 8, po slově 8 z 19; třetí 4 ze 6 a 6 z 9; o dvě položky zpět 5 z 12 a 3 z 12; proti směru hodin 1 ze 6 a 7 z 19; f66r znak před řádkem 8 z 21
- od textu ke kolu: 35 pravidel (aspoň 100 dvojic, začátek aspoň v 55 %), 14 má místo na prstencích 1, 3, 4, míst 27, z nich 22 nese začátek pravidla
- nezávislá recenze měření nastavení řádku zadaná v 07:13 a zastavená na pokyn; soubor recenze nevznikl
- → skupina značek se slovem se čte jako příklad pravidla švu, poslední značka je konec (I90, slabé, bez nuly); nastavení vlastní každému řádku u rukou 2 a 3 není od poloviny slov výš (I91, bez recenze)

### 10. 10. 07:42 · Závisejí na sobě slova po dešifrování posledním znakem předchozího slova? (`state_tagged_words.py`, `data/state_tagged_words_run.txt`; voynich-e1)

Otázka RemoteFox 10. 10. 2026 ráno: kolo se při šifrování točí, klíčem je možná poslední znak předchozího slova; co se stane se statistikou textu po pokusu o dešifrování. Zapsáno jako pokus 23 na pracovní stránce spojení, obrázek `images/teorie/slova_po_desifrovani_stavem.png`. Řádek FAKTA k tomu není a recenzí to neprošlo.

- míra: bity na slovo mimo vzorek, řetěz modelů (unigram; šev; dva znaky zpět; slovo před; slovo před označené stavem), sudé bloky 20 řádků učí, liché zkoušejí
- rukopis, ruce 1, 2, 3 a 2+3, šest podob, volné tvary sloučené: šev 0,023 až 0,339; slovo před nad šev 0,002 až 0,015 (rozdaná slova 0,000 až 0,002); označení stavem navíc 0,000 až 0,002 (rozdaná 0,000 až 0,001); dva znaky zpět 0,000 až 0,006 (rozdaná 0,000 až 0,003)
- dvanáct textů z `data/period` po 25 000 slovech, otevřeně: slovo před 0,162 až 0,744, označení navíc 0,002 až 0,021
- tytéž texty, stav posouvá jen první písmeno, 10 % chyb: šev 0,332 až 1,171, slovo před 0,040 až 0,302
- tytéž texty, stav mění celé slovo (bloky osmi podle četnosti), 10 % chyb: šev 0,000, slovo před 0,019 až 0,169, označení navíc 0,010 až 0,101 (rozdaná 0,000 až 0,021; u každého textu aspoň čtyřikrát víc)
- → označení stavem v rukopisu nepřidá nic; klíč „poslední znak předchozího slova“ sám slova ve větu neskládá. Test najde jen část vazby jazyka a nevidí stav mimo text, víc slov za jednu věc ani přeházení v řádku

### 10. 10. 08:16 · Úklid obou stránek o kole (bez skriptu; voynich-e1)

Pokyny RemoteFox 10. 10. 2026 dopoledne: pokusy mají mít nadpisy a odkazy; co je na stránce analýzy, na to pracovní stránka jen odkazuje; nový oddíl o značkách sloučit. Není to měření, řádek FAKTA k tomu není.

- pokusy 1 až 23 na pracovní stránce spojení: nadpis `#### Pokus N: název`, seznam s odkazy na začátku „Pokusů“, zmínky „pokus N“ vedou na kotvu (32 na pracovní stránce, 4 na stránce analýzy, 6 v `CHANGELOG.md`)
- „Je kolo tabulka švu?“ přestěhováno na stránku analýzy pod „Značky a slovo jako příklad pravidla“ jako „Sousední položky kola jako šev“; na pracovní stránce zůstal nadpis s odkazem
- pokus 20 zkrácen na tabulku vnitřního kola a zkoušené polohy; obrázek prázdných pásů v pokusu 18 a obrázek háčků v teorii 3 nahrazeny odkazem
- → text nálezů a čísla beze změny; stěhovalo se a mazalo jen to, co stálo dvakrát


### 10. 10. 09:32 · Dva řádky bloku f66r jako tentýž text přes dvě nastavení dvou kol: sedm lamačů (workflow `kolo-dve-nastaveni`, snímek `data/kolo_dve_nastaveni_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 03:28 až 09:20; RemoteFox: „doslova máš i papír, kde jsou poznamenaná nastavení toho kola, a 2× ten samý text čtený přes dvoje nastavení, jednou jako yo a podruhé jako oy“)

Každý lamač jedna rodina postupů; ladění na blocích `rary` a `qor`, zmrazení, odložené bloky; nuly: sloupce přeházené, znaky rozdané mezi řádky, kolo rozdané; zasazený list; oprava na počet obměn. Dva výsledky šly ke kontrolorovi. Bloky prvních třinácti řádků podle přepisu RemoteFox, ostatní podle projektu.

- záměna přes řadu a čtvrtý prstenec (11 400 obměn): zmrazený postup na odložených 18 shod z 92 proti 12,8 ± 2,4 (1,8 až 3,0 %), nejlepší obměna mřížky 2,90 a stejně dobrou má 78,6 % přeházených listů; zasazené listy nalezeny 8 z 10 a 10 z 10
- prstenec jako předloha (316): 27 odložených řádků, rozdaný prstenec stejně dobrý ve 43 %; jednotlivě jen f66r.50 (0 z 1000) a f66r.63 (8 z 1000); řádek 51 proti devíti buňkám řádku 50: 0 až 4,5 bodu proti 13,0 až 15,0
- kusy slov na kotoučích (73): 14 proti 9,59 (12 %); zbytek slova stejný ve 2 sloupcích ze 160 (přeházené 2,4)
- skupiny značek (317): 5 shod z 50 proti 1,73 (1,1 %; krát osm 8,8 %); kontrolor: 1,0 až 1,4 %, po opravě 9 až 11 %, všech pět shod ve dvou blocích se stejným nastavením (`salf` a `qolsa`), ve dvojicích s různým nastavením 0 z 18; nepotvrzeno
- znak zabalený do slova (9 482): zmrazený postup 6 ze 135 proti 6,66 (72 %); nejlepší z jedenácti zmrazených 1,9 %, krát jedenáct 20 %, a ten nepoužívá znak ani kolo; kontrolor nepotvrdil
- kolo jako tabulka (394): 1 shoda z 39 (45 až 52 %)
- volná ruka (172): 28 ze 78 (55 až 93 %)
- všem stejně: stejné slovo ve stejném sloupci dvou řádků bloku 0krát ve 158 sloupcích; poslední znak stejný ve 47 ze 129 (45,3 ± 3,8); 40 % znaků listu nestojí samostatně na řadě ani na čtvrtém prstenci
- čtvrtky podle počtu, můj přepočet (`hlavni/check_claims.py`): řezy prvního prstence 28,5°, 121,4°, 221,2°, třetího 25,8°, 122,1°, 221,8°; od sebe 2,7°, 0,7°, 0,6°; položky v jiném pořadí, šířky a mezery zachované: stejně těsně 10 z 5000; lamač: po opravě na 4 až 18 prohlédnutých dělení 1,3 až 5,8 %, se `saly` jako třemi položkami 13 %
- sloupec znaků po řadě jako kruhu, můj přepočet: 17 kroků z 22 je o 1 až 8 míst dopředu; znaky rozdané znovu 25 z 20 000
- znaky bloku jako jedna poloha kola (každý znak na čtvrtém prstenci pod dalším na řadě, poslední pod prvním, do 2,65°): bloky projektu 6 ze 6 (`y o` 107,8° s odchylkou 0,05°, `y d o` 351,6°, `x t` 309,1°, `r t` 27,5°, `o x p` 32,5°); kontrolor: jeden blok náhodou 54 %, šest naráz 0,4 až 3,5 %, s dvojicí `y o` jednou 0,5 až 17 %, při stejných buňkách 2 ze 6; s opravenými bloky 7 z 8 (`y f` 102,9°, `o x` 34,6°, `p d` 300,5°, `f y o` ne)
- oprava bloků (RemoteFox; `scripts/f66r_blocks_figure.py`): `salf` stojí 23 bodů pod řádkem 63 (znak `y`) a 48 nad řádkem 64; `raral` 12 bodů pod řádkem 80 (znak `p`); pravidlo `groups_of_signs` bere nejbližší znak a znaky stojí 10 až 30 bodů nad svým řádkem
- → postup, kterým z jednoho řádku bloku vyjde druhý, není žádný ze zkoušených; úplnou šifru těch druhů by testy viděly, částečnou (pod třetinu slov), stav závislý na napsaných slovech a volbu mezi místy téhož znaku ne. Bloky od řádku 63 dolů je třeba vzít z přepisu RemoteFox a odložené běhy zopakovat

### 10. 10. 09:58 · Značky kola jako přepisovací pravidla: tři čtenáři čtou, co z kola vyleze (workflow `kolo-cteni`, snímek `data/kolo_cteni_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 07:10 až 09:50; RemoteFox: „pustit agenta, co si vezme ty rewrite rules, jakože ty písmena, co tam jsou, a zkusí… odhadnout, co to může být? co tam stojí za větu a co to může být?“)

Tři čtenáři, každý s jiným pohledem; čtení = tabulka a postup, postavené na malém kusu a použité beze změny na neviděný kus; pět nejsilnějších návrhů ke kontrolorovi (přepočet, volné volby, stejné čtení na textu, který nic znamenat nemůže). Bloky listu od řádku 63 dolů podle projektu.

- všichni tři: nic čitelného; 17 návrhů (6, 7, 4), jako čtení nepřežil žádný z pěti kontrolovaných
- krok na `pdaiin` při 107,8° (blok `rary`): `p` jako `f` → `c`, `d` → `r?` (druhé `d` → `p`), `aiin` → `169`; dvanáct řádků šesti bloků při vlastní poloze: podíl stejných dvojic 0,083, při náhodném natočení 0,092 (73 % losů aspoň tolik)
- značky jako písmena: 25 různých znaků na 118 místech (řada 17, třetí prstenec 15, první 22, čtvrtý 30, sloupec listu 34); jedna tabulka pro 101 znaků: latina −1074,9 proti −1092,7 ± 17,1 u přeházených, pravé texty té délky −828 až −889 a poznány 24 z 24; značky prstenců 1 a 3 berou 27 z 31 znaků řady z míst 1 až 9
- kontrolor značek: rozdané značky dají obraz kola v 0,10 %; spojené skupiny jsou slovo nebo znak knihy v 11 ze 14 (rozdané 6,0); volné skupiny znaků na běžných stránkách (72) mají `o` nebo háček v 92 %; čtení „páry kolem `o` a háčku“ nepřežilo (24 volných voleb, ne 2)
- páry jako pravidla: z jedenácti rozdílů mezi slovy třetího prstence a opisem na listu jdou jako skupina značek zapsat dva; kontrolor čtení „pár je spoj“: 35 volných voleb na 27 znaků, množinu tří znaků dá 7,4 až 29,5 % rozdaných kol, skutečné spoje textu nesou `l`, `r`, `y` (75 až 81 %)
- řádek 51 jako řada čísel: sedm z devíti slov začíná stejně jen po vypuštění `q`; kniha má 59 takových míst, stránky se slovy rozdanými znovu 35; `ok` otvírá 23 % slov knihy, nejčastější začátek ve čtyřech jazycích 5 až 7 %, arabština se členem 21 %
- začátek třetího prstence třikrát: f57v `daiin otey ofchey`, f66r.50 `pdaiin oteedy opchedy`, f86v5.7 `pdaiin qoteedy opchey`; jediný třislovný začátek odstavce, který se opakuje (734 začátků, 2048 způsobů slučování); náhoda 1,65 %, s `pdaiin` jako prvním slovem 0,40 %; další místo kdekoli při známém f66r.50 asi 13 %; slova 4 až 9 obou řádků se neshodují; ověřeno v přepisu (`scripts/opening_thrice_figure.py`)
- viděno jednou po měření: f86v6.36 začíná `dairal daiin`, f86v6.40 `daiin ar qotal`
- řádek 63: podle čtenáře sedí na prstenec stejně dobře 317 z 5340 řádků knihy
- → přes řadu se text nečte a páry nejsou záměna písmen; nezkoušeno víc znaků za písmeno, slabiky, prázdné znaky a tabulka se stavem. Ustálený začátek na třech místech je místo pro zkoušení otevřených slov

### 10. 10. 22:49 · Pravidlo švu jako dané: tři čtenáři sundávají začátky slov a čtou prstence jako tabulku spojů (workflow `kolo-cteni-sev`, snímek `data/kolo_cteni_sev_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 17:36 až 22:48; RemoteFox poslal odkaz na oddíl „Značky a slovo jako příklad pravidla“: tohle jsou přepisovací pravidla, která myslel)

Tři čtenáři (začátky dolů a co zbude; prstence 1 a 3 jako tabulka příkladů; totéž psané dvakrát), každý se dvěma kontrolory (vlastní kód, výchozí „vyvráceno“; zadání z doby před pokynem „hypotézy, ne soudy“). Tabulka švu: podoba bucket, ruce 1 až 3, `t` jako `k`, `f` jako `p`, `sh` jako `ch`. Moje ověření na položkách kola a v přepisu: `hlavni/check_sev.py`, `hlavni/seam_cells_run.txt`, `scripts/f57v_join_four_times_figure.py`. Bloky listu podle projektu.

- všichni tři: nic čitelného; 16 návrhů (7, 4, 5), šest u kontrolorů, jako čtení textu neuznán žádný
- spoj nad 170 a 171 v prvním prstenci: kopie 1 `sos` `okey`, 2 `daiir` `otey`, 3 `v r` `okeey` (o místo dál, pod `y`), 4 `dydas` `o k`; tabulka: po `-s` před `k` `o` 51 % (121 dvojic), po `-r` 58 % (941); položky prstence rozdané znovu (5000): `o` s vysokým znakem na místě ve všech čtyřech kopiích 45krát, hned za položkou na `s` nebo `r` 0krát
- třetí prstenec pod 169: `o d`, `s y`, `vo`, `aiin`; I90 s `aiin` jako značkou 13 z 15 (bez ní 12 ze 14); slova rozdaná mezi skupiny 7,7 z 15, 13 a víc v 0,3 % z 10 000 (bez `aiin` 0,5 %; ruka 1 0,6 až 0,7 %); jen slova se začátkem 6 ze 7, rozdaná 7 % (ruka 1 16 až 19 %); první prstenec po značce 8 z 8, značky rozdané do mezer 13krát z 5000; třetí prstenec 4 ze 6, rozdané 28 %
- f66r.50 proti třetímu prstenci: `ypches` a `shes`, `cholpchd` a `o d`, `okedals` a `okeeod`; slov na `d` 527 z 33 725 (1,6 %), na f66r 9 z 290 (3,1 %); po slově na `d`: `qo` s vysokým znakem 71, `o` s vysokým znakem 47, jiné 283; řádků se slovem na `d` a `o` s vysokým znakem za ním 47 ze 4130; kontrolor: rozdaný prstenec 0,08 až 0,47 % z 20 000, jiné první řádky 0 až 1 z 676; řádky 51 až 53 nepokračují (9 až 94 %)
- `dairal`: f57v, f66r.68 (`dair aly dairal dolarshy`), f67v1.27 (`okeeodaiin saii dairal`), f86v6.36 (`dairal daiin qokar`), f115v.39 (`dairal chain`); f86v6.40 `daiin ar qotal`, f86v6.42 `otaiin qokain otal otal`; slova stránky rozdaná znovu: oba začátky řádků 0krát z 5000, `dairal daiin` 1,0 %; kontrolor se známým začátkem na místě: tři místa na stránkách začátku a vedle 1,25 až 7,5 %, tři různé řady na třech jmenovaných stránkách 0 až 0,75 %; řádky 34 až 44 f86v6 22 % `k` + znak rodiny `aiin`, 8 % `kal`; vzácnější slova kola: f86v5 a f86v6 pořadí 159 a 166 z 226, f66r první (40 proti 15,8)
- začátek slova: zbytek slova o něm říká −0,02 / +0,05 / +0,01 bitu (ruce 1 / 2 / 3), 81 jazyků 0,23 až 1,10; tabulka mimo vlastní text: list 198 z 260 (přeházené 163,3), f57r a f66v 125 ze 173 (105,4), zbytek ruky 5 191 z 333, ruka 4 271 ze 429, f115r 308 ze 410, 13 řádků RemoteFox 79 z 98 (63,9); psaný začátek je nejčastější ve svém políčku u 71 až 74 %; volný zbytek 1,0 až 1,2 bitu; 38 až 45 % švu zůstává v prvním znaku zbytku; slovo před přidá u ruky 1 0,018 bitu, u rukou 2 a 3 0,144 a 0,105
- zbytek slova: hlava nad 1 % deset podob (3,08 bitu), ocas patnáct (3,98), hlava s řadou `e` šestnáct (4,13); 75,0 % zbytků jeden kus (585 dobových textů ve znacích rukopisu: střed 18 %, nejvíc 42 %); 17 sloučených ocasů 93,0 %; bez `e` před `aiin`, `ain`, `air`, `ar`, `al`, `am`, `l`, `r` 92 až 100 %; list 191 různých zbytků ve 294 slovech
- tři zápisy začátku: stránky mezi sebou 2 rozdíly, od kola 5 a 5; `tey` 7 % a `fchey` 12 % tvarů ruky 1; `otey` → `oteedy`, `qoteedy`, `okeey` (ruka 5 jedno `e` v 62 %, ruka 2 v 57 %); podoba při opakované trojici: celé slovo 22,5 % proti 21,3 ± 0,3, počet `e` 58,8 proti 59,4 ± 0,5
- kolo: `ee` nebo `eee` po značce 7 z 21, po slově 0 z 27; slova jinde nepsaná: samotné mezi skupinami 6 z 9, dvojice 5 z 10, řady tří a víc 6 z 29 (rozdaná 0,2 %; s dělením podle přepisu 24 až 27 %); před skupinou 12 z 21, za ní 9 z 20; 172 před slovem z `aiin` třikrát (kolo, f66r.71, f66r.74 se znakem 195)
- nevyšlo: zbytek jako znak abecedy, počet, slabiky (0,0 až 0,2 proti 0,7 až 1,4), kostry slov (0,05 až 0,15 proti 0,11 až 0,91, střed 0,40), věta v přeházeném pořadí (ruce 2 a 3 pod všemi 84 jazyky), tabulka rukou (totéž co zvyk ruky), značky počtu (63 % proti 60 %)
- → šest hypotéz s účtem v pokusu 26; data přidaná k teoriím „`v` jako proměnná“, „`dairal` jako vsuvka“, „`aiin` jako jeden znak“ a k oddílu o značkách na stránce analýzy kola

### 11. 10. 00:27 · Sedm pravidelností textu hledaných na kole a čtyři postupy použití (workflow `kolo-jako-navod`, snímek `data/kolo_jako_navod_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 18:11 až 11. 10., 00:25; RemoteFox: „Já chtěl, aby to zkusila nějaká AI, podívala se, co na tom sedí a nesedí, a zkusila zformovat hypotézy.“)

Zadání podle kapitoly „Zadání pro další model“ pracovní stránky: list f57v je popis šifrovací pomůcky, to se neověřuje; hledají se hypotézy s účtem „sedí k z n, nesedí kde, další pohled“. Sedm agentů, každý jedna změřená pravidelnost textu napsaná jako tabulka a hledaná na kole všemi způsoby čtení (klíče `zacatek_radku`, `prvni_radek`, `konec_radku`, `vysoky_znak`, `pocty`, `stavba_slova`, `sev_zbytek`), osmý (`postupy`) z jejich hlášení složil postupy použití a prošel je rukou na `pdaiin oteedy opchedy` a na řádku f66r.51. Osm agentů, žádná chyba, 5 h 42 min. Vyšlo 45 hypotéz a čtyři postupy; čitelný text žádný a žádný postup neříká, kudy vstupuje otevřený text. Zapsáno jako pokus 27 pracovní stránky; co stojí na kole, je přepočítané v `scripts/wheel_as_manual_figures.py` (`data/wheel_as_manual_figures_run.txt`) a shoduje se. Čísla z textu knihy počítá podruhé workflow `kolo-navod-prepocet` (od 10. 10., 23:55).

- začátek řádku: slovo kola bez psané značky před sebou začíná na `d`, `y`, `s`, `t`, `p` u 22 z 37, slovo hned za značkou u 4 z 18 (text: 56,3 % prvních slov řádků, 17,4 % slov uvnitř); po čáře nebo po znaku, kterým kniha nepíše, 6 ze 6; rozdaná slova 272 z 20 000; s dělením položek podle přepisu 22 ze 43 proti 5 z 18 (8,6 %); pět slov u čáry začátku je `d` nebo `s` a `a` (rozdaná asi 1 ze 740)
- řada: `o d k f/p t y` na lichých místech, `l r m` na sudých (8 znaků z 9); znaky řádku a odstavce na místech 3, 7, 9, 11, 15; první znak jednotky: popisek `o` 59 %, kruh `o` 74 %, řádek `d`/`y` 36 %, odstavec `k`/`t` 34 % a `p`/`f` 49 % (pořadí 1 ze 180); sloupce z lichých míst 22 z 29 (f66r) a 14 ze 17 (f49v); můj přepočet po znacích: 30 945 slov uvnitř řádků, 3 380 prvních slov řádků, 750 prvních slov odstavců
- hranice kopií řady 304,3°, 44,7°, 134,1°, 219,1°: `saiin` | `v` `saly`, `rkedam` (od 43,8°), `dkals` (od 133,3°), `daram` (do 220,1°) a `qokar`; podíl „poslední v řádku“ 73, 36, 71 a 41 % (slovo knihy 11,7 %); čtyři slova na hranici 46,5 % (rozdaná 30 z 20 000); `-edar` 2 ze 136, `-edam` 21 z 29, `-aram` 32 z 39, `-als` 12 z 25; `-am` a `-ly` listu u hranic 7 ze 7; první čtvrtina bez slova na `a` + `l`/`r`/`m` 0 ze 14 proti 17 ze 40
- `okeeod`, `lkeeol`, `dkedar` (3. prstenec) a `rkedam` (1. prstenec): `o l d r` v pořadí řady; rozdaná slova 249 z 20 000, se čtvrtým 9 z 20 000; text po `-o`: `r` 5,6krát, `l` 3,9krát, `d` 3,4krát
- počty: 3. prstenec 0 1 | 3 3 2 2 1 0 | 3 3 2 2 1 0 | 0 0 0 0 (`e` jeden, lavice dva); kroky o jeden dolů a nahoru v textu 962 a 661 (ruka 2), 1 134 a 846 (ruka 3), 696 a 573 (ruka 1); list f66r celý sestup 3 řádky z 32; jiné kruhy 252 dolů a 266 nahoru; čárky: `aiin` s `air`/`aiir` po arších r +0,76 (ruka 2) a +0,79 (ruka 3), ruka 1 −0,26
- stavba slova: slova s `e` po čtvrtinách řady 10 ze 13, 4 z 11, 4 z 12, 2 z 12; s `a` 2 ze 13, 7 z 11, 7 z 12, 11 z 12 (rozdaná 16 z 5000 a 0 z 5000); s obojím 7 z 54, z toho 4 s `d` mezi tím
- vysoké znaky: `f`/`p` položky podle devátého místa řady nad ní 9 z 9; `t` a `p` v 1. prstenci jen mezi 92° a 170°; volné znaky v obloucích 39 ze 40 (se čtením `tedar`), nucená místa `k` 11 z 11; `l` a hned `k` 4 ze 4, `y` a hned `t` 3 ze 3; text po `l` `k` 689 ze 742
- šev: tabulkou z kruhových textů 9 skupin z 9 (z odstavců 13 ze 16), slova s `o` před vysokým znakem 14 ze 14; po `-y` před vysokým znakem kruhy `o` 75 % a `qo` 7 %, odstavce `qo` 50 %; slovo za slovem 15 z 30 proti 14,6; výjimky na listu 48 z 61 před vysokým znakem
- listy: tvar z konce řádku (`-m`, `-g`, `y` za `l`/`r`, `-ls`) a znak na okraji: `y` 6 z 9, `f`/`p` 3 z 8, `c` 1 z 1, 195 1 z 1, 172 0 z 1, jiný znak 0 z 38; užší výčet a jen jisté znaky 5 z 11 a 2 ze 6 proti 0 z 30; chůze sloupce f66r po řadě 18 z 24, od řádku 65 14 ze 16
- postupy: (1) prstence 1 a 3 jako tabulka začátků: 6 začátků z 10, s `q` jako vrstvou řádků 10 z 10; (2) řada jako seznam znaků krajů a ukazatel řádku; (3) prst po slovech 3. prstence: řádek 51 počet u 2 slov z 9, list dolů 34 (přeházené 30,3) a nahoru 32 (30,4); (4) znak na okraji jako místo a natočení: řádek 50 šest slov z devíti, list 7 řádků z 21 proti 6,9
- na skenu: `kedar` 3. prstence (207° až 220°) má vysoký znak se smyčkou vlevo jako `tchor`, `otey`, `otal` (čtou tak tři agenti i já z výřezu); čtení projektu nezměněno
- → pokus 27 se třinácti hypotézami s účtem a osmi obrázky; data přidaná k osmi oddílům stránky analýzy kola (řada, dva příklady pravidla, značky jako příklad pravidla, `dairal`, `v`, čím je psané kolo, dvě kola, vysoký znak v lavici a `aiin`)

### 11. 10. 03:01 · Druhé počítání čísel z běhu `kolo-jako-navod` (workflow `kolo-navod-prepocet`, snímek `data/kolo_jako_navod_2026-10-10/prepocet_…`; relace voynich-f0, 10. 10. 2026, 23:55 až 11. 10. 2026, 02:59)

Devět agentů, jeden na každé hlášení o pravidelnosti a dva na postupy použití. Zadání: nesoudit, jen spočítat každé číslo podruhé vlastním skriptem bez nahlížení do prvního, podívat se na každé jmenované místo kola a doplnit účet každé hypotézy z obou stran; postup každé hypotézy pustit rukou na dvě nová místa. Dva agenti naráz, 2 h 53 min, bez chyby. Z 519 přepočtů se 57 liší. Rozepsáno v odstavcích „Přepočet“ pokusu 27 a v blocích na stránce analýzy kola.

- sedí: 22 z 37 proti 4 z 18 (rozdání přesně 1,25 %; se zachovaným pořadím slov 95 z 20 000); hranice kopií řady a slova na nich; 3 3 2 2 1 0 dvakrát; slova s `e` a `a` po čtvrtinách (rozdání 12 z 5000 a 3 z 20 000; směrem kola 0 z 53 kruhů); 9 skupin z 9 tabulkou kruhů (posoudit jde 9 z 23); `f`/`p` pod devátým místem 9 z 9 (se čtením `pchchy` jako `f` 8 z 9); první prstenec 15 volných z 15 ve dvou obloucích (15 rozdání z 3 003)
- opraveno: knize na začátku řádku chybí jen `d` před `k` (0 ze 17; `de` 6 z 35, `dd` 1 z 5); slov na `-als` 28, poslední 12; `rkedam` nad `dkedar` není konec nad koncem (`r` o 11,35° dál); krok s `q` dá na řádcích 50 a 51 9 začátků z 10 (po `-d` píše list `o`); pravidlo korpusu snímá znak u 801 řádků z 3 319; `d`, `s`, `q` začíná 45,8 % prvních slov řádků a 26,8 % slov uvnitř; počítadlo f49v jde v pořadí řady třemi znaky z pěti (E22); 12 poloh se slovem pod podobným slovem: 9 mezi 154,5° a 158,5°, 3 na 217° až 218°
- přibylo, sedí: samostatný znak v kruzích knihy jako značka 58 ze 73, v odstavcích ruky 1 300 z 354; kroky lepení na kruzích knihy 1 443 z 1 765 (82 %); kruhy knihy končí tvarem z konce řádku 19 ze 79, slova před koncem 97 z 2 092; `-tedar` poslední 0 ze 16, `-tedam` 5 ze 6; `okeey lkeey` a další, 7 míst proti 2,9; `ee` a lavice po vysokém znaku po arších r −0,74 (ruka 2), −0,46 (ruka 3), −0,72 (ruka 1); kroky nahoru proti rozdání se švem a místem v řádku 661 proti 732, 846 proti 912, 573 proti 607; přesná řada v knize na f34v.7 a f103r.45; jiné kruhy dva oblouky smyček 0 ze 43; f66r.73 až 76 volné `t` 8 z 8 a `k` jen na nucených místech 6 z 6; ruka 5 po `l` `k` 20 z 21; zavřený konec u řádků, které se zavřít dají: 11 ze 14 proti 0 z 11 (f49v 4 z 8 proti 0 z 18, f66r 7 z 12 proti 0 z 20); `pydaiin` na f4r.5 a f42r.16; f41r tři slova po kroku 7 řádků z 11 (přeházené 2,9); f108v.5 `keedy qokar qokal`
- přibylo, nesedí: střed kola 0 z 9 slov se znakem řádku; `x` kniha píše (34 slov), se všemi čtyřmi znaky jako značkami 18 z 33 proti 8 z 22 (19,7 %); na kole před čárou žádný prstenec nekončí zavřeným slovem; tři ze čtyř slov na hranicích leží až za hranicí; f75v a f76r (ruka 2): tvar z konce řádku u znaků `s`, `l` 4 ze 14; přiřazení `t`, `o`, 195 k řádkům 73 a 74: s `o` u řádku 74 je to 10 proti 1, s `s` u řádku 69 taky, obojí 9 proti 2; po `y` na listu `k` 9 z 10; f66r.50 po paprscích 157° 3 celá slova z 9; pravidlo kroku počtu na listu 79 z 234 proti 78,8; místo 171 není jediné (169 a `t` při jiných polohách); na listu se hýbou jen tvary s `r` (`aiin` 18 z 18)
- na skenu: `kedar` třetího prstence čtou jako `tedar` další čtyři agenti; `pchchy` má levou smyčku jen jako slabou stopu; f49v.38 končí znakem bez ocasu (`qokd`); znak sloupce f66r u řádku 60 končí obloukem jako `n`; f66r.65 `ry`, nebo `sy`

### 11. 10. 18:49 · Lavice jako dvě `e` s čárkou, `cth` jako `e t e` (čtení vedle sebe, voynich-8e, 11. 10. 2026 večer)
- RemoteFox v `papir_prepis.txt` (f66r.52, 53): `cthdy` „looks more like etedy“, `chcpheor` „looks more like chepeeor“; hypotéza 6 pokusu 27: 3 3 2 2 1 0 na třetím prstenci jen s lavicí za dvě `e`, po `t` lavice místo `ee` dvakrát častěji než po `k` (ruka 1 89,5 % proti 67,0 %), po arších `ee` proti lavici −0,74 / −0,46 / −0,72 (ruce 2 / 3 / 1)
- na výřezech (`images/teorie/f66r_slozene_znaky.jpg`, `f57v_prstenec3_vysoke_znaky.jpg`) spojuje oba obloučky kolem vysokého znaku táž čárka jako lavici; `lkeeol` a `eeety` čárku nemají
- → oko a počet se sešly nezávisle; zapsáno jako červený rámeček na stránce analýzy kola, bez řádku FAKTA; neměřeno, co zápis `ee` za lavici udělá se slovníkem a švem

### 11. 10. 19:10 · List f66r přes řadu a čtvrtý prstenec se sníženou abecedou (`f66r_reduced_alphabet.py`, `data/f66r_reduced_alphabet_run.txt`; voynich-8e, 11. 10. 2026 večer, pokus 28)
- pokrytí listu znaky stojícími samo na čtvrtém prstenci: jak je psán 51,3 %, po snížení 58,3 %; holé `e` 35,6 % snížených znaků, mimo `e` pokryto 90 %
- 10 bloků z 15 má natočení ze svých znaků (6 oběma směry: rary, qor 21,5°; salf, fary 101,8°; saiin 121,0°; qolsa 34,4°); 623 znaků řady na výstupu
- index koincidence 0,0681 (rozdané znaky tolik nebo víc 94 %), znaky, kterými kniha nepíše, 46,2 % (rozdané 89 %), slovo sloupce 1 z 10 (rozdané 21 %); zasazený list 0,0938 (rozdané 0 %)
- → znak bloku jako natočení a čtení znak za znak nevychází ani se sníženou abecedou; kladné jen pokrytí, kolu chybí z písma listu jen `e`; bez řádku FAKTA

### 11. 10. 20:20 · Čtení znaku `c` na kole a ve sloupci f66r změněno na `e` (`scripts/f57v_reading.py`, `scripts/f66r_figure.py`; agent, 11. 10. 2026 večer)
- RemoteFox po prohlídce deseti holých `c` v knize: znak na šestnáctém místě řady (přepis `I` v první kopii, `c` v ostatních třech), jediné `c` čtvrtého prstence (7,7° až 12,35°, pod 170) a znak sloupce f66r u řádku 70 jsou `e`, jeden oblouček; lavice jsou dva obloučky spojené čárkou, `cth` je `e t e`
- `READ` ve `f57v_reading.py`: `joined()` vrací `e` (čtyřikrát v řadě, jednou ve čtvrtém prstenci), položek `c` nula; `c` v `ocfhor` ve středu je složený znak `cfh`. Nové `READ` ve `f66r_figure.py` (`read_rows()` podle druhu a pořadí, `data/f66r_sloupce.tsv` nepřepsán). Řada v otočném kole jde přes `READ` místo natvrdo z `wheel_device_trial.ROW`; test v `f57v_turntable.py` počítá `e`
- přegenerováno: otočné kolo (`tools/f57v_kolo/`), kresba kola (`images/cisla/f57v_prepis.svg`) a 44 obrázků v `images/teorie/`; deset výpisů obrázkových skriptů se lišilo jen tímhle znakem a jsou přepsané (`f66r_figure`, `theory_page_figures`, `f57v_quarters`, `wheel_as_manual_figures`, `f57v_geometry_figure`, `f57v_row_folded_figure`, `f57v_v_arrows_figure`, `f66r_blocks_figure`, `f66r_compound_signs_figure`, `f57v_two_wheels`); `f57v_aligned_pair_run.txt` (slova s `e` teď v řadě `e` najdou) a `f57v_hook_shapes_run.txt` (ještě `sa` místo `saly`) nepřepsány
- stránka analýzy kola: tabulky a text, kde `c` byl znak kola, čtou `e`; míst řady se znaky, kterými kniha nepíše, je sedm (5, 6, 10, 12, 13, 14 a 17); počet „8 z 9 znaků řady, kterými kniha píše“ u hypotézy 3 pokusu 27 je ze čtení `c` a je k přeměření
- skripty se řadou natvrdo (`f57v_device.py`, `wheel_device_trial.py`, `column_ring_order.py`, `column_f66r.py`) a seznamy znaků, kterými kniha nepíše (`f57v_ring3_second_place.py`, `f66r_reduced_alphabet.py`), mají `c` dál; zápisy I61 až I91 stojí na čtení `c`
- → kolo má `e` samostatně, čtyřikrát v řadě a jednou ve čtvrtém prstenci; změna čtení, nic se neměřilo, bez řádku FAKTA

### 11. 10. 20:58 · Rámy kolem jednoho jádra na prstencích 1 a 3 (čtení vedle sebe s RemoteFox, voynich-8e, 11. 10. 2026 večer; `scripts/f57v_frames_figure.py`, `scripts/f57v_readings_figure.py`)
- v `e`-zápisu (lavice `ee`, `sh` `ee` s háčkem, `c` `e`) mají `okeeod`, `lkeeol`, `dkedar`, `rkedam` jádro `k` + běh `e` a rámy `o…od`, `l…ol`, `d…dar`, `r…dam`; vpředu místa 1 až 4 řady v pořadí, vzadu `d l r m` (místa 3, 2, 4, 8); dvojice značek = rám zvlášť (první značka začátek, obě konec)
- první prstenec: `soeos` `vs ar` `okees` `o d` `soef(ch)ees` `l m` `sos` souměrné kolem `o d`, jádro `k ee` / `f eeee` v rámu `s…s`
- → hypotéza na stránce analýzy kola, kapitola pod „Prstence 1 a 3: rewrite rules“, neměřeno, bez řádku FAKTA; tabulka čtení kola má čísla řádků a obrázek výřezů; `sh` čteme jako jeden znak

## 12. 10. 2026, noc (voynich-fa)

RemoteFox: stránka Vlastnosti šifry (`SIFRA.md`) je zastaralá, přepsat hlavně podle teorií v analýze kola. Přečteno předtím všech pět stránek `remotefox_*.md` celých a přepracovaný katalog gramatiky.

### 12. 10. 02:30 · Stránka `SIFRA.md` přepsaná na stav k 12. 10. 2026 (voynich-fa; žádný skript, nic se neměřilo)
- úvod a Krátce v novém rámci: kolo na f57v je stroj (axiom od 9. 10.), náhodnost pořadí slov je výchozí bod; odstavec o recenzích z úvodu pryč
- nový oddíl „Kolo na f57v jako stroj“: stavba (dvě kola, vnitřním se točí a u něj se začíná, pět znaků kola, řada střídá začátek a konec), co stroj dělá s textem (I90, spoj čtyřikrát, rámy, 3 3 2 2 1 0, slova bez značky 22 z 37, smyčka 39 ze 40), inverze (17 slov jen z kola, 15 u značek), list f66r (11 ze 14 proti 0 z 11; 18 dvojic z 24), abeceda po opravě (12 znaků samo = 60 %, po snížení chybí jen `e`, 90 % na čtvrtém prstenci), co je otevřené
- tabulka klíčů: řádek o kole přepsaný (vyloučené jsou způsoby obsluhy, ne kolo), nové řádky pokus 23, znak na okraji, natočení vnitřního kola; Jednotka: rodina `a` (P52), lavice, znaky, které znaky nejsou (P50, P51); Stav: řádek I90; Vyloučené: písmeno za znak přes řadu, dva řádky bloku, páry jako záměna; „Co šifra ještě být může“: rámec teorie RemoteFox nahoře, stroje před kolem pod vlastním nadpisem; „Kde testy nevidí“: inverze, natočení pod 10 až 20 % slov, ruka 1, přiřazení znaků k řádkům f66r
- kotvy `#provedeni`, `#popisky`, `#co-je-jako-sifra-vyloucene`, `#co-sifra-jeste-byt-muze` zůstaly; čísla opsaná ze stránek analýzy kola, teorie a abecedy
- → bez řádku FAKTA; `docs/gramatika/KATALOG.md` (rozdělaný jinou relací) nedotčen

## 12. 10. 2026, noc (voynich, relace nad stránkami `remotefox_*.md`)

RemoteFox: zelený rámeček na stránce analýzy kola tvrdí, že `e` v řadě není; to už neplatí. Opraveno všude, kde to stálo, a pokus 28, který na tom měl závěr, je přepočítaný.

### 12. 10. 02:33 · Pokus 28 znovu: list f66r přes řadu a čtvrtý prstenec se sníženou abecedou (`f66r_reduced_alphabet.py`, `data/f66r_reduced_alphabet_run.txt`)
- změny ve skriptu: `c` už není mezi znaky, kterými kniha nepíše; bloky celé z přepisu RemoteFox z papíru přes `f57v_aligned_pair.blocks()` (dřív třináct řádků z přepisu a zbytek podle projektu; s celým přepisem se znaky od řádku 67 posouvaly o jeden, protože znak bez řádku šel jako řádek); znak sloupce `c` čten `e`, 195 čten 172; `p` řádku čteno jako `f` i při čtení přes kolo
- pokrytí čtvrtým prstencem: jak je psán 62,2 %, po snížení 94,0 % (dřív 51,3 % a 58,3 %); `e` je 35,6 % znaků; bez místa `q` 44, `al` 32, holé `a` 7, `am` 2 z 1 409
- natočení má 12 bloků z 15 (oběma směry `rary`, `qor`, `salf`, `fary`, `doly`, `qolsa`); 1 040 znaků výstupu
- jedna abeceda: index 0,0848, rozdané stejně nebo víc 14,5 %; zasazený list 0,0875, rozdané 5,0 % (dřív 0 %)
- inverze 44,4 %, rozdané 53,5 %; slovo sloupce 1 blok z 12, rozdané 35,5 %
- → čtení znak za znak nevychází ani s 94 % pokrytím; kontrola je na hraně, „jedna abeceda: ne“ je slabé; bez řádku FAKTA

### 12. 10. 02:33 · Sousední položky kola jako šev, přepočet s dnešním čtením (`f57v_seam_on_wheel.py`, `data/f57v_seam_on_wheel_run.txt`)
- po směru hodin 13 silných a 11 proti z 97 dvojic (dřív z 93), proti směru 6 a 25, po paprsku ven 4 a 23, dovnitř 3 a 20; ruka 1 po směru 8 a 11 (dřív 7 a 7), proti směru 2 a 20
- dvojici na kole má 54,0 % švů textu (dřív 53,9 %); po `y` 59,1 %, po `l` 56,7 %
- → závěr se nemění; bez řádku FAKTA

### 12. 10. 02:33 · Stránky (nic se neměřilo)
- `remotefox_analyza_kola.md`: zelený rámeček u řady (čtyři znaky z pěti), střídání začátku a konce 8 z 10, tabulka listu f66r má u řádku 21 `e`, pryč poznámky „do 11. 10. čtené `c`“
- `remotefox_analyza_spojeni_dokumentu.md`: `e` místo `c` u šestnáctého místa řady, znaku čtvrtého prstence a znaku 22 sloupce ve všech tabulkách a výčtech; věty, které stály na starém čtení (pokusy 17, 18, 19, 24, 25, 26, 27, teorie 4); samostatné znaky kola 72 % znaků textu; řádek teorie 4 pro `qotesy` z dnešního výpisu `f66r_column_words_run.txt`
- `remotefox_abeceda.md`: oddíl `e` a rámeček o lavicích podle pokusu 28; pryč „do té doby čtené `c`“
- otevřené: skripty pokusu 22 čtou přepis přes `his_lines()` a s celým přepisem by posunuly znaky (zapsáno v `TODO.md`)

### 12. 10. 02:46 · Spis `ZNACKY.md` rozpuštěn (žádný skript v repozitáři, nic se neměřilo)
- pokusy, deník a podklady (řádky 926 až konec) do `remotefox_analyza_kola_pokusy.md`, nadpisy o úroveň výš, kotvy stejné; nahoře legenda zkratek K1, K2, K3, z₀ a poznámka, na kterém čtení kola zápisy stojí
- do `remotefox_analyza_kola.md`: literatura před „Hypotézy k ověření“; pod hypotézy kusy teorie (bez zkratek kol, `e` a `m` podle dnešního čtení); na konec „Co je změřeno“ (tabulky tvarů a textu vedle značek sloučené, bez řádků, které mají na stránce vlastní oddíl: I61 až I71) a „Co se nepotvrdilo a co jsme stáhly“
- do `docs/pozorovani/bucket_korpus.md`: tabulka bitů po podobách a zadání bucket korpusu; do `remotefox_teorie.md` doslovný popis teorie
- 473 odkazů ve 37 dokumentech přepsáno; ve skriptech zmínky v docstringech; `scripts/build_site.py` má novou stránku v menu místo spisu
- nepřeneseno (jen v historii gitu, commit před tímhle): „Krátce“, „Co na listech je“ kromě literatury, „Formálně“, „Na čem měřit“, „Dvojice a slovo jako ukázka pravidla“, kroky z „Co dál“
- smazáno `docs/stav_prace.md` (předávka z 6. 10.)

### 12. 10. 03:30 · Třetí prstenec: `eeety` se čte `chety` (`scripts/f57v_reading.py`, čtení RemoteFox, nic se neměřilo)
- `READ` má `("prstenec3", "eeety"): "chety"`; puštěno 36 kreslicích skriptů, změnilo se 37 obrázků v `images/teorie/`, `images/cisla/f57v_prepis.svg`, `images/teorie/f57v_kolo_prepis.svg` a otočné kolo (`tools/f57v_kolo/`)
- převzaté výpisy, které se liší jen tímhle slovem nebo jeho důsledkem: `abeceda_table`, `f57v_frames_figure`, `f57v_quarters`, `f57v_readings_figure`, `f57v_two_wheels`, `f57v_words`, `f57v_words_elsewhere_figure`, `theory_page_figures`, `wheel_as_manual_figures`, `kolo_jako_navod_2026-10-10/hlavni/words_only_on_the_wheel_at_marks`
- `f57v_words`: jen na kole 23 slov z 60 (dřív 24), `chety` jinde 22krát, z toho 20 v běžném textu, první ani poslední v řádku nikdy
- `words_only_on_the_wheel_at_marks`: 16 slov, 14 vedle skupiny značek, 15 skupin z 21 (dřív 17, 15, 16)
- nepřevzato: `f57v_aligned_pair` (liší se hlavně tím, že přepis f66r z papíru je mezitím celý); nepuštěno: `f57v_ring_order`, `f66r_wheel_match`, `scribe_transitions` (výpisy držené ze starého čtení jako záznam měření)
- `f57v_turntable.leaf_rows()` čte přepis listu z tabulky výpisu `f66r_figure_run.txt`; do té doby čekal blok textu a padal
- → měření I88 a I89 jsou ze čtení `eeety` (zapsáno v `TODO.md`)

### 12. 10. 03:44 · Sloupec slov f66r proti latině pod záměnou jedna ku jedné (`scripts/f66r_column_latin.py`, `data/f66r_column_latin_run.txt`; voynich-fa, 12. 10. 2026 ráno)
- otázka RemoteFox: kdyby list byl ukázka šifrování, vlevo by stála otevřená slova, latina přepsaná do písma knihy; „nejde to constrainama odvodit jako sudoku?“
- slovník 20 284 slov (četnost ≥ 2, u = v, i = j) z 25 textů `data/period/latin_*`; patnáct slov sloupce, 14 znaků; hledání záměny jedna ku jedné s nula, jedním, dvěma slovy mimo slovník, strop 40 000 uzlů na úroveň
- sloupec: 13 a víc z 15 nedosáhne žádná záměna (úrovně 0 až 2 prošly celé); v delším běhu (strop 200 000, mimo výpis) prošla i úroveň 3, tedy nejvýš 11 z 15
- nula: 29 patnáctic slov odstavců stejných délek: 25 pod 13, 4 na 13; kontrola: 15 patnáctic latinských slov pod náhodnou záměnou: 14 z 15 třikrát, 15 z 15 dvanáctkrát
- → ne; latinu písmeno za znak by test poznal, sloupec zapadá hůř než náhodná slova knihy; nevidí zkratky, víc znaků za písmeno, jiný jazyk; FAKTA I92

### 12. 10. 08:16 · Čtyři pokusy s kolem a listem (voynich-fa, 12. 10. 2026 dopoledne; řešič sudoku opraven na nejtěsnější slovo první)
- jazyky (`f66r_column_languages.py`): 18 skupin z `data/period`; sloupec pod 13 z 15 v 16, kastilština a aragonština 13 z 15; nula 0 z 19 všude (kastilština 1 z 50, aragonština 0 ze 125); kontrola 15 z 15 všude; I92 přepsán (první čísla měla seříznutí hlášená jako nález)
- kotouč (`f66r_wheel_alphabet.py`, `f57v_index_setting.py`): abeceda v řadě × 720 natočení: sloupec 5 až 6 z 15, nula 1 až 6, kontrola 11 až 15; `v` pod poslední znak slova: index koincidence na nule (f66r 0,090 až 0,124 proti 0,086 až 0,135; ruka 1 0,079 až 0,114 proti 0,078 až 0,121), kontrola 0,15 až 0,24; políčka z prstenců 3 a 4 totéž; `vo` na prstenec 1: pokrytí 3,4 % a 37 % proti mediánu jiných kruhů 5,4 % a 41 %; I93
- páry (`mark_pairs_inverse.py`): překryv zbytků, 153 dvojic: `o d` vpředu −7,0 (3.), `o k` −4,8, `l o` +5,5, `y f` +5,8; vzadu `l m` +15,9, `o d` +15,0; `o`/`q` −17,7, `y`/`n` −32; I94
- čtvrtiny (`quarter_walk.py`, `quarter_walk_position.py`): dopředu z měnících se kroků 53,4 % proti 50,0 ± 0,3 (z +11), ruce 56/52,5/53; nula se švem z +13,5; půlky řádku z +5; A po místě 33 → 52 %; nula držící místo z −2,0 až +0,9: místo, ne stav; I95
- → slovo za písmeno a kolo jako abeceda ne; v řádku je spád od `e` k `a` daný místem slova

### 12. 10. 08:28 · Počet `e` a smyčka vysokého znaku podle místa v řádku (`line_position_profile.py`; voynich-fa, 12. 10. 2026)
- řádky 9+ slov, místa 1 až 8 od začátku a −2 až −9 od konce, nula slova přeházená uvnitř řádku
- počet `e` ve slovech s `e`: 1,42 → 1,37 (z +2,2); s lavicí za dvě 2,58 → 2,39 (z +5,5, hlavně místo 1)
- dvě smyčky mezi slovy s vysokým znakem: 0,30 → 0,44 (z −9,9 od začátku, +8,3 od konce); ruce −3,7 / −3,9 / −10,3
- kontrola jen `k`/`t`, bez `p`/`f`, bez prvních řádků: 0,27 → 0,38 (z −8,9); uvnitř E 0,24 → 0,34 (−6,5); uvnitř A 0,25 → 0,38 (−5,3)
- → `k`/`t` jde s místem v řádku, počet `e` ne; I96

### 12. 10. 14:36 · Osm nápisů středu kola proti deseti jazykům (`f57v_centre_languages.py`; voynich-fa, 12. 10. 2026 odpoledne)
- šest čtení znaků, nejvýš dva nápisy mimo slovník, nula 100 osmic slov knihy s délkami po přečtení, kontrola 10 osmic slov jazyka pod záměnou
- 0 zásahů z 60; nula 0/100 ve 49 kombinacích, nejvýš 15/100; kontrola 10/10 všude → I97
- sloupec f66r pod čtením „rodina a jeden znak“: 12 z 15 v každém jazyce, 17 záměn ve čtyřech rodinách u ofr, `ykeol` `qotesy` `sals` nesedí nikdy: délka slov, ne jazyk

### 12. 10. 15:52 · Slova prstenců kola proti deseti jazykům (`f66r_wheel_languages.py`; voynich-fa, 12. 10. 2026)
- pět sad, čtyři čtení znaků, nula 10 sad slov knihy stejných délek v glyfech
- prstence 3 a 4 se středem: 0 z 80; prstenec 1 druhá půlka 11–13 ze 14 v 7 jazycích, nula 2–8/10 → I98

### 12. 10. 17:00 · Písmeno navíc na začátku řádku proti švu (`line_start_seam.py`; voynich-fa, 12. 10. 2026 odpoledne)
- šev naučený uvnitř řádků, testovaný na (písmeno navíc, první glyf základu): A 0,24 bitu, B 0,36; nula −0,11 / −0,09; strop 0,51 / 0,62
- stejný směr (s→a/o, o→l, d→a), ostřejší, po písmenu navíc nikdy q; f49v −0,13 (20), f76r 0,08 (9) → I99

### 12. 10. 17:10 · Solver teorií nastavení nad páry znak–slovo (`wheel_pair_solver.py`; voynich-fa, 12. 10. 2026 odpoledne)
- 825 teorií × 9 zdrojů; kontrola 60/60 z +14, ale 76 rovnocenných (otoč B na A a čti pod B = čti proti A)
- listy a kolo: nejlepší z +2,3 až +3,2 (náhoda); kniha z až +12 (s→okal, d→aiin), proti přeházenému kolu z +1,3 až +3,0 → I100

### 12. 10. 17:18 · Graf středu jako krok, Mealy proti Moore, jemný posun (`quarter_graph_walk.py`; voynich-fa, 12. 10. 2026 večer)
- kroky mezi třídami E/EA/A/N: rozdíly 1–2 body od nuly; bity: třída 0,19–0,24, šev 0,11–0,23, třída+šev 0,28–0,46, + třída před nic
- t po řádku 0,29 → 0,39, po běhu třídy plocho → I101

### 12. 10. 17:29 · Texty stranou žíháním záměny proti 20 jazykům (`substitution_climb.py`; voynich-fa, 12. 10. 2026 odpoledne a večer)
- 126 jednotek 60+ glyfů, žíhání 6000×2, rozhodčí slovníkový podíl proti přeházené jednotce; kontrola jazyk pod klíčem medián rozdílu 0,42, 19/19 písmen
- jednotky medián 0,20, nad 300 glyfů do 0,29, nejdelší 0,14–0,24; vítěz 58× stará čeština (největší slovník) → I102

### 12. 10. 18:07 · Stav a rysy slova, znaky listů proti řádku (`state_key_content.py`, `leaf_sign_line.py`; voynich-fa, 12. 10. 2026 večer)
- opakovaná slova: celý stav 0,193/0,172, jen šev 0,464/0,420, jen čtvrtina 0,385/0,371 → skoro jen šev
- bity rysů se švem: první glyf 0,19, začátek 0,08, délka 0,05, smyčka 0,04, koncovka 0,02, poslední glyf 0,01, počet e 0,006; s místem do 0,016 → I103
- znak před řádkem proti profilu řádku na f49v/f76r/f66r: nic → I104; solver I100 přepočítán (parts chce tuple), stejný obraz

### 12. 10. 18:14 · Glyf jako mezera (`hidden_space.py`; voynich-fa, 12. 10. 2026 večer)
- podíl entropie glyfu za g vysvětlený glyfem před g: mezera 0,058; a 0,022, sh 0,034, t 0,037, k 0,043, p 0,054, ch 0,056; o/d/y/s/e 0,10–0,37 → I105

### 12. 10. 18:30 · Vysoký znak v lavici jako e + vysoký + e (`bench_gallows_as_e.py`; voynich-fa, 12. 10. 2026 večer)
- místo v řádku E 0,459, G 0,532, B 0,489; šev B–E 0,22 = B–G 0,22; drift v lavici 0,42 → 0,53 jako holý 0,30 → 0,42 → I106

### 12. 10. 18:34 · Lavice jako běhy e (`benches_as_e.py`; voynich-fa, 12. 10. 2026 večer)
- dvojčata: ch→ee 253/2412 typů, ch→e 394; sh→eye 0, sh→ee 156/1072, sh→e 233; místo E 0,489, C 0,506, S 0,431 (z −9) → I107; modrý blok na abecedě

### 12. 10. 20:16 · Obsahové proudy a lamač jako součin funkcí (`content_stream_climb.py`, `wheel_brute.py`; voynich-fa, 12. 10. 2026 večer)
- 16 proudů (poslední glyf, koncovka, počet e, jádro × ruky): bity po záměně = přeházené; skupiny podle prvního znaku totéž → I108
- lamač 7040 hypotéz nad f66r a rukou 1: špička statická, jen koncovky, 3,8 bitu, salát; kontrola 4. z 5280 → I109

### 12. 10. 21:12 · Stavba obsahu v pořadí po řádku (`content_sequence_mi.py`, `content_distance_profile.py`; voynich-fa, 12. 10. 2026 noc)
- nad nulou držící šev i místo: smyčky × e 0,042/0,038/0,050 (ruky 1/2/3), koncovka 0,029/0,051/0,038, vzdálenost 2 0,02–0,03
- profil ruky 1 plochý do 4 slov; rozptyl smyček mezi řádky 0,188 / 0,140 (z +7) → I110; stránka remotefox_sifra_zjisteni.md

### 12. 10. 21:24 · Holé c (`bare_c_as_e.py`; voynich-fa, 12. 10. 2026 noc)
- 110 výskytů, 48 % první ve slově, 64 % před t/k; profil nejblíž cth 0,32, od e 0,65 (vzorek e 0,07) → I111: načatá lavice, ne písmeno

### 12. 10. 21:33 · Barva řádku je barva stránky (`line_colour_sources.py`; voynich-fa, 12. 10. 2026 noc)
- stránka R² 0,22/0,26/0,27 (nula 0,06), odstavec totéž; řádek nad ním r +0,25–0,30, bez stránky +0,04 → I112, opravuje čtení I110

## 13. 10. 2026, noc

Nová relace po vyčerpání tokenů (restore z `/tmp`). Rychlá verze sudoku po stavech (`state_sudoku_fast.py`, přírůstkové skóre) prošla smoke testem a běží na noc; k tomu stránka pro RemoteFox, co lamač dělá a co vidí.

### 13. 10. 03:15 · Smoke test rychlého sudoku a start nočního běhu (`state_sudoku_fast.py`; voynich-fa)
- 30 řádků, ofr: 20 000 tahů kontrola NEPROŠLA (3,37 bitu, čistý text 3,02); 150 000 tahů prošla (2,97); rukopis zisk stavů +0,05, slovník 0,24; 3 700 tahů/s na 1 474 znacích
- noc: SAMPLE=250 (11 965 znaků, 64 stavů), MOVES=2 000 000, DRAWS=1; latin, ofr, oldczech, frm, mhg; POSITION=1 MERGE=1 ofr, latin (10 203 znaků, 248 stavů)
- stránka `remotefox_bruteforcer.md` se čtyřmi obrázky (`bruteforcer_figures.py`); bez řádku FAKTA, přijde I113 po doběhu

