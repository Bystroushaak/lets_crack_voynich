# Analýza kola: „Co by teorii kola rozhodlo“ a „Co už je změřeno“ (archiv)

Dva pododdíly stránky `remotefox/remotefox_analyza_kola.md` ze 6. a 7. 10. 2026, vyřazené 20. 10. 2026 na pokyn RemoteFoxe: testy vrstev přes četnosti a stroj měřený statistikami tvaru textu nejsou cesta k rozluštění (od 19. 10. se testy tvaru nepouštějí, FAKTA N20 až N25). Znění doslova, odkazy relativní k `remotefox/`.

### Co by teorii kola rozhodlo

Každý test musí umět dvě věci: dívat se na to, co následuje při daném nastavení pomůcky (ne na četnosti), a neprůměrovat přes nastavení stránky, tedy měřit uvnitř archu nebo stránky a sčítat. Ke každému patří zasazená kontrola, která ukáže, jestli na to text jednoho archu vůbec stačí.

1. **Nastavení stránky nebo archu:** znamená totéž slovo na různých arších totéž? Vazba sousedních slov nad šev spočítaná uvnitř archů a sečtená, proti téže vazbě přes celou ruku. Kontrola: tabulka jiná na každý arch.
2. **Poslední znak předchozího slova jako nastavení, uvnitř archu:** zkouška z I36 znovu, ale po arších.
3. **Znak na začátku řádku jako nastavení:** mění první znak řádku, co znamenají slova za ním? Stejná zkouška se stavem „první znak řádku“.
4. **Kolo, které se pootočí po každém slově:** totéž se stavem „místo slova v řádku“.
5. **Záměna kusů:** je začátek slova plně daný koncem předchozího slova a zbytkem slova? Pak je začátek jen ozdoba podle stavu a jednotku nese zbytek. Po upřesnění RemoteFox (nahrazené kusy nebo přidané koncovky) totéž pro koncovku: je plně daná stavem a zbytkem slova? *Začátek změřen 7. 10. v noci ([zápis](remotefox_analyza_kola_pokusy.md#is-the-start-of-a-word-fully-given-by-the-end-of-the-previous-word-and-the-rest-of-the-word), I55): plně daný není; u rukou 2 a 3 rozhoduje konec předchozího slova zčásti, u ruky 1 slaběji. Koncovka ([zápis](remotefox_analyza_kola_pokusy.md#is-the-word-ending-given-by-the-rest-of-the-word-and-the-state), I56): ze slova bez koncovky jde uhodnout třetina, konec předchozího slova nepřidá nic.*
6. Teprve když 1 až 5 něco nechají: lamač s oběma koly naráz (jedna tabulka, posun podle archu a podle posledního znaku předchozího slova).
7. **Zdvojení začátku:** chybí začátek slova právě tam, kde by opakoval znak před sebou? Uvnitř řádku je to poslední znak předchozího slova, na začátku řádku znak navíc. Počet zdvojení proti nule, která drží šev (prostá nezávislost konce a začátku nestačí), a se zasazenou kontrolou: pravidlo „vynech začátek, když by zdvojil“ zasazené do textu, který ho nemá. K tomu přeměřit vyhýbání prvního znaku řádku znaku nad ním (E20) na normalizovaném korpusu.
8. **Popisky jako výstup se stavem:** je první znak popisku klíčem ke zbytku slova? Jsou si zbytky popisků pod stejným prvním znakem na téže stránce podobnější než pod různým, a dá táž věc nakreslená dvakrát (páry rostlin) pod stejným prvním znakem stejný zbytek? Test odtrháváním znaků (I34) tohle nevidí. Síla bude malá: popisků je 1 037 a dvojic „táž věc dvakrát“ určených lidmi pět.

9. **Rozvrh po řádcích:** jestli je sloupec na f49v rozvrh nastavení, měl by se cyklus projevit i tam, kde zapsaný není. Zkouška z bodu 3 se stavem „kolikátý řádek od začátku odstavce nebo stránky, modulo 6“, s jinými délkami cyklu jako kontrolou. Na f49v samé to rozhodnout nejde (26 řádků, a cyklus tam přerušují vložky); k ní patří čtení na skenu, jestli se psalo přes kresbu. *Změřeno 7. 10. v noci ([zápis](remotefox_analyza_kola_pokusy.md#is-there-in-the-text-a-schedule-of-settings-by-lines), I51): u rukou 2 a 3 není jako cyklus, který sám mění celou tabulku; u ruky 1 slabá stopa cyklu tří, kterou došetření nepotvrdilo ani nevyvrátilo.*

10. **Stroj se sléváním a stavem:** postavit pomůcku podle oddílu „Proč víc kol nestačí“ (jednotka slabika nebo slovo, málo poloh, víc vstupů na jedno políčko, stav z posledního znaku slova, návrat do klidu na začátku řádku, arch otáčí o jedno až dvě místa) a změřit ji jednou cestou jako ostatní stroje. Otázky: kolik slévání je potřeba, aby vazba sousedů spadla na úroveň rukopisu; zůstanou přitom četnosti tvarů nerovné; a kolik vstupu jde potom přečíst zpět.
11. **Je šev pootočení kola?** *Změřeno 6. 10. večer: čistý posun jednoho rozdělení to není ([zápis](remotefox_analyza_kola_pokusy.md#is-the-seam-a-turn-of-the-wheel-one-division-of-starts-shifted-along-a-circle), I43).* Rozdělení začátků slova po každém konci předchozího slova: jsou to posuny jednoho rozdělení po kruhu, nebo nezávislé obliby? Hledá se pořadí začátků na kruhu a posun pro každý konec; nula jsou táž rozdělení s řádky zamíchanými, kontrola je zasazené kolo.

*Body 1 až 4 změřeny 6. 10. večer ([zápis](remotefox_analyza_kola_pokusy.md#does-a-state-change-what-follows-a-word-layers-of-the-theory-singly-and-inside-a-sheet), I42): vrstvy jednotlivě u rukou 2 a 3 nejsou, obě kola naráz test nerozhodne.*

*K bodu 2 změřeno 7. 10. v noci ([zápis](remotefox_analyza_kola_pokusy.md#is-the-page-wheel-some-simple-division-of-pages), I50): s kolem stránky jako jednoduchým dělením stránek do dvou až devíti skupin (méně buněk, víc síly) u rukou 2 a 3 žádné dělení nevyčnívá nad náhodná. Hledat dělení bez hádání se nepovedlo ([zápis](remotefox_analyza_kola_pokusy.md#can-the-division-of-sheets-be-found-by-search-without-guessing), I52): zkouška na půlce textu nepotvrdí ani pravé dělení zasazeného kola.*

Všech jedenáct bodů přes šest podob textu a po rukou, tedy i přes [bucket korpus](docs/pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out); rozhoduje normalizovaný korpus (odstavec „Na čem měřit“ výš).


### Co už je změřeno a proč to teorii jako celek netestuje

Dvě slabiny se opakují: test měří četnosti a tvary (kolo, které mění jen význam, nevidí), nebo měří jednu vrstvu a průměruje přes všechny stránky (když kolo stránky mění tabulku po stránkách, signál se v průměru rozplyne).

| co se měřilo | co vyšlo | proč to nestačí |
|---|---|---|
| stroj „řádek tabulky určuje poslední znak napsaného slova“, dvě kola ([první](EXPERIMENTY_do_2026-10-29.md#padaji-pravidelnosti-rukopisu-samy-z-sifry-ktera-se-srovnava-podle-posledniho-znaku), [druhé](EXPERIMENTY_do_2026-10-29.md#da-stroj-se-samosrovnanim-zacatek-radku-oblibu-archu-a-slova-psana-jednou-jako-vedlejsi-ucinek-druhe-kolo)) | šev padá sám, ale jen když stav mění začátek slova; pořadí řeči v textu stroje zůstává (1,19 bitu proti 0,005) | stroje měly malou tabulku bez volby mezi tvary a bez kola stránky; s velkou tabulkou pořadí mizí (I36) |
| [znak řádku × stránka jako klíč](EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky) (A24) | řádky pod stejným znakem si nejsou podobnější | měří četnosti; klíč, který mění význam a četnosti nechá, nevidí (stojí v mezích zápisu) |
| [periody kol](docs/pozorovani/periody_kol.md) po slově, řádku, archu | žádná perioda 2 až 40 | měří, jestli se vrací stejný tvar; kolo, které tvary nechá a mění význam, nevidí |
| [tabulka otáčená posledním znakem předchozího slova](remotefox_analyza_kola_pokusy.md#does-the-last-sign-of-the-previous-word-turn-the-table-state-from-the-seam) (I36) | u rukou 2 a 3 není, u ruky 1 nejde změřit | vidí význam, ale průměruje přes všechny stránky ruky; vylučuje jen kolo nastavované posledním znakem slova bez kola stránky |
| [lamač nad slovy bez začátku](EXPERIMENTY_do_2026-10-29.md#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo) (F29) a nad celými slovy (F27) | nic u žádné ruky | hledá jednu tabulku na ruku; tabulku měněnou po stránkách nenajde. Zatím jen text, jak je psán |
| [kolo se skrytou polohou](EXPERIMENTY_do_2026-10-29.md#je-trida-slova-krok-na-kole-jehoz-poloha-na-strance-neni) (F22) | nad jedním rysem slova není | kolo pootáčené po každém slově nad celými slovy nevidí |
| obliba archu jako přejmenování koncovek (H17) | je to obliba, ne přejmenování | kolo stránky, které by přehazovalo koncovky, padá; kolo stránky, které mění celá slova, ne |
| [střed f57v jako přehazování slov v řádku](remotefox_analyza_kola_pokusy.md#is-the-centre-of-the-wheel-a-guide-to-rearranging-words): trasy přes mřížku (F26), prohození po dvou, po čtyřech a pozpátku (F30), volné přeházení (F25) | trasy a pevná prohození padly, volné přeházení je otevřené | měří pořadí slov; RemoteFox transpozicí myslí úpravu kusů slova (krok 2), a tu žádný z těch tří testů nezkouší |

**Stav.** Jednotlivé vrstvy ve své nejjednodušší podobě padly nebo nevyšly. Teorie jako celek, kde význam slova závisí na kole stránky a na kole nastavovaném posledním znakem slova zároveň, změřená není. Nejtěžší místo pro ni je známé: zápis se stavem, který schová pořadí, většinou srovná četnosti naplocho, a rukopis má četnosti velmi nerovné (oddíl [Zápis se stavem](HYPOTHESES_2026-10-29.md#writing-with-a-state) v Hypotézách).

