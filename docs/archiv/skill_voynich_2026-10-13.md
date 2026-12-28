---
name: voynich
description: Mapa a provozní příručka projektu voynich (hobby výzkum Voynichova rukopisu, RemoteFox + Claude, dokumenty česky) — co je která kapitola, protokol zápisu výsledku (skript → výpis → EXPERIMENTY → FAKTA → ZMENY → TODO → build), pravidla měření a pasti, jak se skripty pouští, co vracejí sdílené moduly, slovník projektu, git a souběh přes Syncthing. Načti při jakékoliv práci v ~/syncthing/public/tmp/voynich nebo při jakékoliv zmínce Voynichova rukopisu, EVA přepisu, strojů M/O/P/W/G/S nebo řádků FAKTA.
---

# voynich

Repo: `~/syncthing/public/tmp/voynich` (= `/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich`).
Ověřeno proti souborům **3. 10. 2026**. Když něco nesedí, oprav tenhle soubor.

## Co to je a jak se pracuje

**Neluští se. Vyškrtává se, co to být nemůže, a měří se, co text dělá.** Každé vyškrtnutí
platí jen tolik, kolik unesla kontrola na textu se známou odpovědí. Pracovní zadání RemoteFox
od 2. 10. je přesto: *předpokládat normální jazyk a hledat převod, který písař zvládne z hlavy*
(brkem, plynule, naučitelný pěti lidem, zápis nejvýš asi dvakrát delší než vstup).

Kde věc stojí (3. 10., **nečti odsud, čti z dokumentů**): text nejlíp popisuje postup bez
čitelného obsahu; z „obsahu“ zbývá zúžený zápis se stavem; slova na sebe nenavazují, pod
úrovní slova jsou tuhá pravidla, jednotkou je řádek a arch. Aktuální stav:

1. `CHANGELOG.md`, oddíl „Právě se dělá“ a nejnovější datum pod ním,
2. `KARTA.md` (pět vět, co je vyloučeno, co zůstává),
3. `SIFRA.md` (oddíly „Co šifra ještě být může“ a „Kde testy nevidí“),
4. `TODO.md` („Kde to stojí“ a otevřené body).

## Co už máme a neměří se znovu

Zapsáno 10. 10. 2026 na pokyn RemoteFox, poté co se tabulka níž počítala počtvrté.

- **Kolo na f57v je šifrovací pomůcka. Je to axiom, ne hypotéza.** Stránka `remotefox_analyza_kola.md` (prezentace `site/d/remotefox_analyza_kola.html`) je popis stroje a čte se na začátku práce celá, i s obrázky. Otázka je „jak se tím šifruje“, nikdy „šifruje se tím?“.
- **Že se slova k sobě nehodí, je výchozí bod.** Text je šifrovaný, vztahy mezi slovy jsou smazané z konstrukce. Neměřit návaznost slov, shodu slov v řádku ani to, jestli je klíč „vidět v četnostech slov“.
- **Co šifra nesmazala, protože to dělá sama:** tabulka švu (poslední znak slova → čím začne další slovo) a stavba slova (začátek, jádro, koncovka). Tabulka je níž celá. **Úkol je napasovat ji na kolo:** které znaky kola proti sobě stojí a jak se jím točí, aby z něj padalo tohle. Počítat ji znovu úkol není.
- Na takovou otázku neodpovídat protokolem měření (nový test, zasazená kontrola, recenzní agent, zápis do pěti dokumentů), dokud o něj RemoteFox neřekne.

### Tabulka švu

Sousední slova uvnitř řádku, obě delší než jeden znak, bucket korpus, volné tvary sloučené (`t` jako `k`, `f` jako `p`, `sh` jako `ch`). Řádek je poslední znak prvního slova, sloupec věc druhého slova. Číslo říká, kolikrát častěji než po jakémkoli konci ta věc po tomhle konci stojí: 1,00 je „jako kdekoli“, 3,39 je třiapůlkrát častěji, 0,14 je sedmkrát řidčeji. Začátek a koncovka jsou přihrádky podle `word_parts` („nic“ = slovo je nemá); první znak je první glyf slova. Řádek `-e` u rukou 2 a 3 dělá bucket korpus (kusy přilepené k dalšímu slovu), v textu, jak je psán, není.

**ruce 2 a 3, začátek dalšího slova** (0,116 bitu; 19799 dvojic)

| po slově na | nic | `o` | `qo` | `d` | `y` | `s` | `q` | dvojic |
|---|---|---|---|---|---|---|---|---|
| `-y` | 0,76 | 0,84 | 1,77 | 1,17 | 0,78 | 1,40 | 1,66 | 8778 |
| `-n` | 1,07 | 1,39 | 0,39 | 0,62 | 1,56 | 0,41 | 0,55 | 3506 |
| `-r` | 1,27 | 1,24 | 0,28 | 0,33 | 1,19 | 0,36 | 0,26 | 3175 |
| `-l` | 1,26 | 0,86 | 0,51 | 1,17 | 0,72 | 0,99 | 0,75 | 2565 |
| `-o` | 1,34 | 0,27 | 0,25 | 3,39 | 0,60 | 2,34 | 0,00 | 460 |
| `-s` | 1,27 | 1,16 | 0,29 | 0,49 | 1,27 | 0,50 | 0,00 | 381 |
| `-d` | 1,00 | 0,89 | 1,15 | 0,52 | 2,19 | 0,76 | 0,83 | 332 |
| `-e` | 1,12 | 0,78 | 0,08 | 3,95 | 0,27 | 0,97 | 0,00 | 261 |

**ruce 2 a 3, první znak dalšího slova** (0,264 bitu; 19799 dvojic)

| po slově na | `o` | `ch` | `q` | `a` | `d` | `l` | `k` | `y` | `r` | dvojic |
|---|---|---|---|---|---|---|---|---|---|---|
| `-y` | 0,84 | 0,64 | 1,76 | 0,14 | 1,17 | 1,52 | 1,05 | 0,78 | 1,57 | 8778 |
| `-n` | 1,39 | 1,68 | 0,40 | 0,74 | 0,62 | 0,19 | 0,15 | 1,56 | 0,07 | 3506 |
| `-r` | 1,24 | 1,16 | 0,28 | 3,28 | 0,33 | 0,25 | 0,35 | 1,19 | 0,23 | 3175 |
| `-l` | 0,86 | 1,31 | 0,51 | 0,77 | 1,17 | 0,78 | 2,61 | 0,72 | 0,81 | 2565 |
| `-o` | 0,27 | 0,29 | 0,25 | 1,39 | 3,39 | 3,91 | 1,33 | 0,60 | 5,60 | 460 |
| `-s` | 1,16 | 0,66 | 0,28 | 4,72 | 0,49 | 0,61 | 0,30 | 1,27 | 0,00 | 381 |
| `-d` | 0,89 | 0,66 | 1,14 | 2,34 | 0,52 | 1,23 | 0,64 | 2,19 | 0,74 | 332 |
| `-e` | 0,78 | 0,32 | 0,08 | 0,44 | 3,95 | 0,34 | 4,48 | 0,27 | 0,00 | 261 |

**ruce 2 a 3, koncovka dalšího slova** (0,031 bitu; 19799 dvojic)

| po slově na | `ain` | `edy` | `y` | `ar` | nic | `al` | `ey` | `eey` | `dy` | dvojic |
|---|---|---|---|---|---|---|---|---|---|---|
| `-y` | 0,96 | 1,12 | 0,96 | 0,82 | 0,91 | 1,05 | 1,03 | 1,17 | 1,02 | 8778 |
| `-n` | 0,92 | 0,83 | 1,22 | 1,04 | 1,09 | 1,20 | 1,32 | 0,97 | 0,88 | 3506 |
| `-r` | 1,12 | 0,78 | 0,89 | 1,36 | 1,11 | 0,79 | 0,77 | 0,87 | 1,01 | 3175 |
| `-l` | 0,85 | 1,30 | 1,05 | 1,00 | 0,85 | 0,99 | 0,83 | 0,78 | 1,06 | 2565 |
| `-o` | 1,61 | 0,60 | 0,70 | 1,45 | 1,08 | 0,67 | 0,70 | 1,10 | 0,74 | 460 |
| `-s` | 1,81 | 0,55 | 0,85 | 1,16 | 1,30 | 0,81 | 0,62 | 0,69 | 0,80 | 381 |
| `-d` | 1,21 | 1,18 | 0,89 | 1,20 | 1,16 | 0,28 | 1,12 | 0,53 | 1,35 | 332 |
| `-e` | 0,67 | 0,64 | 1,31 | 0,74 | 0,62 | 0,71 | 1,68 | 1,21 | 1,44 | 261 |

**ruka 1 (psala kolo), začátek dalšího slova** (0,045 bitu; 8594 dvojic)

| po slově na | nic | `d` | `o` | `qo` | `y` | `s` | `q` | dvojic |
|---|---|---|---|---|---|---|---|---|
| `-y` | 0,94 | 1,05 | 0,81 | 1,62 | 0,80 | 1,18 | 1,52 | 2689 |
| `-l` | 0,90 | 1,44 | 1,00 | 0,76 | 0,74 | 1,23 | 0,24 | 1693 |
| `-r` | 1,14 | 0,58 | 1,25 | 0,53 | 1,28 | 0,70 | 0,52 | 1566 |
| `-n` | 0,99 | 0,94 | 1,05 | 1,06 | 1,20 | 0,73 | 1,28 | 1275 |
| `-o` | 1,15 | 1,42 | 0,38 | 0,70 | 0,64 | 1,11 | 0,66 | 617 |
| `-s` | 1,06 | 0,48 | 1,41 | 0,32 | 2,20 | 0,78 | 1,46 | 281 |

**ruka 1 (psala kolo), první znak dalšího slova** (0,136 bitu; 8594 dvojic)

| po slově na | `ch` | `d` | `o` | `q` | `k` | `ckh` | `y` | `s` | `a` | dvojic |
|---|---|---|---|---|---|---|---|---|---|---|
| `-y` | 0,77 | 1,05 | 0,81 | 1,62 | 1,98 | 0,93 | 0,80 | 1,18 | 0,17 | 2689 |
| `-l` | 1,10 | 1,44 | 1,00 | 0,74 | 0,47 | 0,65 | 0,74 | 1,23 | 0,51 | 1693 |
| `-r` | 1,33 | 0,58 | 1,25 | 0,53 | 0,20 | 0,95 | 1,28 | 0,70 | 2,87 | 1566 |
| `-n` | 1,07 | 0,94 | 1,05 | 1,06 | 0,24 | 1,76 | 1,20 | 0,73 | 0,44 | 1275 |
| `-o` | 0,56 | 1,42 | 0,38 | 0,70 | 2,17 | 1,04 | 0,64 | 1,11 | 1,33 | 617 |
| `-s` | 1,15 | 0,48 | 1,41 | 0,35 | 0,11 | 1,14 | 2,20 | 0,78 | 3,09 | 281 |

**ruka 1 (psala kolo), koncovka dalšího slova** (0,017 bitu; 8594 dvojic)

| po slově na | `y` | `ol` | nic | `ain` | `or` | `ey` | `dy` | `ar` | `eey` | dvojic |
|---|---|---|---|---|---|---|---|---|---|---|
| `-y` | 1,11 | 0,99 | 1,00 | 0,92 | 0,88 | 1,15 | 1,26 | 0,86 | 1,26 | 2689 |
| `-l` | 0,88 | 1,37 | 0,86 | 1,14 | 0,86 | 0,85 | 0,96 | 0,82 | 0,77 | 1693 |
| `-r` | 0,98 | 0,88 | 0,95 | 1,03 | 1,39 | 0,88 | 0,74 | 1,21 | 0,87 | 1566 |
| `-n` | 1,07 | 0,86 | 1,01 | 1,06 | 1,07 | 0,95 | 0,82 | 1,14 | 0,79 | 1275 |
| `-o` | 0,99 | 0,94 | 1,00 | 1,02 | 0,84 | 1,13 | 1,12 | 1,05 | 1,14 | 617 |
| `-s` | 0,69 | 0,68 | 1,44 | 0,99 | 0,93 | 1,14 | 1,12 | 1,15 | 1,35 | 281 |

Co z tabulky čtu:

- **Stav sahá na začátek dalšího slova, ne na jeho koncovku.** O prvním znaku říká konec slova 0,26 bitu (ruka 1: 0,14), o koncovce 0,03 (0,02).
- **Po `-o` přichází `r`, `l`, `d`** (5,6×, 3,9×, 3,4×); řada sedmnácti na kole začíná `o l d r`.
- **Po `-n`, `-r`, `-s` přichází `o`, `ch`, `y` a po `-r`, `-s` hlavně `a`;** skoro nikdy `q`, `d`, `l`, `k`, `r`.
- **Po `-y` přichází `q`, `r`, `l`, `d`** a skoro nikdy `a` (0,14×). **Po `-l` přichází `k`** (2,6×).
- **Tabulka je ostrá přes celý text,** takže se s každým řádkem neprotáčí: co se nastavuje po řádku (páry znaků na f66r), je jiná část pomůcky než ta, která dělá šev.

### Tabulka na kole: skupina značek a slovo

Zapsáno 10. 10. 2026 (`scripts/f57v_mark_readings.py`, `data/f57v_mark_readings_run.txt`, FAKTA I90; pohled bez nuly, 18 skupin).

- **Skupina značek na prstencích 1 a 3 a slovo za ní je příklad pravidla švu.** Poslední značka se čte jako konec toho, co už stojí; slovo za ní má ten začátek, který text po takovém konci píše nejčastěji: 12 skupin ze 14 (ruka 1: 11 ze 13).
- Příklady: `a r` `opaiin`, `v r` `okeey`, `vs ar` `okees` (po `-r` před `k`, `p` je `o`, 58 a 59 %); `s y` `daiir` (po `-y` před `a` je `d`, 72 %); `s y` `chedaiin`, `l o` `lkeeol`, `f o` `rkedam`, `d o l` `shkeal`, `o k` `sher`, `vo` `tchor` (nic). Nesedí `o d` `okeeod` a `sh` `kedar`.
- **Platí po značce, ne po slově:** první prstenec 8 z 8 proti 8 z 19. Ne o položku dřív (5 z 12), ne proti směru hodin (1 ze 6), ne s první značkou (4 z 9), ne jako rám slova před sebou (0 z 12). Znak před řádkem na f66r takhle nefunguje (8 z 21).
- **Šest dvojic je samo dvojicí ze švu, tři v pořadí a tři obráceně:** `o d`, `s y`, `o k`; `l o` (`-o` `l-`), `a r` (`-r` `a-`), `f o` (`-o` `p-`).
- **Od textu ke kolu:** z 35 nejsilnějších pravidel textu má 14 na kole místo a 22 míst z 27 nese začátek pravidla. Místo nemá hlavně `qo`.
- **Kolo se čte po částech slov** (začátek, jádro, koncovka), ne po prvních znacích položek: `ch` je na kole jen uvnitř slov. Čtení „znak proti znaku“ přes natočení prstenců tabulku nevyrobí.

Skript `scripts/seam_table_figure.py`, výpis `data/seam_table_figure_run.txt`, obrázek `images/teorie/sev_jako_tabulka.png`. Stejná tabulka podrobněji, začátek podle posledního znaku a prvního znaku jádra zároveň (text, jak je psán, podoba B): `docs/gramatika/navod_pisare.md`. Starší zápisy téhož: `remotefox_analyza_kola_pokusy.md`, FAKTA I43, I47, I55, I56, D1, D2.

## Mapa dokumentů

Kořen jsou čtecí kapitoly pro RemoteFox (čte je přes prezentaci), `docs/` podklady.

| soubor | co to je | co do něj patří |
|---|---|---|
| `KARTA.md` | titulní stránka prezentace: pět vět, vyloučeno, jistě, ve hře | mění se, jen když se mění obraz |
| `CHANGELOG.md` | co je nového, nejnovější nahoře; nahoře „Právě se dělá“ | odrážka za každý výsledek |
| `MANUSCRIPT.md` | rukopis, písmo, přepis, podoby A a B (pro toho, kdo ho nezná) | |
| `PROPERTIES.md` | co text dělá, slovy a s příklady | text jako text |
| `HYPOTHESES.md` | co to není / co může být; „Jak se rozhoduje“, příloha se stavy ✖ ▽ ○ ▲, „Pravidla práce s hypotézami“ | výklad |
| `SIFRA.md` | **list vlastností šifry**: text jako výstup stroje (jednotka, tvar slova, stav, klíč, pořadí, co je vyloučené, co zbývá, kde testy nevidí) | řádek tabulky s číslem a kódem FAKTA |
| `SCRIBES.md` | pět rukou | |
| `TODO.md` | otevřené otázky; **co se spočítá, odsud mizí** | |
| `EXPERIMENTY.md` | všechny pokusy v 16 tematických oddílech, na konci „Jak pokusy spustit“ a „Pasti při měření“ | zápis každého pokusu |
| `remotefox_analyza_kola_pokusy.md` | **zápisy všech pokusů o kole f57v, sloupcích značek na f49v a f66r a testů teorie kola**, deník a podklady (do 12. 10. 2026 spis `ZNACKY.md`, ten už neexistuje; nepíšou se do `EXPERIMENTY.md`, tam je jen seznam s odkazy). Přehled „Co je změřeno“, stažená čtení a „Co by teorii kola rozhodlo“ jsou na konci `remotefox_analyza_kola.md` | každý pokus nebo stroj, který se týká f57v, f49v, f66r nebo teorie kola; nový zápis do deníku |
| `docs/FACTS.md` | **tabulky měření s kódy řádků** (písmeno oddílu + číslo: A1, D18, H17, P43). Oddíly A–I měření, J vnější fakta, K metody, které nerozlišují (nepoužívat jako důkaz), L šifry a generátory, M síto, O co je známé z literatury, P čtení očima a pravidla, **N stažené závěry: nevracet se k nim** | čísla, kontrola, skript; žádný výklad |
| `docs/log.md` | 437 kB, vyprávění po nocích + záznamy měření; **nečíst celý**, grepovat. Kde se liší od FAKTA, platí FAKTA | |
| `docs/archiv/hypotezy_agenti/` | návrhy a stroje. `mechanismus.md` = přehled 74 strojů (jednou cestou měření prošlo 66 strojů, dvě podoby Naibbe, návod a čtyři kontroly) s nákresem, měřením, verdiktem, testy T1–T7 a souhrnnou tabulkou na konci; `kralyk_*.md` = kralykovy návrhy doslova; `historik.md`, `koder.md`, `typolog.md` | |
| `docs/pozorovani/` | čtení očima a měření jednotlivých věcí (`rada_znacek.md`, `f57v_kotouc.md`, `krouzky.md`, `periody_kol.md`, `cast_1..7.md`, `SOUHRN.md`) | pozorování, ne závěry |
| `docs/gramatika/` | pokus o gramatiku, `navod_pisare.md` (generátor `gen_e`), `PARALELY.md` | |
| `docs/reserse/` | literatura; `docs/popisky/` generované stránky popisků; `docs/clanky/NAMETY.md` | |
| `data/` | přepis `ZL3b-n.txt`, výpisy `*_run.txt`, srovnávací texty `period/` (675 textů, 87 skupin; skupina = název souboru před prvním `_`; přehled `JAZYKY.md` je generovaný), skeny `scans/` | |
| `images/` | obrázky do dokumentů (`stroje/`, `cisla/`, `popisky/`…) | |

Kódy se tlučou, rozhoduje kontext: **P1–P10, F1–F3 a G1–G4 jsou zároveň stroje v
`mechanismus.md` i řádky FAKTA**; M je stroj i oddíl síta; T1–T7 jsou testy mechanismů, ale
„arch T3“ je arch; v `docs/log.md` jsou H13–H20 čísla starých hypotéz, ne řádky FAKTA H.

## Protokol zápisu výsledku

Nová session tohle dělá špatně: spočítá a napíše do chatu. **Pokus není hotový, dokud není
celý řetěz.**

1. **Skript** `scripts/<jmeno>.py`, docstring modulu říká otázku, míru, nulu, kontrolu a jak
   se pouští (vzor `scripts/group_keys.py`).
2. **Výpis** `data/<jmeno>_run.txt` (přesměrováním ze spouštěcího příkazu). Starší verze
   testu, která neměla sílu, zůstává jako `_run_first.txt` a zápis ji zmíní.
3. **`EXPERIMENTY.md`**, do tematického oddílu:
   ```
   ### Otázka jako nadpis?
   Co se měřilo, proti jaké nule, jaká kontrola (a předpověď před měřením).

   **Výsledek:** **platí | slabé | staženo | otevřené (upřesnění).** Čísla. Meze testu.

   **Soubory:** `scripts/x.py`, `data/x_run.txt`, FAKTA D18
   ```
4. **`docs/FACTS.md`**: řádek s dalším volným kódem v oddílu
   (`| D18 ✔ | fakt | čísla | kontrola / skript |`; ✔ drží, ⚠ s výhradou, ✖ staženo,
   `*` = je v sítu). Stažený závěr dostane řádek v N.
5. **`CHANGELOG.md`**: odrážka nahoře pod dnešním datem. **„Právě se dělá“ musí odpovídat
   skutečnosti**: co doběhlo, tam nesmí zůstat.
   ```
   - **Co vyšlo, jednou větou.** Čísla a meze. → `scripts/x.py`, `data/x_run.txt`, `docs/FACTS.md` D18
   ```
6. **`TODO.md`**: spočítané smazat, nově otevřené dopsat.
7. Když se mění obraz: `SIFRA.md` (řádek tabulky, „Kde testy nevidí“), `HYPOTHESES.md`
   (i příloha se stavy), `KARTA.md`.
8. `uv run python scripts/build_site.py` z kořene (rozbité odkazy = `ValueError`), pak
   `uv run pytest tests`.

**Čísla v dokumentech se opisují z výpisu, ne z hlavy.** Stejné číslo stojí na víc místech
(KARTA, SIFRA, HYPOTEZY, TODO, mechanismus); při opravě grepni starou hodnotu.

## Pravidla měření

- **Tři kroky, vždy:** (1) text, kde odpověď známe, tedy hledaný signál zasazený **v
  realistické síle a s chybami**; (2) zamíchaný text, kde test nesmí ukázat nic; (3) rukopis.
- **Tři váhy vyškrtnutí:** *padlo spolehlivě* (kontrola signál vidí, rukopis ho nemá),
  *padlo slabě* (test by ho neviděl vždy), *otevřené* (test na vyloučení nestačí).
  **Záporný výsledek bez prošlé kontroly je „slabé“, ne „vyloučeno“.**
- Nová míra hned přes **všechny** texty v `data/period`, ne přes pár vybraných (N7 vznikl
  z osmi vybraných textů).
- **Předpověď zapsat před měřením** a v zápisu říct, jestli vyšla.
- Generátor laděný proti faktům se hodnotí na rysech, podle kterých laděn nebyl (N16).
- Souhrn po delší samostatné práci jde **před čtením do nezávislé recenze**: agent se
  zadáním „hledej, co je špatně“ (chyby v kódu, slabé kontroly, tvrzení silnější než
  čísla). Opravy taky. Pět recenzí zatím pokaždé našlo přestřelené závěry.
- Co je z literatury a neověřené, to říct. Oddíl K = metody, kterým se nevěří.

**Pasti** (další v `EXPERIMENTY.md`, „Pasti při měření“):

- **Nula musí držet, co už je známé**, jinak test najde jen to: šev (poslední → první
  znak), vysoký znak po `-y`/`-n` (D18), stránku. Zamíchání uvnitř stránky nestačí.
- Míra **I(Y; skupina | X) počítá změnu četnosti jako změnu vztahu**; odečíst I(Y; skupina)
  (`line_key_relations.py`, první běh dal falešných +5 až +16).
- Podmínka „stejná stránka a stejné slovo“ nechá ve skupinách jednu dvě položky a test nemá
  sílu (`seam_key.py`, první verze).
- Slepé hledání tříd mezi dvěma tisíci typy slov se z deseti tisíc slov nenaučí
  (`class_seam.py`: zasazená šifra vyšla pod nulou).
- **Absolutní bity z `part_attention.gain` na slovech** vracejí 15–20 % skutečné vazby;
  platí jen srovnání stejnou mírou (N17).
- Míra návaznosti oslepne, když se slovník rozdrobí na varianty; sloučit tvary před měřením.
- Bootstrap po stránkách s vracením vyrábí opakovaná slova; brát půlky stránek bez opakování.
- Vzorek jazyka slepený z více děl kolísá víc než jeden text. Graph matching ±10–20 bodů.
- Tabulky generátoru spočítané z rukopisu = kruh; skóre síta „X z 21“ dá i šum bez jazyka.
- První řádek odstavce má `p`/`f` místo `k`/`t` před `ch`; vynechat, nebo držet zvlášť.

## Jak se to pouští

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py > <skript>_run.txt
uv run pytest tests                       # z kořene; 14 testů, asi 35 s
uv run python scripts/build_site.py       # z kořene; píše index.html a site/
```

- Skripty běží **z `data/`** (cesty k datům jsou relativní), `tests/conftest.py` si tam
  přepne sám. Importy mezi skripty jsou ploché (`from word_parts import parts`).
- `.venv` se mezi stroji nepřenáší; `uv run` ho postaví. `ruff` ani `black` v projektu
  nejsou. Testy jsou síto faktů (21 vlastností podoby B) + `test_night.py`.
- Lokálně **`Pool` nejvýš 3** (starší skripty mají 4, nové 2–3).
  Dlouhé běhy na pozadí; výpis se průběžně synchronizuje, viz Syncthing níž.
- Po změně dokumentů prezentaci přestavět; `site/` není v gitu, `index.html` ano.

## Sdílené moduly a tvary dat

Slovo je všude **tuple glyfů** (`qokeedy` = `("q","o","k","e","e","d","y")`, `chckhaiin` = `("ch","ckh","a","ii","n")`), řádek list
slov. Glyf podle `lines.GLYPHS`: `ckh cth cph cfh`, `ch`, `sh`, běh `i+` (`ii` je jeden
glyf), jinak znak.

| modul | co vrací | slučuje volné tvary? |
|---|---|---|
| `q_marker.py` | `read_lines(path)` → `Line(page, number, locus_type, language, illustration, words: list[str])`; `tokenize(text)`; regexy `PAGE_HEADER`, `LOCUS`, `PAGE_VAR` | ne (řetězce) |
| `lines.py` | `voynich_paragraphs(language)` pro `"A"` nebo `"B"` → odstavce → řádky → slova; jen lokusy P | **ano**, i `sh→ch`, `ii→i` |
| `pages.py` | `voynich_pages()` → `Page(name, language, hand, section, quire, sheet, leaf, lines, labels, other)`, `.words`; `lines` = P, `labels` = L, `other` = kruhy a paprsky | **ano**, stejně |
| `label_pages.py` | `read()` → `dict[str, Page(name, section, hand, sheet, lines)]`, řádek `Line(locus, kind, words)` s `locus="f1r.1"` a `kind="P0"`, `"Ln"`…; **všechny lokusy**, filtruj `kind.startswith("P")` | **ne, syrová EVA** |
| `word_parts.py` | `split(word)` → tři tuple; `parts(word)` → `(začátek, jádro, koncovka)` jako řetězce, prázdné `"-"`; `core(word)`; `PREFIXES`, `ENDINGS` | |
| `variants.py` | `FREE_VARIANTS`, `merge(word: str, variants)` | |
| `facts.py` | síto: `score(paragraphs)` → `{fakt: (hodnota, ok)}`, `FACTS`; vstup odstavce → řádky → slova | |
| `lm_gain.py` | `evaluate(train, test, cls)` → bity na slovo pro tři modely (unigram, bigram tříd, bigram slov); návaznost slov = bigram tříd − bigram slov; `read_text(name)` čte `period/<name>.txt` jako list slov | |
| `order_beyond_seam.py` | `voynich()` → `{ruka: stránky → řádky → slova}`; **`seam_shuffle(pages, rng)`** = nula, která prohazuje slova stránky jen mezi místy se stejným prvním a posledním glyfem; `merge(word)` | `voynich()` ne, `merge` ano (i `ee→e`) |
| `null_readings.py` | `words_of(hand)` → `(glyphs, pages)`; **`permuted(glyphs, pages, rng)`** = nula, která drží první glyf, poslední glyf a vysoký znak (šev i D18) | `MERGE` bez `ii→i` |
| `group_keys.py` | `paragraph_lines(sections)` → `TextLine(hand, page, sheet, first, words=parts)`; **`matching(first, second, slot)`** = maďarské párování koncovek (slot 2) nebo jader (slot 1) podle profilu, vrací `(zisk, přesunuté, popis)`; `coincidence` | `MERGE` bez `ii→i` |
| `language_model.py` | **detektor jazyka pro lamače** (12. 10. 2026): `Language(group, fold)` = skupina z `period` přes osekání abecedy (`FOLDS`: `none`, `uv_ij`, `medieval`, `medieval_no_h`, nebo vlastní dict písmeno → třída, `""` = vynechat; diakritika se stáhne); `.bits(stream)` bity na písmeno z trigramů (jazyk ~3,2, přeházené ~4,4, cizí jazyk 3,6–4,2), `.segment(stream)` Viterbi slovníkem bez mezer → (kusy, podíl pokrytý slovy ≥ 5), `.control(n, rng)` zádržný kus vlastního textu, `.ioc`; volné `ioc(stream)`, `shuffled`, `threshold(score, stream, rng)`. Spouštěč levný (bity), slovník až na kandidáty | vstup proud tříd, mezery nepotřebuje |

**Arch:** `label_pages.Page.sheet` je složka + arch (`$Q`+`$B`, např. `T3`) a je
jednoznačný; `pages.Page.sheet` je jen `$B` a jednoznačný je až s `quire`.

**Slučování volných tvarů** (`t→k`, `f→p`, `sh→ch`, `cth→ckh`, `cfh→cph`, někde `ii→i`,
`ee→e`) má každý modul trochu jiné. Záleží na něm u návaznosti slov, opakovaných řad
(F18 → N13: ruka 2 po sloučení řady má), velikosti slovníku a všude, kde se počítá
`ain`/`aiin` (sloučení `ii→i` ten rozdíl smaže). **V docstringu skriptu vždy napsat, co se
slučuje.**

**Přepis** `data/ZL3b-n.txt` (IVTFF, EVA, latin-1): `.` jistá mezera, `,` nejistá
(`tokenize` dělí na obou); `<->` přerušení kresbou; `<%>` začátek a `<$>` konec odstavce;
`[a:b]` nejisté čtení (bere se první); `@123;` vzácný znak → `?` a slovo se zahodí.
Lokus `<f1r.3,+P0>`: typ `P` odstavec, `L` popisek, `C` kruh, `R` paprsek. Proměnné
stránky: `$L` podoba A/B, `$H` ruka, `$I` oddíl (H herbář, B lázně, S recepty, P farmacie,
Z zodiak, C kosmologie, A astronomie, T jen text), `$Q` složka, `$B` arch, `$F` list.
Měří se skoro vždy **ruce 1 / 2 / 3** odstavcového textu (1 = A, herbář a farmacie;
2 = B, lázně a část herbáře; 3 = hlavně B, recepty); ruka 4 píše prstence (zodiak,
astronomie, kosmologie), ruka 5 má pod 900 slov.

## Slovník projektu

Jak se píše v dokumentech (česky; ve skriptech anglicky: seam, core, ending, sheet, hand).

- **začátek / jádro / koncovka**: tři přihrádky slova podle `word_parts` (začátek `qo o q d
  y s` nebo nic; 16 koncovek).
- **přední kus / počet `e` / zadní kus**: jiný řez téhož slova (`krouzky.md`): přední =
  začátek, lavice, vysoký znak; zadní = vše za `e`. **Lavice** = `ch`/`sh`, **vysoký znak**
  = `k t p f` (a `ckh`…).
- **šev**: první znak slova jde za posledním znakem slova před ním; jediná vazba sousedů, jen uvnitř řádku. Proti jazykům mělký (druhý znak nese 11 % toho, co první; šest jazyků se švem 52 až 144 %) a rozložený přes slovník (C16). Která strana se mění, obecný test nerozhodne (D6).
- **volné tvary**: `k`/`t`, `p`/`f`, `ch`/`sh`, počet čárek `ain`/`aiin`.
- **arch**: velký list pergamenu přeložený napůl (jeho dvě půlky leží v knize daleko od
  sebe), jednotka obliby. **složka** = `$Q`, svazek archů.
- **ruka**: písař 1–5. **podoba A/B**: dvě podoby textu; styl jde za rukou.
- **obliba (počasí, móda) archu**: jak často se která koncovka a slovo na archu píše; je to
  četnost, ne klíč (H17).
- **ozvěna**: stejné jádro se vrací do tří čtyř slov. **barva místa / řádku**: sousedé
  sdílejí koncovku.
- **návaznost slov** (zisk slova): kolik bitů říká předchozí slovo o dalším; rukopis
  0,005, texty nejméně 0,020 (starší síto, 503 textů) a 0,012 (jednotné měření, 83 textů; sanskrtský verš). Slévání slov ji jazyku nevezme, ani když se vždy slijí pomocná slova (0,11 až 0,37; C12). Šev stejně velký jako číslo má 6 textů z 83, ale ne téhož druhu (dva slabičné písmo, čtyři pár krátkých slov); šev té velikosti nesený posledním znakem nemá žádný (C14, C16). Bez obdoby je chybějící návaznost slov a šev v přesné podobě.
- **síto**: 21 faktů o podobě B jako automatický test (`facts.py`); „X z 21“.
- **stroj**: konkrétní pomůcka zapisující text, s kódem: **M** kotouče a tabulky od nápadu,
  **F** podle f57v, **O** okraje řádku a řetěz, **P** popisky a arch, **W** slovo = slovo
  textu, **G** otočná mřížka, **S** syntéza (S1 schová pořadí řeči, ale šev nesplní a zbytek má z tabulek rukopisu: recenze 6. 10.). Všechny zapisují *aqua*.
- **návod pro písaře** = `gen_e`, generátor bez obsahu. **slepenec** = dvě slova bez mezery.
- **řada značek**: sloupec na f49v, kruh sedmnácti na f57v, sloupce na f66r (priorita `> !!`).
- **zamíchaný text** = nula; **zasazený signál** = kontrola; **odchylka** = směrodatná
  odchylka od nuly.

## Styl dokumentů a skriptů

- Autorka píše v **ženském rodě** („zasadila jsem“) a v celých větách.
- Čísla s **českou čárkou** (0,005), rozsahy „0,56 až 0,74“, ruce „0,13 / 0,25 / 0,24“,
  data „3. 10. 2026“. EVA vždy v zpětných apostrofech (`qokedy`, `-y`, `ch`).
- Žádné „vyloučeno“ bez měření a prošlé kontroly; síla závěru slovem (platí / slabé /
  otevřené). U každého výsledku meze: co test nevidí.
- Odkazy cestou v apostrofech (`docs/FACTS.md` D18); `> !! ` na začátku citace = zvýrazněný
  rámeček v prezentaci.
- Skripty: skill `python-style`. Docstring modulu = otázka, míra, nula, zasazená kontrola,
  co se slučuje, řádek „Run from data/: …“. Identifikátory a výpisy anglicky, dokumenty česky.

## Git

- Od 3. 10. 2026 repozitář, větev `main`; remote `origin` je
  `git@github.com:Bystroushaak/lets_crack_voynich.git` (ověřeno 8. 10. 2026). `.gitignore`:
  `.venv/`, `site/`, cache, `*.sync-conflict-*`, `.syncthing.*`, `RELACE.md`.
- **Výjimka z globálního „nikdy necommituj“:** pro tenhle repozitář je od RemoteFox stálé
  svolení commitovat průběžně po ucelených kusech práce (celý řetěz protokolu, zelené
  testy). Commit message anglicky, na konci řádek `Co-Authored-By: Claude …`.
  **Pushovat sama a často** (RemoteFox 8. 10. 2026: „pushuj sama a často“; do té doby jen
  na výslovný pokyn): po každém commitu `git pull --rebase origin main` a
  `git push origin main`. Rebase jen nad čistým stromem; má-li rozdělané změny jiná relace
  (`RELACE.md`), počkat na ni, ne `--autostash`. Když rebase přinesl cizí dokumenty,
  prezentaci přestavět a `index.html` commitnout znovu. Žádný force-push. Jinde zákaz
  platí dál.
- Identita je nastavená lokálně v repu: `Bystroushaak <bystrousak@kitakitsune.org>`.
  Stroj nemá `~/.gitconfig`; identitu neodvozovat z jiného repa a globální config nezakládat.
- Po změně dokumentů prezentaci přestavět hned (`uv run python scripts/build_site.py`),
  ne až po doběhnutí agentů: RemoteFox čte přes ni a jinak změnu nevidí.
- **„Právě se dělá“ v `CHANGELOG.md` píše ten, kdo práci spouští, ve chvíli, kdy ji spouští**
  (výpočet na pozadí, agent, workflow), a hned přestaví prezentaci. Nenechávat to na
  spuštěném agentovi: zapíše to pozdě a prezentaci nepřestaví. Při doběhnutí řádek smazat
  a zase přestavět. 3. a 4. 10. 2026 to RemoteFox připomínal třikrát.
- `.git` se synchronizuje Syncthingem: commitovat **jen z jednoho stroje naráz** a ne během
  běžící synchronizace (skill `syncthing`).

## Syncthing a souběh

- **Dva stroje ani dva agenti nesmí psát do stejných výstupů.** 3. 10. vzniklo 77
  konfliktních kopií u jedenácti souborů, protože se průběžně psané výpisy synchronizovaly
  za běhu.
- Agenti, kteří píšou do stejných dokumentů (`CHANGELOG.md`, `EXPERIMENTY.md`, `docs/FACTS.md`,
  `TODO.md`, `mechanismus.md`), se pouštějí **po sobě**. Souběžně jen ti, co mají vlastní
  skript, vlastní výpis a vlastní dokument; společné kapitoly pak zapíše jeden.
- **Relace běžící naráz si vedou `RELACE.md`** v kořeni repozitáře (zadání RemoteFox
  8. 10. 2026: „inter-relační sync soubor“). Je v `.gitignore` a v `SKIPPED_FILES`
  prezentace; necommituje se. Když chybí, založ ho.
  - **Při startu** ho přečti (i oddíl „Společné, co se změnilo pod rukama“) a zapiš se do
    tabulky „Kdo teď co drží“: jméno relace z `ListAgents`, od kdy, do kterých souborů
    píšeš, co ti běží na pozadí.
  - **Je to log a upravuje se průběžně:** každou změnu toho, co držíš (nový soubor, který
    píšeš; commit; uvolnění `CHANGELOG.md` nebo `TODO.md`; změna něčeho společného, třeba čtení
    v `joined()`), připiš hned na konec oddílu „Log“ s časem z `date`. Při konci práce svůj
    řádek z tabulky smaž.
  - Do souboru, který drží jiná relace, nesahej a necommituj ho: `git add` jmenovitě jen
    svoje soubory, nikdy `-A` ani `commit -a`. `index.html` je generovaný a patří tomu, kdo
    commituje poslední; před commitem prezentaci přestav.
  - Co druhé relaci rozbije výpis nebo text hned (změna společného čtení), pošli jí i přes
    `SendMessage`; soubor čte až při startu nebo před zápisem do společného dokumentu.
- `*.sync-conflict-*` nemazat bez přečtení a porovnání s živým souborem.
- Do nastavení Syncthingu nesahat (`.venv` se zbytečně synchronizuje, je to v `TODO.md`).

## Lidé

- **RemoteFox**: zadává, klade námitky, čte přes prezentaci `index.html` (ne markdown).
  Otázky a nápady se v dokumentech připisují jménem („Otázka RemoteFox“).
- **kralyk**: kolega, posílá hypotézy (strom slovníku, Naibbe, pevný odstup). Jeho návrhy
  doslova v `docs/archiv/hypotezy_agenti/kralyk*.md`, rozbor proti měřením vedle nich.
- **Bherzet**: nápad jít pod přepis na obrázky znaků (`scripts/glyphs/`,
  `docs/reserse/glyph_results.md`) a „T“ jako znak slitý ze dvou písmen.

## Normalizovaný korpus

`data/corpus/tokens.tsv` (staví `scripts/corpus.py build`) drží každé slovo přepisu s polohou (stránka, řádek, pořadí, ruka, jazyk, druh stránky, začátek odstavce, druh mezery) a s vrstvami úprav. Nové skripty čtou text odtud, ne vlastním parsováním přepisu:

- `corpus.tokens()` řádky tabulky, `corpus.words_of(token, layers)` slova jednoho řádku, `corpus.lines(layers, kind="P", hands="23", language="B")` text po řádcích.
- Vrstvy: `noise` (vynechá nečitelná a vzácná), `letters` (sejme znak navíc před prvním slovem řádku a odstavce), `careful` nebo `loose` (řez slitých slov), `merged` (volné varianty). Od 5. a 6. 10. 2026 ještě `standing` (řez na samostatná slova) a `bucket` (šestá podoba, bucket korpus: řez na samostatná slova a kusy bez jádra přilepené k dalšímu slovu; `docs/pozorovani/bucket_korpus.md`). Podob textu pro měření je tedy šest; vzorky hutného textu (řádky bez kresby) jsou v `metrics.py`.
- Nová normalizace = nový sloupec a vrstva, s kontrolou planých zásahů; přepis se nikdy nepřepisuje. Popis a čísla: `docs/pozorovani/normalizovany_korpus.md`.

## Systém měření (od 4. 10. 2026)

Popsán v `SYSTEM.md` a `docs/system/`. Jedna cesta: korpusy (`scripts/corpus.py`, vrstvy) → jedna sada měr (`metrics.measured(text, known)`, 38 čísel) → tabulka pro každý korpus (`data/metrics/tables/<korpus>.tsv`, rozsahy z půlek) → stroje proti tabulkám (`metrics.py machines`, `summary`, `markdown`).

- Nový stroj nebo šifra se měří touhle cestou, ne vlastním skriptem: zapsat do `MACHINES` v `scripts/unglued_machines.py`, pustit `metrics.py machines <kód>`, `summary`, `markdown`.
- Nová úprava textu = vrstva v `corpus.py` s kontrolou planých zásahů + řádek ve `STACKS` v `metrics.py`.
- Nová míra = řádek v `metrics.measured` + český název v `CZECH`.
- `docs/system/tabulky.md` a `docs/system/vysledky_stroju.md` jsou generované, ručně se neupravují.
- `tests/test_corpus.py` hlídá, že korpus „jak je psán“ je do slova text starého čtenáře.

## Konfliktní kopie Syncthingu

Projekt leží ve dvou Syncthing složkách naráz, takže u rychle přepisovaných souborů vznikají `*.sync-conflict-*`. Uklízí je `scripts/clean_sync.py` (i z hooku `post-commit`): maže jen kopii shodnou s živým souborem, s obsahem v gitu, nebo starší a celou obsaženou v živém souboru. Kopii, kterou skript nechal, je potřeba porovnat ručně; může nést úpravu z jiného zařízení. Dočasné `.syncthing.*.tmp` se nechávají Syncthingu.

## Log

`docs/log.md` je součást protokolu zápisu výsledku, stejně jako `EXPERIMENTY.md`, `docs/FACTS.md` a `CHANGELOG.md`. Ke každému měření patří záznam na konci logu: nadpis `### Co se měřilo (\`skript.py\`, \`data/výpis.txt\`; kdo to spočítal)`, pod ním odrážky s čísly tak, jak vyšla (i s kontrolami a počty), a poslední odrážka `→ závěr jednou větou`. Den nebo noc začíná nadpisem `##` s datem a krátkým vyprávěním, co se dělalo a proč. Uživatel se 4. 10. 2026 ptal „jinak log updatujem?“ poté, co den práce v logu chyběl, a 8. 10. 2026 to připomněl znovu („máš upravovat log“, řečeno jedním dechem s `RELACE.md`; čtu to pro oba logy). Záznam patří i k práci, která není měření (změna čtení, hra s písmenky): co se dělalo, kde to leží, a že k tomu není řádek FAKTA.

## Pasti z noci na 5. 10. 2026

- **Škála bez reference se nedá číst.** Než se cokoli tvrdí z „kolik měr má stroj v rozsahu“, musí vedle stát, kolik jich má (a) stejnorodý vzorek téhož textu mimo vzorek (stránky střídavě), (b) jiná část rukopisu, (c) jazyk A. `metrics.held_out` to počítá a stránka s výsledky to uvádí. Poprvé jsem četla počty proti stropu 36 bez ověření, podruhé proti 21 až 28, což byla jiná část rukopisu, ne šum.
- **Půlky jdoucí za sebou nejsou dva vzorky téhož.** První půlka B je hlavně ruka 2, druhá ruka 3. Na odhad šumu dělit po stránkách střídavě.
- **Stroj a rukopis musí projít stejnou úpravou až do konce,** včetně sloučení volných variant. První běh strojů slučoval jen rukopis.
- **Staré skripty si drží mezipaměť výsledků** (`data/*.jsonl`); při přeměření na jiném textu ji přesměrovat, jinak vrátí stará čísla. Pozná se to podle stejných počtů slov.
- **Nezávislá recenze po každé dávce se vyplácí:** dvě recenze našly 40 nálezů, z toho chybu v měření a tři věty, které byly špatně. Zadávat ji jako „čerstvé oči, nevěř závěrům“, s kódem a výpisy, bez mého výkladu.
- **Pravidlo, které něco „najde“ na jednom místě, zkusit i jinde.** Pravidlo pro konec řádku zasahovalo stejně často kdekoli; rozhodl až test úbytku (ubude obyčejného tvaru tolik, kolik přibude pozměněného?).
