# RemoteFoxova teorie

> !! **Text je šifra psaná jednoduchou pomůckou z otočných kol. Co slovo znamená, záleží na tom, jak jsou kola zrovna nastavená, a nastavení se bere z toho, co je už na stránce napsané.** Kolo na f57v je popis té pomůcky.

Krátce, co si RemoteFox myslí (stav k 7. 10. 2026; postup šifrování z 13. 10. 2026 je v oddílu [Latinka na řadě](#latinka-na-rade-postup-sifrovani)), a co to v měřeních podporuje a co ne. Podrobnosti a všechny pokusy jsou v [zápisech pokusů](remotefox_analyza_kola_pokusy.md). Kolo je hned pod tímhle odstavcem, na skenu i v přepisu.

## Kolo na f57v

![Kolo na f57v, přepis do latinky](images/teorie/f57v_kolo_prepis.svg)

![Kolo na f57v, sken s latinkou nad každým slovem](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

Dva obrázky téhož: přepis do latinky a sken s latinkou napsanou hned vně každého prstence, nad slovem, ke kterému patří, a u nápisů ve středu vedle nich (značky červeně, slova modře, čtyři znaky, které přepis vede jen pod číslem, fialově). Čtyři prstence kolem středu se čtyřmi postavami, čte se po směru hodinových ručiček. V tabulkách níž je číslo (169v, 170, 171, 172) vzácný znak, který v latinkovém přepisu nemá písmeno. Vlevo nahoře stojí vně kruhu jediné slovo, `dairal`.

> !! **Podrobný rozbor kola znak po znaku je na stránce [Analýza kola](remotefox_analyza_kola.md):** [kde ho čteme jinak než přepis](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription) · [řada sedmnácti znaků v prstencích 2 a 4](remotefox_analyza_kola.md#rings-2-and-4-signs) · [šestnáctý znak řady](remotefox_analyza_kola.md#the-sixteenth-sign-of-the-row-in-all-four-quadrants) · [pět znaků, které jsou v celém rukopisu jen tady](remotefox_analyza_kola.md#five-signs-that-are-only-here-in-the-whole-manuscript) · [prstence 1 a 3](remotefox_analyza_kola.md#rings-1-and-3-rewrite-rules) · [nápisy ve středu](remotefox_analyza_kola.md#centre-four-figures-and-eight-inscriptions) · [list naproti, f66r](remotefox_analyza_kola.md#folio-opposite-the-wheel-f66r)

> !! **List naproti kolu, f66r, přečetl RemoteFox znovu sám z papíru:** [přepis a čím se liší od přepisu ZL](remotefox_f66r_alt_prepis.md).

## Latinka na řadě: postup šifrování

> ?? **RemoteFox, 13. 10. 2026 (složeno z několika zpráv):** „Proto tam nikde ty znaky nejsou: když to šifruješ, tak mapuješ latinku na kolo 2 (zvenku). Proto dává smysl, že na řadě 2 jsou věci, co nikde v textu nejsou, a proto je tam čtyřikrát, aby byla dokola. Ty věci, co tam nejsou, jsou věci, co voynichština smaže. Něco jako: přelož na disku 2 (zvenku) písmeno na latinku, pak ho zamíchej natočením a transpozicí na kruhu 4, a pak převeď na voynichštinu na kruhu 1 nebo 3. A během šifrování řádku se kolem možná nerotuje, jen ho obcházíš dokola. Rotuješ s ním na začátku řádku, aby se nastavil klíč, nebo per stránku.“

Hypotéza z 13. 10. 2026, proti náhodě neměřená. Čísla o švu jsou přečtená z hotové tabulky (`data/seam_table_figure_run.txt`, ruce 2 a 3); počty písmen abeced jsou z hlavy.

![Kolo f57v rozdělené na dvě kola: vnější s prvním prstencem a řadou, vnitřní se třetím a čtvrtým prstencem a středem; vedle kresba z listu f66r](images/teorie/f57v_dve_kola.jpg)

Kroky 1 a 3 přes první prstenec leží na vnějším kole (modře), krok 2 a krok 3 přes třetí prstenec na vnitřním (oranžově). Otáčení mění jen to, co stojí pod čím mezi řadou a čtvrtým prstencem ([dvě kola po dvou pásech](remotefox_analyza_kola.md#the-wheel-as-two-wheels-of-two-bands-each)).

### Postup

| krok | kde na kole | co se dělá | co k tomu na kole stojí |
|---|---|---|---|
| 0. klíč | vnitřní kolo, prstence 3 a 4 | natočí se na začátku řádku, nebo jednou na stránku; uvnitř řádku se netočí | znak před řádkem: sloupec na f66r, šestice `p o r y e ɔ` třikrát na f49v, znak navíc u 24 % řádků (A21) |
| 1. písmeno na místo | řada sedmnácti, druhý prstenec | latinské písmeno se najde podle místa v řadě, 1 až 17 | řada čtyřikrát dokola, v každé čtvrtině stejná |
| 2. zamíchání | čtvrtý prstenec | čte se položka, která po natočení leží pod tím místem | znaky řady jednou a v jiném pořadí: 15 míst ze 17, chybí 169 a 172 |
| 3. převod do písma knihy | třetí prstenec nad položkou čtvrtého, nebo první nad místem řady | zapíše se, co tam stojí | slova a skupiny značek |
| obcházení | celé kolo po směru hodin | po řádku se jde čtvrtinu za čtvrtinou, s novým řádkem znovu od čáry začátku | slova s `e` za čarou, slova s `a` před ní |

- **Dělba práce:** písmeno vybírá místo v řadě, obcházení čtvrtinu, natočení to, co pod místem na vnitřním kole leží.
- **Znaky řady se neopisují,** jsou to popisky míst. Proto `v`, 169, 170, 171 a 172 kniha nepíše ([pět znaků](remotefox_analyza_kola.md#five-signs-that-are-only-here-in-the-whole-manuscript)).

### Proč latinka

| písmo | znaků |
|---|---|
| mladší futhark | 16 |
| arabská kostra bez teček | 15 uvnitř slova, 18 samostatně |
| irská latinka | 18 |
| ogham | 20 |
| italská latinka | 20 až 21 |
| hebrejské, syrské | 22 |
| latinka bez `j`, `w`, s `u` = `v` | 23 |
| řecké | 24 |

- **Do 17 míst řady se vejde latinka se samohláskami:** `a b c d e f g i l m n o p r s t v`. `k` a `q` jdou do `c`, `z` do `s`, bez `h` a `x`, `u` = `v`. Slévat znělost není potřeba.
- **Do 13 znaků se vejde jen latinka se čtyřmi samohláskami a slitou znělostí:** `a e i o` a `p/b`, `t/d`, `c/g`, `f/v`, `l`, `m`, `n`, `r`, `s`. Stejně slévá mladší futhark (`k/g`, `t/d`, `p/b` jednou runou, čtyři samohláskové runy).
- **Doložený vzor:** Fontana má abecedu šifry jako holou řadu znaků po pořádku, bez latinského písmene; otevřenou stranu dává jen pořadí ([čím je psané kolo samo](remotefox_analyza_kola.md#what-the-written-wheel-itself-is)).
- **Abecední pořadí** (konstrukce, na kole pro ni nic není): místo k je k-té písmeno; pět míst, kterými kniha nepíše (5, 10, 13, 14, 17), by byla `e`, `m`, `p`, `r`, `v`.

### Co s tím sedí

- **Abeceda textu v řadě chybí:** `q`, `ch`, `sh`, `n`, `i`, `s` a rodina `a` v řadě nejsou. Výstup z řady nejde.
- **Řada je čtyřikrát:** otevřená strana je po ruce v každé čtvrtině; vnitřní kolo má s čím lícovat, ať dojede kamkoli ([začíná se zespodu](remotefox_analyza_kola.md#it-starts-from-below-the-inner-wheel-is-turned-the-outer-is-read-and-hence-the-row-is-four-times)).
- **Obcházení po řádku je vidět v písmu:** slova s `e` u začátku řádku, slova s `a` u konce, `k` před `t`, na každém řádku znovu (I95, I96). Na prstencích 1 a 3 leží za čarou začátku slova s `e` (10 ze 13) a před ní slova s `a` (11 z 12).

![Kolo f57v na skenu s přepisem; slova s e jsou modře, slova s a červeně, slova s obojím fialově. Čtyři paprsky ukazují hranice kopií řady](images/teorie/f57v_slova_s_e_a_s_a.jpg)

- **Cestu říkají postavy:** pohledy 1 → 2 → 3 → 4 → 3; do čtvrtiny 1 neukazuje nikdo ([ruce a pohledy](remotefox_analyza_kola.md#hands-and-gazes-of-the-figures)).
- **Klíč na řádek, ne na stránku:** na f66r chce `rary` vnitřní kolo o 157°, `dary`, `qotesy` a `ykaly` ho čtou nakreslené.

### Co z toho plyne

- **Prstence 1 a 3 nejsou zaměnitelné.** Slovo prvního stojí nad místem řady napevno a natočení na něj nesáhne. Slovo třetího stojí napevno nad položkou čtvrtého a k písmenu se dostane až přes natočení. Zamíchaný je jen výstup přes třetí prstenec.
- **Čtvrtý prstenec slévá.** `l` v něm stojí pětkrát, `y` a `s` třikrát (`s` v řadě není), a má 35 položek proti 68 místům řady. Víc písmen padne na totéž: časté tvary a stejný popisek u různých věcí.
- **Čtyři kopie řady dávají čtyři převody.** Pod týmž místem leží v každé čtvrtině jiná položka čtvrtého prstence ([loukotě](remotefox_analyza_kola.md#spokes-what-lies-under-which-sign-of-the-row)).
- **Uvnitř řádku se střídají čtyři převody podle místa,** ne podle předchozího slova. Totéž písmeno dá na začátku řádku jiný výstup než na konci; na stejném místě dvou řádků se stejným znakem před sebou stejný.
- **Psané slovo unese dvě až tři latinská písmena:** 4,4 znaku po 1,9 bitu proti 2,7 až 3,5 bitu na písmeno (A6, A2). Vychází slabika na slovo; jednoslovný popisek je slabika nebo zkratka.
- **Šev přestává být klíč.** Konec slova nic nenastavuje. Dešifrování posledním znakem jako klíčem slova neprovázalo ([pokus 23](remotefox_analyza_spojeni_dokumentu.md#experiment-23-decryption-by-the-last-sign-of-the-previous-word-without-knowing-the-wheel)).

### Šev jako krok po řadě

![Sedmnáct znaků jedné kopie řady vyříznutých ze skenu vedle sebe, pod každým číslo místa, čtení a čtyři čísla z textu knihy: kolik slov jím začíná, kolik jím končí, kolik prvních slov řádků a kolik prvních slov odstavců jím začíná](images/teorie/f57v_rada_zacina_konci.jpg)

Kolikrát častěji než jinde začíná další slovo daným znakem, pro první čtyři místa řady:

| konec \ začátek | `o` (1) | `l` (2) | `d` (3) | `r` (4) |
|---|---|---|---|---|
| `-o` (1) | 0,27 | **3,91** | **3,39** | **5,60** |
| `-l` (2) | 0,86 | 0,78 | 1,17 | 0,81 |
| `-d` (3) | 0,89 | 1,23 | 0,52 | 0,74 |
| `-r` (4) | 1,24 | 0,25 | 0,33 | 0,23 |

- **Po `-o` jdou `l`, `d`, `r`:** tři místa řady hned za `o`. 460 dvojic.
- **Dozadu po řadě nic nad 1,3; tentýž znak všude pod 1.**
- **Od `-l` a `-d` dopředu nic:** 1,17, 0,81, 0,74. Krok po řadě vysvětlí jeden řádek tabulky.
- **Hypotéza k tomu: kraje slova nesou polohu, jádro zprávu.** Na třetím prstenci stojí jedno jádro v rámech po řadě `o`, `l`, `d`, `r` (`okeeod`, `lkeeol`, `dkedar`, `rkedam`), a kniha píše totéž slovo pod `o` a hned za ním pod `l` sedmkrát ([rámy](remotefox_analyza_kola.md#hypothesis-the-rings-show-frames-around-one-core-and-the-pair-of-marks-is-a-frame-written-separately)).
- **Hlavní objem švu z řady není:** po `-y` jde `qo` (8 778 dvojic), po `-n` jde `ch` a `o`, po `-s`, `-r` a `-d` jde `a` (4,72, 3,28, 2,34). `q`, `ch`, `n` a `a` v řadě nejsou; tenhle šev by vznikal až v kroku 3.

### Kde je v řadě `a` a které `r` je `s`

> ?? **RemoteFox, 13. 10. 2026:** „`v` skoro určitě nebude `a`. `a` bude `169v`, 170, 171 nebo 172; `v` to teoreticky být taky může, ale nevím.“ A k dvěma `r` řady (4. a 12. místo): „Ono to oboje vypadá jako 2, reálně to nedává smysl a jedno z toho bude muset bejt `s`.“

Pravidlo z řádku `-o`: další slovo začíná jedno až tři místa za koncem předchozího. `a` jde po `-s` 4,72krát, po `-r` 3,28krát, po `-d` 2,34krát, po `-e` 0,44krát, po `-y` 0,14krát.

| kandidát na `a` | místo | co říká šev |
|---|---|---|
| `169v` | 10 | nesedí: `r` je šest míst před ním, druhé `r` dvě za ním |
| 170 | 13 | sedí, když háček na konci slova je dvanácté místo: krok o jedno; `y` dvě místa za ním, `e` tři |
| 171 | 14 | sedí stejně, krok o dvě; `y` hned za ním. Ve čtvrtém prstenci stojí `171` `ar` těsně u sebe |
| 172 | 17 | proti: leží dvě místa za `y` a jedno za `e`, a po těch `a` skoro nejde |
| `v` | 5 | sedí s `r` na čtvrtém místě: krok o jedno, od `d` o dvě |

Které ze dvou míst je `s`, šev nerozhodne:

| | 4 = `r`, 12 = `s` | 4 = `s`, 12 = `r` |
|---|---|---|
| po `-o` další slovo o tři místa dál | `r` 5,60 | `s` 2,34 |
| háček a hned za ním `a` na 170 nebo 171 | `-s` → `a` 4,72 | `-r` → `a` 3,28 |
| značky, které vyjdou jako sousedé | `s y` (12 a 15) | `a r` (13 a 12) |
| co zůstane bez místa | `-o` → `s`, `-r` → `a` | `-o` → `r`, `-s` → `a` |

- **První volba vysvětlí dvě nejsilnější dvojice, druhá dvě slabší.** Obě stojí na tom, že `a` je 170 nebo 171, a to je vybrané podle háčku na dvanáctém místě: zčásti kruh.
- **Rámy třetího prstence jdou `o`, `l`, `d`, `r`:** čtvrté slovo, `rkedam`, začíná `r`.
- **`r` a `s` se ve švu chovají stejně z obou stran:**

| | `r` | `s` |
|---|---|---|
| začíná slovo po `-o` | 5,60 | 2,34 |
| začíná slovo po `-y` | 1,57 | 1,40 |
| jako konec, před `a` | 3,28 | 4,72 |
| jako konec, před `o` | 1,24 | 1,16 |
| jako konec, před `y` | 1,19 | 1,27 |

- **Čtení, při kterém se vybírat nemusí:** háček je jeden znak na dvou místech řady. Čtvrté místo dává, že přichází po `-o`, dvanácté, že po něm jde `a`.
- **Deváté místo, `f` / `p`:** jediné místo řady, které se mezi kopiemi mění, a spořádaně (`f`, `f`, `p`, `p`): jedno místo pro dvě písmena. `k`/`q` to spíš není (latinka má na ten zvuk tři písmena a slila by je do `c`); `u`/`v` nebo `i`/`j` jsou v dobovém písmu jedno písmeno ve dvou tvarech.

### Co nesedí

- **Znaky, kterými kniha nepíše, stojí i mimo řadu:** `v`, 170 a 171 ve čtvrtém prstenci, 172 a `vo` ve třetím, `v`, `vs` a `v r` v prvním.
- **Dvanáct znaků řady kniha píše běžně.** Otevřená strana a výstup sdílejí písmo; znak řady v textu pak neznamená písmeno, na jehož místě v řadě stojí.
- **Třetina míst nemá v nakreslené poloze na co padnout:** z 68 loukotí padne ve čtvrtém prstenci 24 na znak, 21 na slovo a 23 do mezery.
- **Test se stavem „místo slova v řádku“ u rukou 2 a 3 nic nenašel** (I42); měřil, jestli stav mění, co po slově následuje, ne střídání převodů.
- **Při abecedním pořadí vyjde deváté místo na `l`,** ne na dvojici písmen.

### Co z toho odvozuji (Claude, 13. 10. v noci)

RemoteFox: „kdybych to chtěla jako člověk použít, tak asi nějak takhle, a zvládne to i blbej mnich ve 14. století“. Beru to jako sítko a dívám se, co z postupu plyne a co z toho text potvrdí.

- **Všechny lamače po znacích padly stejně, a to je samo o sobě zpráva.** Deset variant kola a celá rodina „znak → písmeno, klíč podle stavu“ dávají s kolem horší čtení než bez kola a zisk v šumu. Kdyby jednotkou šifry bylo slovo (slabika na slovo, jak stojí výš: 4,4 znaku po 1,9 bitu = dvě tři latinská písmena), lamač po znacích nemá co vidět, ať je kolo jakékoli. Nerozhodnuté zůstává jen čtení přes prstence 1 a 3 (`lamac_teorie.py`, běží).
- **Počty sedí na slabiku se stavem.** Kniha má 7 000 typů slov. Při 4 čtvrtinách × 17 otočeních je to 68 nastavení × 103 slabik; bez otáčení, jen s obcházením, 4 × 1 750. Rámů slova (začátek × koncovka) je 123 typů, účinně 58 (5,85 bitu); jader 1 904 typů, účinně 74 (6,2 bitu), 281 s pěti a více výskyty. Rám má velikost nastavení, jádro velikost slabikáře.
- **Rám ale není nezávislá značka nastavení.** I(rám; jádro) = 2,29 bitu proti 0,97 se zpřeházenými jádry: jádra s `k` berou `qo·`, s `t` `o·`, `ch` a `sh` berou holý rám. Buď jádro nese kus polohy taky (tvůj přepínač `k`/`t`, `p`/`f` uprostřed čtvrtiny), nebo rám není nastavení.
- **Obcházení čtvrtin po slovech v rámech vidět není.** Stejný rám ve vzdálenosti 4 slov: 3,83 % proti 3,72 % zpřeházeným (z = +0,7). Ve vzdálenosti 2 ano (4,26 % proti 3,76 %, z = +5), ve vzdálenosti 7 a 8 méně než náhodou (drift po řádku, I95, I96). Kdyby se šlo po čtvrtinách po písmenech, perioda by byla uvnitř slova, ne mezi slovy.
- **Otočení o jedno na řádek v rámech vidět není.** I(rám; pořadí řádku na stránce) = 0,207 proti 0,196 (z = +3), a to je hlavně první řádek odstavce (`p`, `f`).
- **Co by dělal mnich.** 35 000 slov po písmenech přes dvě kola s otáčením a obcházením je týdny práce a účetnictví, které by nechalo stopu v rámech. Co dobový písař umí rychle, je tabulka: slabika nebo slovo → značka, s pár sloupci podle polohy. Kolo pak není počítadlo, ale pomůcka paměti na **pořadí rámů**: po konci jakém jaký začátek (tabulka švu, kterou text drží celý), a dvojice značek na prstencích 1 a 3 jsou její příklady (I90). Moje čtení: šifra je slabikář s rozvrhem rámů; obsah sedí v jádře, rám říká, kde v rozvrhu jsme, a kolo je rozvrh.
- **Rozpočet informace (I119):** slovo nese 10,0 bitu, rám 5,85 a jádro při známém rámu 5,07. Šev ubere rámu 0,17 bitu, místo v řádku 0,11, jádru kontext nic. Slovo jazyka nese samo 9,5 až 12 bitů a v textu 8 až 11, slabika 8 až 9 a v textu 6 až 7,7, písmeno 4 a v textu 3. Slovo rukopisu je tedy velikostí slovo jazyka, ne slabika; ale slovo jazyka ztrácí z předchozího slova 1 až 2 bity a slovo rukopisu 0,2. Čtení proti tvé teorii: buď je jednotkou slovo a pořadí slov nenese nic (seznam, přeskládání, nebo tabulka, která se mění po slovech), nebo rám je 5,9 bitu nastavení, které v textu před ním vidět není, a jádro je 5 bitů obsahu, menší než slabika v textu (6 až 7,7).
- **Co to rozhodne:** lamač jádro → slabika (klíč nad 300 nejčastějšími jádry, 1 až 3 písmena, rámy stranou; nula zpřeházená slova; kontrola jazyk psaný slabikou na slovo s rámy podle švu). Vedle toho tvoje oko: jsou popisky v herbáři jedno slovo? Slabika na slovo by z jednoslovného popisku dělala dvě tři písmena, jméno rostliny to být nemůže; slovo na slovo (nomenklátor) ano.

→ `scripts/frame_core_counts.py`, `data/frame_core_counts_run.txt`, `scripts/information_budget.py`, `data/information_budget_run.txt`, FAKTA I118, I119

### Co se tím mění proti postupu z 6. 10.

- **Kolo se po každém slově nenastavuje posledním znakem.** Nastaví se na začátku řádku a pak se obchází.
- **Prstence 1 a 3 do šifrování vstupují:** je to výstup kroku 3, ne jen pravidla stranou.
- **Řada není zásoba znaků nastavení,** je to otevřená strana.

## Kolo jako pomůcka, chybějící listy a stavební kameny (24. 10. 2026)

> ?? **RemoteFox, 24. 10. 2026 (z rozhovoru):** „to jak se na něm opakují řady písmen, z nichž některý jiný nejsou nikde jinde, na různých prstencích … čekal bych, že to bude šifrovací pomůcka, nevím, co by to bylo jinak, a nemá to žádný astronomický ilustrace“; „to kolo je graficky komplikovaný … brkem na pergamen spíš mnoho hodin, ne něco, co děláš pro srandu. a je velmi specifický“; „‚před Albertim‘ není argument“ (rukopis někde ležel, Alberti ho mohl vidět); číslice u sloupce f49v „tam připsal někdo později, kdo to zkoušel luštit“, „mohl mít chybějící stránky rukopisu, ze kterých bylo všechno jasný … a jen si to počítal vedle“; „proto máme jen f66r, co už je tak komplikovaný, že to člověk úplně neodhadne. ale pořád by mělo jít použít“.

### Co je ověřené z dat

- **Ze složky H zbyl jen vnější obal.** Podle hlaviček přepisu ZL má složka H dnes listy f57, f58, f65, f66; čísla f59 až f64 chybí. Foliátor číslo psal souvisle 57 až 66, takže složka měla deset listů (pět vnořených dvojlistů). Zbyl vnější dvojlist f57/f66 (kolo a f66r) a f58/f65; **tři vnitřní dvojlisty, dvanáct stran mezi kolem a f66r, chybí** a ztratily se až po foliaci. Předpoklad: foliátor čísla nepřeskakoval. Další díry ve foliaci: f12, f74, f91, f92, f97, f98, f109, f110 (`MANUSCRIPT.md`).
- **Číslice 1 až 5 u sloupce f49v** mají tvar jako čísla folií (RemoteFox, okem): pravděpodobně pozdější ruka foliátora, nerozhodnuto. Inkoust je stejně sytý jako znaky sloupce (`docs/pozorovani/cisla.md`). Číslice k sobě vzal druhý až šestý znak, ne první: ten, kdo je psal, četl sloupec jako uspořádanou řadu. Na kole f57v ani na f66r arabské číslice nejsou.

### Co doplnila Claude (z literatury, z paměti, v projektu neověřeno)

- Jediná dobová alternativa ke kolu jako šifrovací pomůcce jsou lullovská kola (kolem 1300, soustředné kruhy s písmeny pro kombinace pojmů). Mají ale každé písmeno na prstenci jednou; řada čtyřikrát dokola na prstenci 2 ukazuje spíš na stav podle polohy. I u lullovského kola by slovo vznikalo z kroků kola (kanon, pravidlo 1).
- Pergamen 1404 až 1438 (radiokarbon, Arizona 2009); Albertiho disk 1467 (vnější prstenec stojí, vnitřní se točí; indexové písmeno v textu říká nové nastavení; číslice 1 až 4 pro kódovou knihu 336 frází). Homofony v kancelářské šifře už 1401 (Mantova, Simeone de Crema). Cimbuří s vlaštovčími ocasy na listu růžic se čte jako stopa severní Itálie. Prostředí sedí; jestli se Alberti inspiroval Voynichem, rozhodnout nejde.
- Albertiho stojící vnější a otočný vnitřní prstenec odpovídá tezi „dvě kola po dvou pásech“; indexové písmeno odpovídá znaku navíc na začátku řádku (I99, I159). Obojí v hrubé síle běží (indikátor + krok).

### Stavební kameny šifrového textu (zadáno 24. 10. 2026, hotovo)

> ?? **RemoteFox:** „jde nějak rozložit ta voynichština na základní stavební kameny ciphertextu, ať vidíme, jestli a kam to sedne na kole, případně jaký jiný kolo to skládá?“

Tři kroky: (1) rozložit slova bez kola na kusy, které se opakují (po rukách, v abecedě kola), s kontrolou na textu známého stroje; (2) zjistit, jestli se každý kus dá složit pár kroky po kole, proti zamíchaným kolům; (3) z toho, co ve slovech následuje po čem, poskládat kruhové pořadí a porovnat ho s prstenci f57v.

**Výsledek (24. 10. večer, I182): rozložit to jde, ale na pořadí kola nezáleží. Ne pro tyhle tři míry, kontroly prošly.**

- **Kameny existují.** Slovo ruky 2 je z 39 % jeden kus, z 54 % dva, z 6 % tři. Nejčastější kusy ruky 2: `y` (57 % na konci), `ol`, `qok` (99 % na začátku), `o`, `dy`, `l`, `eedy`, `or`, `eeedy`, `aiin`. Příklady: `qokedy` = `qoke|dy` (200× přesně takhle), `qokeedy` = `qok|eedy` (197×), `ytoldy` = `y|tol|dy`, `eeoteey` = `ee|ot|eey`. Na textu ze stroje kola (s cizími kusy a 4 % lokálních chyb) metoda najde řezy s F1 0,85 až 0,88 a vlastní kusy stroje celé v 95 až 100 %.
- **Na kole se dají najít:** `qok` = prstenec 1 `qokar`, jednotky 1→2→3, souvisle; `ol` = prstenec 1 `ofol`[3→4]; `eedy` = prstenec 1 `dseedy`[3–6]; `dy` = `d` řady a paprskem `saly`[3]; `daiin` = prstenec 3 `daiin`. `qot` už souvisle ne (6 kroků navíc, `t` za `qo` na kole není); `kain` na kole vůbec (je tam jen `aiin`, ne `ain`).
- **Ale přeházené kolo je najde stejně dobře.** Souvisle leží 79 až 92 % kusů na f57v i na kole se stejnými položkami v jiném pořadí nebo v jiných prstencích (z −0,6 až +0,7; kontrola, kde stroj opravdu chodí po prstenci, dá z +9,8 až +11,8). Kusy nosí obsah položek, a ten vypadá jako běžná voynichština, ne jejich pořadí.
- **Kusy nejsou celé položky kola:** jen 6 až 10 % kusů je slovem kola, náhodná slova textu jsou jím ve 22 až 34 % (z −4,1 až −6,4). Tvůj příklad „`a` → opíšu `aiin`“ jako stroj „celá položka“ by dal z +8,2; rukopis tak nepíše.
- **Jaké kolo by to skládalo:** z přechodů se řada sedmnácti nevrátí (nejlepší cyklus sdílí s řadou 0 až 3 z 10 párů; u stroje, který po řadě chodí, se vrátí). Nejlepší cyklus rukopisu je `o l k e d y t m r p` – to je pořadí uvnitř slova (`olkeedy`), ne kolo.

Meze: test vidí jen stroje, které vydávají souvislý úsek prstence, celou položku nebo jdou po řadě. Stroj, kde písmeno a otočení určí místo jinak (Alberti: písmeno → místo na otočeném kole, krok po písmenu), přechody kusů na pořadí kola vázat nemusí; ten tímhle nevyloučíme. Seriace jen pro řadu, ne pro prstence 1, 3, 4. → `scripts/cipher_units.py`, `data/cipher_units_run.txt`

## Co si myslím

### Postup psaní

> !! **RemoteFox, 6. 10. 2026, doslova:** „Máš vnější kolo (1) nastavené po stránkách nebo něčem takovém, nastavíš kolo (2) na první písmeno řádku, co si vymyslíš, aby nebylo stejné jako předchozí písmeno, vezmeš text, co máš, převedeš ho po [slovech, slabikách, písmenech, nevím], výstup je jedno slovo. Možná než to zapíšeš, tak to převedeš nějakou transpozicí, alá ty lidi, co na sebe míří uprostřed: když je to `qo-`, tak uděláš `y-` nebo co. Zapíšeš, vezmeš poslední znak předchozího slova, nastavíš kolo 2, opakuješ. Tohle je jedna hypotéza. Možná děláš transpozici předtím? Možná máš o kolo navíc, jedno, co rotuješ po každém slově?“

1. Na začátku řádku si vymysli znak, jiný než na začátku řádku nad ním, a zapiš ho.
2. Nastav jím kola. K tomu je ještě jedno kolo na arch nebo stránku, nebo je to čtvrtina těch kol.
3. Z kol vyjde kořen slova.
4. Začátek slova se vezme podle slova před ním.
5. Pravidlo, jehož ukázka je ve třetím prstenci kola, vyrobí ke kořenu koncovku.
6. Zapiš, pootoč kolem o kousek, pokračuj. Na konci řádku reset.

### Proč tomu věřím

- **Popisky.** Stejný popisek stojí u úplně různých věcí. Něco se tedy nastavuje po stránkách a stejný zápis pak znamená jinde něco jiného. Popisek je normální slovo se znakem nastavení na začátku.
- **Bylo to primitivní.** Žádná matematika, žádné velké tabulky. Pět různých písařů u svíčky zvládlo tak pět kroků.
- **Pokazili to.** Co je v textu moc časté, je stopa po tom, jak s pomůckou zacházeli: točili málo a vraceli na výchozí polohu. Během řádku ne víc než o čtvrt kruhu, jinak by to nešlo číst zpět.
- **Šifra není rozvláčná.** Slabika nebo slovo na slovo, jinak by jednoslovné popisky nic neříkaly.
- **Statistiky to neuvidí.** Řádků se stejným znakem je na stránce málo a druhé kolo to po stránkách zamíchá.

### Jak čtu list s kolem

- Je to návod, možná jen popis principu. Nikdo nekreslí kružítkem něco zbytečného.
- Druhý a čtvrtý prstenec jsou znaky, tedy to, čím se točí. První a třetí jsou text, a jsou jedna věc: sada rewrite rules, která se nevešla do jednoho prstence. Do šifrování samy nevstupují, říkají, jak přepisovat.
- Slovo `dairal` vně kruhu je začátek.
- Na kole je jen omezená sada znaků, a jsou to znaky nastavení. Zbytek písma vzniká až transpozicí.
- Dvojice před slovem jsou dvě samostatné věci (`o d`, ne `od`). `o d okeeod` a `l o lkeeol` ukazují, jak se slovo skládá.
- Střed je obrázek slova „transpozice“: úprava slova samého, ne přehazování slov.

## Co je z toho vidět v tvarech slov

V tvarech slov mají stopu dva kroky: konec slova nastavuje začátek dalšího (+7 bodů u rukou 2 a 3), a stránka posouvá, které koncovky se píšou. Začátek ale není jen ozdoba podle předchozího slova, zbytek slova o něm říká víc. Koncovku neurčí ani zbytek slova (uhodnout jde třetina), ani předchozí slovo.

| krok | co je v textu vidět | kde |
|---|---|---|
| začátek slova podle slova před ním | ano, zčásti: ze zbytku slova jde uhodnout 63 % začátků, s koncem předchozího slova 69 %; pravidlo, které by začátek určovalo celý, by dalo 94 %. U ruky 1 slaběji | I55, I57 |
| koncovka z kořene podle pravidla | ne takhle: ze slova bez koncovky jde uhodnout třetina koncovek, týž kořen bere víc koncovek; předchozí slovo nepřidá nic | I56 |
| stránka nebo arch něco nastavuje | stránka posouvá, které koncovky se píšou (+4 body); u začátků je rozdíl mezi stránkami hlavně rozdíl rukou | I57 |
| znak na začátku řádku nastavuje řádek | u rukou 2 a 3 v tvarech slov nic; u ruky 1 slabá stopa přes celý řádek, otevřené | I57, I59 |

Čísla jsou z hádání části slova na řádcích, ze kterých se neučilo; „body“ jsou rozdíl proti textu, kde je ta část slova rozdaná znovu. Stav, který by měnil význam slova a tvar nechal, tímhle vidět není.

## Co to podporuje

| co | číslo | kde |
|---|---|---|
| pomůcka se stavem schová pořadí řeči a jde přitom číst | návaznost slov klesne desetkrát až dvacetkrát, se slovem jako jednotkou na úroveň rukopisu; čtení zpět 99 % | I39 |
| na kole jsou znaky z okrajů | 21 druhů znaků z 23 zařazeno shodně, náhodou jednou z deseti tisíc | I44 |
| kolo a sloupce na f49v a f66r patří k sobě | sdílejí zásobu tvarů značek; kolo a f66r jsou jeden arch | E22 |
| stejný popisek u různých věcí | 75 slov ze 121 | I28 |
| konec slova řídí začátek dalšího, jen uvnitř řádku | `qo-` po slově na `-y` v 52 %, jinak v 17 % | D6 |
| řádek nezačíná stejným znakem jako řádek nad ním | stejný první znak pod sebou 230krát místo 434, u všech tří rukou | I46 |
| začátek chybí tam, kde by zdvojil znak před sebou | `o` po slově na `-o` čtyřikrát řidčeji (28 z 227 místo 117), `s` po `-s` skoro nikdy (1 ze 157); u všech rukou | I47 |
| točilo se málo | jen kola točená málo nechají četnosti jako v rukopisu | I39 |
| čtvrtiny se dají poznat | řada není čtyřikrát stejná, devátý a šestnáctý znak se liší | [zápis](remotefox_analyza_kola.md#the-sixteenth-sign-of-the-row-in-all-four-quadrants) |

## Co to nepodporuje

| co | číslo | kde |
|---|---|---|
| poslední znak slova sám tabulkou neotáčí | u rukou 2 a 3 nic (8,7 proti 66, které by dala tabulka) | I36 |
| znak na začátku řádku sám nic nenastavuje | u rukou 2 a 3 −1,4 až +0,8 odchylky, tabulka by dala 8 až 10; a tvar slov svého řádku u rukou 2 a 3 neřídí (−0,3 až +0,6 bodu; předchozí slovo +7; pravidlo ve čtvrtině slov by dalo +2 až +4, v desetině by vidět nebylo). U ruky 1 je to jinak, viz „Co se nedá rozhodnout“ | I42, I57, I59 |
| kolo stránky jako jednoduché dělení stránek do pár skupin vidět není | stránka po dvou a po čtyřech, líc a rub, arch po dvou a po čtyřech, druh stránky, složka: u rukou 2 a 3 −0,2 až +1,7 odchylky, náhodná dělení −1,6 až +1,9; kolo o čtyřech polohách by dalo +2,8 až +8,1 bez nulových slov (deset rozdání, jedno pod +4) a +1,3 až +5,5 se čtvrtinou (dvakrát ze šesti nerozeznatelné od náhodného dělení). Kolo o pěti a devíti polohách (druh stránky, složka) by test bez nulových slov poznal taky, u dvou poloh (líc a rub) jen to, že nějaké kolo je; se čtvrtinou nul jen někdy | I50 |
| vymyšlený znak není „znak navíc“ | vyhýbání patří prvnímu znaku řádku jako takovému, i u řádků bez znaku navíc; znak navíc sám se vyhýbá jen slabě a nejde v pořadí řady | I46, A23 |
| pravidlo, které by z kořene dělalo koncovku, v textu není | ze slova bez koncovky jde uhodnout jen třetina koncovek (35 až 41 %; jádro říká 0,83 až 0,87 bitu z 2,2); týž kořen bere víc koncovek | I56, G10 |
| začátek slova není jen ozdoba podle stavu z předchozího slova | ze zbytku slova a konce předchozího slova jde u rukou 2 a 3 uhodnout 69 % začátků, plné pravidlo by dalo 94 %, zbytek slova sám 63 %; u ruky 1 je vazba slabší (+2 až +6 bodů nad text bez vazby proti +7 až +15) | I55, I57 |
| zdvojení nevysvětlí celý šev | pro `y` platí jen u ruky 1, pro `d` nestále; stejně silná vyhýbání jsou i bez zdvojení (`d` po `-r`) | I47 |
| šev není pootočení jednoho kola | po různých koncích jsou začátky různě nerovné (2,2 až 3,2 bitu) | I43 |
| pomůcka nepíše text jako rukopis | 10 až 25 měr z 36, kus rukopisu má 34 až 36 | I39, I40 |
| doslovné kolo text nepřečte | pokryje desetinu slov a polovinu až dvě třetiny znaků | I32 |
| pravidlo pro koncovku | sedí jen ta dvě slova; jinde na kole ani v textu ne | I31 |
| značka před slovem jako nastavení | stejně dobře vychází „první znak slova psaný zvlášť“ | I38 |
| znaky kola jako nastavení | „plná písmena proti tahům“ vysvětlí tutéž sadu o znak líp | I44 |
| první znak popisku jako klíč ke zbytku | konec slova neurčuje (0,1 odchylky, pravidlo by dalo 6); podobnost zbytků je stavba slov | I48 |
| popisky jako důkaz | stejně by to vypadalo, kdyby popisek nenesl nic; totéž slovo stojí u dvou věcí i na jedné stránce | I28, I29 |
| otočit to a přečíst | první lamač nerozlouskl ani vlastní pomůcku | I41 |

## Co se nedá rozhodnout

- **Obě kola naráz.** Žádná vrstva sama u rukou 2 a 3 nemění, co po slově následuje. Zbývá přesně to, co teorie tvrdí: že se význam mění až s archem a stavem dohromady. Na to je textu málo (I42): tabulku měněnou archem i znakem naráz test u devatenácti archů nevidí a neuvidí: chybí dvojnásobek až čtyřnásobek slov na jeden arch, a to další text nepřinese (I53); kolo o čtyřech polohách by většinou viděl (I50). S kolem stránky zjednodušeným na pár skupin stránek (I50) vyšlo nic, ale jen pro dělení, která jsme uměli vyjmenovat. Najít dělení z textu bez hádání se nepovedlo (I52): hledání zasazené kolo najde nanejvýš zčásti a zkouška na půlce textu ho nepotvrdí. Kandidát, který přijde odjinud (třeba z kresby na stránce), se ověřit dá.
- **Otočit pomůcku.** První lamač (podle četností) nerozlouskl ani vlastní pomůcku (I41, I49). Druhý, který hledá podle návaznosti, ji zčásti rozlouskne: se známou čtvrtinou stránky a 48 tisíci slov čte 35 až 90 % slov, při 24 tisících 27 a 48 % u kol točených málo (jednotlivé běhy); bez znalosti čtvrtiny stránky, což je případ rukopisu, nic (I54). Třetí lamač nastavení stránek hledat umí, ale najde ho jen ve 4 případech z 12, a tentýž případ dá při jiném rozdělení řádků 65 %, 8 % a 2 % (I58). Z návaznosti se kolo poznat dá; spolehlivě a z textu délky rukopisu zatím ne. Na rukopis puštěn nebyl.
- **Jsou osamělé znaky v textu značky nastavení?** Dvě třetiny visí na skenech na sousedním slově. Třetina má obě mezery jisté; značky na kole ale nestojí dál než krátká slova na kole, takže odstup značku od krátkého slova neodliší (I45, I60).
- **Ruka 1.** Psala kolo i sloupec na f49v a má nejmíň textu; skoro žádný test u ní nerozhodne. Je to jediná ruka, u které stav řádku nechává stopu: první znak řádku říká něco o začátcích slov řádku (+0,5 až +0,9 bodu, mimo náhodu; šev vysvětlí asi polovinu; velikostí odpovídá pravidlu řádku ve čtvrtině slov, I59), začátek řádku jako stav tabulky dal +3,6 (I42) a cyklus tří řádků vychází nad náhodná číslování (I51). Každé samo je slabé; dohromady je to nejkonkrétnější stopa pro krok „na začátku řádku se nastaví kolo“. Rozvrh po řádcích, který by sám měnil celou tabulku, u rukou 2 a 3 není; u ruky 1 vychází cyklus tří řádků nad náhodu (+2,5 až +3,8), ale test tam zasazený cyklus nevidí a došetření ho nepotvrdilo ani nevyvrátilo (I51).
- **Nastavení, nebo jen písmena?** Liší se ve třech znacích, `a`, `n` a `q`; z listu samého to nejde (I44).
