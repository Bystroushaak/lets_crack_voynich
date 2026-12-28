## Celé síto na každém skutečném textu (`scripts/sieve_scan.py`) — „chová se takhle nějaký jazyk?“
- 450 textů, 18 obecných faktů (bez tří o Voynichových glyfech): minimum 1, medián 4, **maximum 8** (perský *Kifāya-yi Manṣūrī*); rozdělení 1: 13, 2: 35, 3: 89, 4: 123, 5: 101, 6: 63, 7: 25, 8: 1
- 0 z 450 textů v rozsahu Voynichu: bity na znak, pevnost pozic, zisk slova; 7 textů: poslední znak / slovo jako prediktor; 8: Zipfův poměr top 20
- zisk slova v téhle verzi (23 000 slov, třída podle Voynichova pravidla): texty 5 % 0,082, medián 0,234
- nové skupiny: ge'ez 7, albánština 7, arménština 7 (lékařský Heratsi), berberština 6, koptština 6, syrština 5, turečtina 4, maďarština 4, chorvatština 4, staroslověnština 4, sicilština 4, baskičtina 3, gruzínština 2
- výhrady v `FACTS.md` oddíl M
- RemoteFox: „přijde mi pořád nejpravděpodobnější, že je to nějaký jazyk, co je pro nás hodně exotický“ → agent stahuje jednoslabičné tónové jazyky (čínština v pinyinu, vietnamština), sanskrt se sandhi, keltské jazyky s mutacemi (velština, irština, kornština), mandžuštinu, mongolštinu, nahuatl, esperanto, romštinu, havajštinu a další → `MANIFEST_exotic.md`; pak všechny skeny znovu
- RemoteFox: naivní člověk by vyrobil text „buď moc, nebo málo náhodný“ → do hypotéz jako podmínka pro (a): generátor musí být naučitelný postup, ne jen něco, co projde sítem (Gaskell & Bowern: hranici jako Voynich B mají 3 z 35 lidí, každý jiným trikem)
- `lm_scan.py` přes rozšířený korpus hotov (`data/lm_scan.tsv`): 450 textů, 48 skupin, zisk slova minimum 0.031 (Philobiblon), 5 % 0.083, medián 0.239; Voynich 0,003–0,005. Nové skupiny (rozsah): albanian 0.228–0.517; armenian 0.104–0.295; basque 0.256–0.622; berber 0.358–0.467; coptic 0.490–0.490; croatian 0.042–0.120; geez 0.106–0.129; georgian 0.456–0.456; greek 0.162–0.222; greekvern 0.342–0.397; hungarian 0.109–0.562; maltese 0.107–0.217; ocs 0.125–0.375; sicilian 0.231–0.231; syriac 0.554–0.554; turkish 0.777–1.080

## „Když tam není informace, musí to být moc nebo málo náhodné“ (RemoteFox) — `scripts/human_randomness.py`
- okna 150 slov, medián přes okna: podíl různých slov / podíl jednorázových / nejčastější slovo / totéž slovo dvakrát po sobě / opakované dvojice / bity na slovo
- Voynich herbář A 0,673 / 0,790 / 0,067 / 0,013 / 0,027 / 6,31; hvězdy 0,720 / 0,796 / 0,053 / 0,007 / 0,027 / 6,48; lázně 0,567 / 0,718 / 0,073 / 0,013 / 0,067 / 5,96
- 481 skutečných textů (5 % / medián / 95 %): různá slova 0,567 / 0,673 / 0,817; opakované dvojice 0,023 / 0,074 / 0,185; totéž slovo dvakrát 0 / 0 / 0
- 36 lidí (Gaskell & Bowern): různá slova 0,513 / 0,813 / 0,977 (jednotlivci 0,47–0,98); opakované dvojice 0 / 0,027 / 0,201 → typický člověk vymýšlí pořád nová slova (náhodnější než text), menšina se opakuje; v pásmu skutečných textů 16 z 36
- `gen_a` 0,707 / 0,800 / 0,067; B zamíchaný přes celý text 0,720 (dvojice 0,000)
- → Voynich leží bohatostí slovníku přesně tam, kde skutečné texty, ve všech třech sekcích; lidé z hlavy se rozptylují na obě strany. Tahle míra sama improvizaci nevylučuje (16 z 36 lidí se trefí), ale dohromady se švem mezi slovy (úroveň B jen 3 z 35) a s tím, že pět písařů drží stejné hodnoty, mluví pro naučený postup. Totéž slovo dvakrát po sobě: Voynich 0,7–1,3 %, skutečné texty skoro nikdy.

## Šifry RemoteFox „z hlavy“ proti sítu (`scripts/j_cipher.py`)
- RemoteFox: „pseudorandom měním encoding jednoho písmena na dvě jiná, 2–3 kandidáti pro všechno a házím si v hlavě kostkou … nebo padding, 1:1 jedno písmeno, za které narvu random druhé“; ptá se, jestli to udělá koncovky a ovlivňování
- italština (Crescenzi) a latina (Platearius), 23 000 slov, 18 obecných faktů; Voynich B 18/18
- prostý text 5 / 3; dvojznaky k = 2: 2 / 4; k = 3: 3 / 4; k = 3 se setrvačností ruky (70 % vezme kód začínající naposled napsaným znakem): 3 / 3; výplň: 4 / 4
- co šifra umí: zisk slova 0,40–0,60 → 0,000–0,012 (návaznost slov zmizí, jako ve Voynichu); pevnost pozic 0,63–0,68 → 0,78–0,83 (Voynich 0,80)
- co rozbije: každé slovo má desítky zápisů → entropie slov 11,4–13,4 bitu (Voynich 8,9), hapaxy 0,87–0,95, typů/tokenů 0,57–0,83, top 10 jen 3–14 %; slova 2× delší, rozptyl délky 5,5; bity na znak 3,0–3,4 (1,89)
- šev mezi slovy: 0,01–0,06; se setrvačností 0,11–0,13 (Voynich 0,24; jazyk 0,09–0,13) → lidská „kostka“ část švu vyrobí, celý ne; koncovky nevzniknou
- → náhodná volba po písmenech a malý opakující se slovník se vylučují: buď se volí náhodně (a slova se neopakují), nebo se slova opakují (a pak volba není po písmenech náhodná). Voynich slova opakuje jako běžný text → jednotka, kterou se volí, je slovo nebo jeho velká část, ne písmeno.

## Šifry „z hlavy“ postavené na slotech slova (`scripts/head_ciphers.py`)
RemoteFox: „vymysli různé podobné šifry … něco co děláš v hlavě rychle, jedna dvě operace, jedna tabulka co není úplně giga … a když víme to o těch koncovkách, tak to na to vztáhnout“.
- stavba: slovo = jádro + koncovka, oba sloty z malé tabulky převzaté z Voynichu B (i-tá nejčastější jednotka podkladu → i-té nejčastější jádro / koncovka); `qo-/o-` před gallows podle konce předchozího slova; italština (Crescenzi) a latina (Platearius), 23 000 slov výstupu, 9 slov na řádek
- **bez volnosti** (text / seznam = slova zamíchaná po 300 / každé třetí slovo výplň), faktů z 21 · bity na slovo · zisk slova · konců na kmen · šev:
  - dvojice písmen: 8 · 7,65–7,70 · 0,59–0,65 (seznam 0,45–0,57; výplň 0,10–0,13) · 1,6 · 0,07–0,12
  - slabika: 8–10 · 7,5–7,7 · 0,63–0,78 (seznam 0,51–0,59; výplň 0,13–0,18) · 1,76–1,86 · 0,04–0,10
  - první + poslední písmeno: 8–13 · 6,6–7,2 · 0,11–0,19 (seznam 0,001–0,002; výplň 0,02–0,03) · 1,4–1,5 · 0,05–0,07
  - první dvě + poslední: 10–13 · 8,14 (it.) / **8,91 (lat.)** · 0,31–0,34 (seznam 0,000–0,001) · 1,2–1,5 · 0,04–0,08
  - souhlásky + poslední samohláska: 11–13 · 8,9–9,6 · 0,37–0,42 (seznam 0,000) · 1,0–1,3 · 0,05–0,07
- společné díry: šev (Voynich 0,24), podíl jednorázových slov, konců na kmen (Voynich 2,23)
- **s volnou koncovkou** („kostka“ jen v koncovce: hodnota určí jednu z 5 tříd, v každé 3 koncovky, bere se ta, která líp navazuje na začátek dalšího slova, β = 3; obliba koncovek přelosovaná po 1100 slovech):
  - první dvě + poslední nad seznamem: italština **16/21** (zisk slova 0,000, zisk tříd 0,206, šev 0,34, 9,40 bitu, konců na 90 % 11, na kmen 1,62, jednorázových 0,34), latina 14/21 (9,82 bitu — mimo rozsah)
  - první + poslední nad seznamem: 15 / 14; souhlásky + samohláska 13 / 12; dvojice a slabiky 11–12 (zisk slova 0,11–0,21 zůstává)
  - nad souvislým textem zisk slova 0,03–0,21 → neprojde
- co ještě padá u nejlepší: podíl jednorázových slov (0,34 proti ≥ 0,58), vazba přes konec řádku (volba koncovky hledí i přes zalomení — chyba simulace, opravit), pokrytí top 10, ABA, shluky častých slov; zisk tříd 0,17–0,29 je nad Voynichem (0,098)
- výhrady: tabulky jsou z Voynichu, takže tvar slov sedí zadarmo; „seznam“ je jen zamíchaný text; parametry (5 tříd, 3 volby, β) jsem nezkoušela ladit a nesmí se ladit proti týmž faktům bez kontroly na neladěných rysech
- → pracovní obraz uvnitř rámce „šifrovaný jazyk“: **heslovitý podklad + zkratka slova do dvou slotů (začátek → jádro, konec → třída koncovky) + volná koncovka volená podle návaznosti**. Čtení je ztrátové (z koncovky zbyde třída), čte ho ten, kdo ví, o čem text je.

## Čemu odpovídají vlastnosti textu? Čísla (`scripts/numerals.py`)
- RemoteFox: „pokud tohle víme, co tomu odpovídá?“ → `PROPERTIES.md` v kořeni (20 vlastností)
- text z čísel psaných římskými číslicemi (23 000 čísel, 9 na řádek): libovolná čísla do 3000 / čísla s rozsahem měněným po 300 slovech / dny a stupně: 7 / 7 / 5 z 18
- trefí: bity na znak 2,01 / 2,01 / 1,79 (Voynich 1,89; žádný ze 450 textů), konců na 90 % slov 9 / 10 / 8 (14), konců na kmen 2,18 / 1,96 / 1,61 (2,23), zisk slova 0,000, bitů na slovo 8,67 / 9,26 / 7,10
- netrefí: pevnost pozic 0,52–0,61 (znaky i, x, c stojí kdekoli), šev 0,00, jednorázová slova 0,00–0,48, rozptyl délky slova 1,8–2,4
- → právě ty tři vlastnosti, které nemá žádný jazyk (předvídatelné znaky, málo konců na každém kmeni, žádná návaznost), má zápis čísel: slovo složené ze slotů, každý slot z malé sady, položky na sobě nezávislé. Neříká to, že Voynich jsou čísla, ale že jeho slova jsou stavěná jako *notace* (kód ze slotů), ne jako hláskový zápis.

## Exotické jazyky (agent, `data/period/MANIFEST_exotic.md`) — „jazyk, co je pro nás hodně exotický“ (RemoteFox)
- 59 textů ve 37 skupinách, 5,8 mil. slov: klasická čínština (pinyin, tón jako písmeno; herbář a lékařství), vietnamština (Telex), tibetština (Wylie), sanskrt se sandhi, páli, tamilština, střední velština, irština (herbář 1415), manština, bretonština, kornština, gaelština, mongolština, mandžuština, nahuatl, korejština, malajština, havajština, maorština, romština, svahilština, zulu, xhosa, joruba, hauština, amharština, kečuánština, tagalog, telugština, kannadština, litevština, finština, estonština, stará severština, gótština, stará angličtina; nepovedlo se: japonština, čagatajština, grónština
- esperanto staženo jako kontrola pravidelné stavby slova; RemoteFox: „esperanto ne, to je moderní blbost“ → přesunuto do `data/controls/`, mezi jazyky se nepočítá (zisk slova 0,12–0,22, konců na 90 % 53–54, na kmen 1,4–1,5 — Voynichu se nepodobá)
- **zisk slova** (`lm_scan.py`, 503 textů bez esperanta): nové minimum sanskrtský *Aṣṭāṅgahṛdaya* 0,020 (verš, sandhi a složeniny → skoro každé slovo jedinečné), pak Philobiblon 0,031; Voynich 0,003–0,005. Čínština 0,23–0,75, vietnamština 0,36–0,74, tibetština 0,37–1,07, velština 0,22, irština 0,25–0,47, sanskrt 0,020–0,19, páli 0,30–1,06, mongolština 0,60, havajština 0,46, zulu 0,84
- **koncovky** (`burst_scan.py`): konců na 90 % slov — čínština 19–21 (**první texty uvnitř Voynichova rozsahu 11–24**), páli 26–27, kečuánština a telugština 27, joruba a havajština 29; konců na kmen — čínština 2,20–2,35 (Voynich B 1,95–2,47, A 3,03), vietnamština 1,67–2,13, tibetština 1,65–1,94, irština 1,39–1,93
- **mezera daná okolím** (`space_info.py`): čínština 88–89 % (nad Voynichem 68–80 %), vietnamština 78–80 %, tibetština 61–75 %
- **typologie konců** (`ending_typology.py`, 85 skupin, 175 z 222 vzorků najde svůj jazyk): Voynich B nejblíž sicilština 2,7–3,3, ligurština 2,9, tibetština 3,3–3,4; A ligurština 3,5, vietnamština 3,9, čínština 3,9 (dva vzorky jednoho jazyka 0,3, různé jazyky 2,4) → pořád mimo
- **řez před častým písmenem bez mezer** (`gallows_split.py`, 505 textů): 5 % 0,018, medián 0,098 — beze změny
- → jednoslabičné jazyky zapsané po slabikách mají stavbu „slova“ jako Voynich (slot začátek + slot konec, málo konců na každém začátku, mezery předvídatelné). Tím se potvrzuje, že Voynichovo slovo vypadá jako **slabika nebo kód ze dvou slotů**. Návaznost ale mají silnou jako každý jazyk, takže samy Voynich nevysvětlí. Keltské mutace a sanskrtské sandhi šev jako Voynich nedělají (šev v sítu doplnit po doběhnutí `sieve_scan.py`).
- `sieve_scan.py` spadl na dělení nulou ve faktu „opakované dvojice“ (text bez jediné opakované dvojice po zamíchání) → opraveno ve `facts.py`, běží znovu

## Síto na 503 textech včetně exotických (`sieve_scan.py`, po opravě dělení nulou)
- 18 obecných faktů: minimum 1, medián 4, maximum **9** (bretonská kázání 1906); 8: irský herbář 1415 (*Materia medica* Tadhga Ó Cuinn), perský *Kifāya*; rozdělení 1: 14, 2: 37, 3: 98, 4: 131, 5: 116, 6: 74, 7: 30, 8: 2, 9: 1
- **OPRAVA „nemá žádný text“:** informace na znak v rozsahu Voynichu mají 3 texty z 503 — klasická čínština po slabikách (2,11–2,15); pevnost pozic ≥ 0,75 má 16 textů (čínština 0,96, vietnamština 0,80, sanskrt 0,81). Na 450 hláskových textech to bylo 0 a 0.
- čínština: 7 z 18; šev 0,012–0,020, vazba uvnitř řádku 3–26 mbit, zisk slova 0,23–0,73 → slabiky mají správný tvar, ale žádné pravidlo na švu a silnou návaznost
- šev (0,15–0,45) má 118 textů: velština (Mabinogion) 0,34 a 263 mbit, irský herbář 0,16 a 130 mbit, sanskrt (Vágbhata) 0,50 a 467 mbit, tibetština (Vinaja) 0,25 a 243 mbit
- poslední znak / slovo jako prediktor začátku dalšího slova (Voynich 1,38; rozsah 1,05–3): sanskrt 11,1 (sandhi řídí hláska a slova se skoro neopakují), velština 0,42, irština 0,28, tibetština 0,59, čínština 0,05–0,10 → **typ Voynichova švu („rozhoduje znak, ne slovo“) má z jazyků jen sanskrtské sandhi**; keltská mutace je spouštěná slovem (to už ukázala kalibrace na Anonimo Romano)
- → mozaika: stavbu slova má čínština, šev sanskrt, nulovou návaznost nikdo; žádný text nemá dvě z toho najednou

## Dobové texty z „neznámých slov“ (agent, `data/controls/magic/MANIFEST_magic.md`; `scripts/small_texts.py`)
- kandidát „čemu odpovídají vlastnosti“: magické modlitby a seznamy jmen (bez vět, jména s pár koncovkami, jednotlivá slova u obrázků)
- žánr dává málo textu: nad 2 000 slov jen Liber Iuratus Honorii (3 646; modlitby z neznámých slov + seznamy andělů), Deeův Liber Loagaeth 1583 (5 250; nespolehlivé dělení slov), Trithemiova Steganographia 1499 (2 247; „zaříkání“ jsou krycí text šifry) a plný latinský text Ars notoria (17 182, z 96 % běžná latina); samotná neznámá slova Ars notoria 653; ostatní pod 1 300. Texty se obsahově překrývají (Iuratus ⊃ Ars notoria, Raziel; Lemegeton = jména ze Steganographie). Uloženo mimo sadu jazyků v `data/controls/magic/`.
- prvních 2 000 slov; Voynich B (11 oken) medián / A (5 oken) medián / 646 textů medián (5–95 %) / Iuratus / Steganographia / Loagaeth:
  - bity na znak 1,91 / 2,13 / 3,08 (2,87–3,45) / 3,32 / 3,10 / 3,26
  - pevnost pozic 0,80 / 0,78 / 0,63 (0,58–0,71) / 0,73 / 0,74 / 0,64
  - různých slov 0,35 / 0,37 / 0,37 (0,26–0,57) / 0,96 / 0,80 / 0,80
  - konců na 90 % slov 14 / 22 / 53 (34–121) / 59 / 45 / 80
  - konců na kmen 2,12 / 2,68 / 1,52 (1,19–1,98) / 3,00 / 1,66 / 5,57 (u textů, kde se skoro nic neopakuje, je tahle míra na pár kmenech — nevěřit)
  - šev 0,224 / 0,126 / 0,094 (0,035–0,246) / 0,035 / 0,073 / 0,040
- → texty z vymyšlených nebo zkomolených slov se Voynichu nepodobají: znaky běžné, skoro žádné slovo se neopakuje, šev žádný. Stejný obraz jako u lidí píšících nesmysly (vymýšlejí pořád nová slova). Voynich slova opakuje jako běžný text → **jeho slova nejsou jednorázové výtvory, ale kusy ze zásoby**.

## Noční blok 1. 10. (RemoteFox: „pokračuj jak chceš … dokud se někam nedostaneme“)
### 3. 10. 20:48 · Skutečné seznamy a víc zápisů téhož slova
- zisk slova u seznamových a tabulkových textů (`lm_scan.tsv`): algorismus 0,129, *Alphita* 0,154, Dioskoridés 0,222, městské právo 0,268, *Libro de las cruces* 0,310, kuchařky 0,348–0,560, čínský herbář 0,409, pozemková kniha 0,429, irský herbář 0,472, *Libros del saber de astronomía* 0,599 → hypotéza „seznam“ drží jen pro náhodné pořadí položek
- `homophone_scan.py` (503 textů, K zápisů na slovo losovaných u každého výskytu; okno 8,4–9,6 bitu a zisk ≤ 0,025): K = 1 / 4 / 8 / 16 → v okně 0 / 0 / 0 / 0 textů; medián bitů 9,42 / 11,08 / 11,83 / 12,48, medián zisku 0,411 / 0,058 / 0,015 / 0,003. Texty pod 9,6 bitu při K = 4: maorština 0,139, havajština 0,187, *Libro de las cruces* 0,598 — chudý slovník znamená silnou návaznost.
### 3. 10. 20:48 · Popisky a text (`label_links.py`)
- 35 stránek s popisky i textem, 462 popisků; výskyt slova z popisku na 1000 slov textu, vlastní stránka / stránky téhož archu / zbytek sekce:
  - farmacie A (15 stránek, 239 slov): přesně 1,20 / 1,32 / 1,40 (p 0,59); bez předpony 2,74 / 2,56 / 2,76; do jedné editace 11,5 / 11,1 / 10,5
  - lázně B (11 stránek, 118 slov): přesně 3,86 / 3,08 / 3,23 (**p 0,006**); bez předpony 12,7 / 12,0 / 10,2 (p 0,42); do jedné editace 22,8 / 23,6 / 21,3
  - vše (33 stránek, 447 slov): 2,03 / 1,80 / 1,95 (p 0,16)
- 60 % slov popisků je někde v textu, 16 % na vlastní stránce, 24 % na stránce téhož archu; vzácné shody jsou skoro vždy jinde (z 16 nejvzácnějších ve farmacii jen 2 na vlastní stránce)
### 3. 10. 20:48 · Volnost koncovky (G8) a čísla
- podíl nejistoty posledního znaku, který zbyde po známém zbytku slova: Voynich 23–33 %; 503 textů 4 % / 8,5 % / 16 % (5 % / medián / 95 %), maximum mimo čínštinu 22 % (janovské rýmy); čínština 40–50 %, vietnamština 12–20 %, tibetština 10–18 %; římské číslice 49 %
### 3. 10. 20:48 · Koncovka podle toho, co následuje (`pausal_endings.py`) — RemoteFox: „stejná slova vyjdou různě“
- tabulka v `FACTS.md` D16; popisky a konce řádků mají společné: víc `-y`, bez koncovky a `-dy`, skoro žádné `-ey/-eey`, míň `-ain`; `-am` jen na konci řádku
- přepisy na úrovni téhož jádra: popisky `ey → ∅` +0,152 bitu (B), `eey → ∅` +0,120 (A); konce řádků B nic (≤ +0,009), A `l → am` +0,054, `eey → am` +0,051; kalibrace 503 textů nejvýš +0,009
- → změna na konci řádku není prostá záměna jedné koncovky za druhou u téhož jádra; u popisků částečně ano (`-ey/-eey` odpadá)
### 3. 10. 20:48 · Jak přísný je šev (`seam_rule.py`) — RemoteFox: „je to vždycky? statisticky významné? jak časté?“
- B, 20 606 dvojic uvnitř řádků: první znak dalšího slova uhodnu ve 25,4 % (vždy nejčastější), s posledním znakem předchozího 33,6 %, se dvěma znaky 34,2 %, s celou koncovkou 34,0 %
- tvar předpony u jader na gallows (bez / `o-` / `qo-` = 16 / 40 / 44 %): 44,0 % → 59,0 % (poslední znak) → 59,6 % (koncovka); s jádrem 57,8 %, s pozicí v řádku 56,4 %, s tvarem předchozího slova 57,0 %; samotné jádro 45,6 %
- A, 9 674 dvojic: první znak 29,8 → 29,5 %; předpona 40,9 → 48,5–51,6 %
- 503 textů (řádky po 10 slovech): poslední písmeno přidá medián 1,2 bodu, 95 % 4,9, maximum 14,9 (*Libro de las formas e imágenes*), tamilština 11,6, sanskrt 9,8–11,4, *Libro de las cruces* 10,5, pozemková kniha 9,8 → B (+8,2 bodu) je nad 95 % textů, A (−0,3) pod mediánem
- → šev je velmi spolehlivě nad náhodou a týká se skoro každé dvojice slov, ale je to sklon: 40 % tvarů předpony neurčí nic z toho, co umíme měřit
### 3. 10. 20:48 · Rešerše literatury (agent, `docs/reserse/literatura_2026-10-01.md`)
- známé: arch jako jednotka (Layfield & Davis 2026; Zandbergen; Stolfi 1999), přechod A→B (Zandbergen; Parisel 2026b má skokový přepínač `cho/che`), slova jako slabiky (Stolfi 2002; proti Rozanova & Temerev), mezery z okolí (Rozanova & Temerev), popisky (Zandbergen 2026, Ponzi 2016)
- nové: test gallows jako oddělovače; test zkratky „začátek + třída konce“ na úrovni slov; kalibrace na 503 textech
- zapsáno do `FACTS.md` oddíl O; `scripts/rare_stream.py` (obsah jen ve vzácných slovech?) ještě běží

### 3. 10. 20:48 · Obsah jen ve vzácných slovech? (`rare_stream.py`) — ne
- bez 50 nejčastějších typů (zbyde 52–56 % slov): zisk slova B 0,000, A 0,000; opakované dvojice 1,84× / 1,94× nad zamíchané po 300 slovech; sousedé do jedné editace 1,7× / 1,9×
- bez 200 nejčastějších (zbyde 29–31 %): zisk 0,000; opakované dvojice 1,20× / 1,50×; blízcí sousedé 2,8× / 2,7×
- 503 textů bez 50 / 200 nejčastějších: zisk slova 5 % 0,037 / 0,011, medián 0,145 / 0,065; opakované dvojice 5 % 5,9× / 14,5×, medián 10× / 33×; blízcí sousedé medián 1,0× / 1,8×
- jen 50 nejčastějších typů: zisk slova Voynich 0,005 (texty 5 % 0,002, medián 0,016 → Voynich uvnitř); jen 200: 0,003–0,005 (texty 5 % 0,033 → pod)
- → obsahová slova skutečných textů tvoří ustálené dvojice řádově častěji; Voynichova vzácná slova ne
### 3. 10. 20:48 · Ověření z rešerše
- H5 po složkách herbáře A písaře 1 (stejný arch / jiný arch téže složky; koncovky, předpony, častá slova, vzácný slovník; p koncovky, p vzácný slovník z 2000 permutací): A 1,77 1,91 1,45 0,110 / 2,39 2,56 1,48 0,082 (0,037; 0,029); B 0,94 1,18 0,97 0,126 / 1,37 1,52 1,22 0,118 (0,018; 0,41); C 1,65 1,48 1,16 0,141 / 2,66 3,04 1,58 0,101 (0,012; 0,012); D 1,75 … / 1,97 … (0,14; 0,26); E (0,32; 0,32); F (0,67; 0,33); G 1,67 / 2,44 (0,066; 0,13) → směr 7 ze 7 u koncovek i vzácného slovníku
- `cho/che` po stránkách: histogram podílu `che` v 10 pásmech 14 15 31 20 13 12 12 23 34 31; uvnitř archu se podíl liší o medián 0,17, u 5 z 50 archů o víc než 0,4
### 3. 10. 20:48 · Má pořadí slov směr? (`order_asymmetry.py`)
- dvojic různých slov viděných spolu aspoň 4×: B 652, A 240; asymetrie nad férovou minci B 0,176, A 0,138; zamíchané v řádku −0,013 / −0,023; `gen_a` 0,095; texty 5 % 0,434, medián 0,586, minimum 0,373 (čínský *Shiji*)
- dvojice do jedné editace: B 0,122, A 0,103, `gen_a` 0,055; směr změn o jeden znak B 0,086, A 0,063, `gen_a` 0,029, zamíchané −0,02 až −0,04
- nejjednosměrnější dvojice B: `or ain` 64/3, `s ain` 41/3, `r ain` 31/1, `ar ain` 36/4, `ol chedy` 46/11, `ain kain` 31/5, `chedy keey` 45/16, `kain chckhy` 55/23, `kal chedy` 59/26; A: `s ain` 24/0, `chol dain` 49/13, `kol dain` 24/8 a dalších 9 dvojic s `dain` na druhém místě
- změny o jeden znak B: `ch→k` 109/62, `−d` 87/58, `+k` 72/50, `−e` 112/91
### 3. 10. 20:48 · Řádek jako záznam s políčky? (`line_fields.py`) — ne
- informace místa v řádku o vnitřních slovech (60 nejčastějších + ostatní), od začátku / od konce řádku, mbit nad zamíchaný vnitřek: hvězdy 20,5 ± 2,3 / 8,2 ± 2,5; herbář A 17,1 ± 4,7 / 9,4 ± 3,9; lázně 6,5 ± 5,5 / 1,1 ± 3,8; `gen_a` −0,4 ± 0,9; první znak 18–26 (hvězdy, herbář A), koncovka 4–13, délka 0–5

### 3. 10. 20:48 · Generátor bez obsahu s nastavením po arších (`scripts/gen_d.py`)
- `gen_a` + (1) po 1100 slovech přelosovaná obliba každé koncovky a každého prvního znaku jádra (lognormální, šířka `taste`), kandidát přijat úměrně oblibě; (2) s pravděpodobností `fresh` nové slovo z pravidel písma, dlouhé aspoň `long` znaků; (3) zásoba 3000 slov se Zipfovým exponentem `zipf`
- kolo 1 (taste × fresh): taste 0,6 → 20/21 (padá jen podíl jednorázových slov 0,50); taste 1,0–1,4 přestřelí počasí koncovek (278–356 mbit) a oslabí šev
- kolo 2 (+ zipf, long): hapaxy projdou při zipf 1,05, fresh 0,11, long 6, ale pokrytí top 10 vyjde 0,30; při zipf 0,9 chybí hapaxům 0,015
- kolo 3: **taste 0,6, fresh 0,11, zipf 0,95, long 6 → 21/21**; sousední nastavení 18–20
- 8 semínek: 21, 21, 20, 20, 20, 19, 19, 19; hranice: hapaxy 0,565–0,576 (≥ 0,58), shluky 1,19–1,20 (≥ 1,25), jednou top 10 0,289
- neladěné míry, Voynich B / `gen_a` / `gen_d`: zisk tříd 0,098 / 0,038 / 0,030; konců na 90 % 14 / 14 / 13; konců na kmen 2,23 / 2,33 / 2,19; volnost koncovky 23 / 27 / 23 %; asymetrie pořadí 0,175 / 0,090 / 0,083; mezery z okolí 79 / 81 / 83 %; různých slov v okně 0,67 / 0,69 / 0,67; totéž slovo dvakrát 1,3 / 0,7 / 1,3 %; `-y` uprostřed / na konci řádku 10 → 20 % / 11 → 10 % / 9 → 9 %; `-am` na konci 15 / 2 / 2 %; délka hapaxů 6,0 / 6,5 / 6,8
- zbytkový směr: bez slov o 1–2 znacích asymetrie B 0,110, A 0,113, `gen_d` 0,060; jen slova ≥ 4 znaky B 0,085, A 0,050, `gen_d` 0,040; zisk tříd B 0,057 → 0,026, `gen_d` 0,025 → 0,005 → polovinu rozdílu dělají rozdělené kousky slov (`s ain`, `or ain`), zbytek silnější šev
- výhrada: tři kola ladění proti týmž 21 faktům; nezávislá je jen kontrola na neladěných mírách (6 z 9 sedí)
- → text bez obsahu jde postavit ze čtyř přísad: pravidla stavby slova, zásoba oblíbených slov + průběžná tvorba nových, navazování přes šev, nastavení po arších. Co model nemá a Voynich ano: tvary slov na konci řádku a u popisků, rozdělené kousky, zdobné iniciály.

## Páry rostlin přes skeny (RemoteFox: „zkus ty páry rostlin přes skeny“)
- staženo 11 farmaceutických snímků ve velikosti až 15 Mpx (`scripts/plants/hires.py` → `data/scans/hires/`; server má strop 16 Mpx, dvoustrany jdou zmenšené); výřezy `scripts/plants/view.py`
- čtení popisků na skenu jde: EVA `ch` = dvojité „c“ s příčkou, `k` = gallows, `8` = `d`, `9` = `y`; ověřeno na řádcích, kde přepis a mřížka sedí
- z 14 párů s popiskem „odvozeno“: 9 potvrzeno, 1 opraven (#28: `chokaro` místo `darcheor`), 3 doplněny (#18 `ofaldo`, #19 `sorory`/`okol`, #26 `sodar`), 1 neurčen (#36 na f101v); silný pár #8 (`chokam` → f48v) potvrzen; u rostlin #203–#206 na f102 popisky nejsou
- `scripts/plants/label_test.py` (128 herbářových stránek; pořadí stránky rostliny podle nejmenší normalizované editační vzdálenosti popisku ke slovům stránky; 0,5 = bez vztahu; 20 000 permutací):
  - silné (5): psaný tvar 0,206 (p 0,005), bez předpony 0,333 (p 0,080), jen jádro 0,402 (p 0,22); jednotlivě koldarod 0,33, odalydary 0,08, loralody 0,10, daseky 0,37, chokam 0,15
  - slabé (24): 0,515 / 0,477 / 0,525; ověřené na skenu (13): 0,490 / 0,437 / 0,475; podle tagu (11): 0,544 / 0,524 / 0,584
  - vše (29): 0,461 (p 0,21)
- kontrola archem: ostatní popisky z téže farmaceutické stránky proti stránce rostliny: 0,63, 0,62, 0,57, 0,44, 0,40 (průměr 0,532); vlastní popisky 0,206; p 0,003
- proti stránkám téhož herbářového archu (vzdálenost vlastní stránky / ostatních): koldarod 0,50 / 0,50 0,50 0,38; odalydary 0,44 / 0,56 0,67 0,22; loralody 0,38 / 0,62 0,50 0,62; daseky 0,50 / 0,50 ×3; chokam 0,20 / 0,40 0,40 0,20
- vzácnost nejbližších slov: `dalory`, `qolody`, `ckheeky` jediný výskyt v celém textu; `daror` 3×; `okam` (po sloučení `k/t`) 74×, na 25 ze 128 herbářových stránek
- obrazoví kandidáti (26, montáže): žádný nový pár, o kterém bych byla přesvědčená
- → náznak z původních čtyř párů trvá a kontrolu archem ustál; nový nezávislý pár jde stejným směrem, ale stojí na častém slově; slabé páry neukazují nic (buď to nejsou tytéž rostliny, nebo vztah neexistuje). **Rozhodnuté to není** — na to je potřeba víc párů, na kterých se shodne víc lidí (Knowlesova tabulka ~108 párů s hodnocením není veřejná).
### 3. 10. 20:48 · Končí herbářová stránka „jménem“? — ne (jen tvar slova o samotě)
- podnět: slova podobná popiskům silných párů stojí ke konci stránky a jsou jednorázová (`dalory` poslední slovo f23r, `qolody` ř. 11/13 f19r, `daror` ř. 8/10 f18v)
- podíl jednorázových slov podle místa (128 herbářových stránek): první slovo stránky 44,5 % (iniciála), poslední slovo stránky 26,4 %, poslední slovo jiných řádků 18,9 %, první slovo jiných řádků 13,9 %, vnitřní slova 8–9 %
- vzdálenost k nejbližšímu farmaceutickému popisku (202 popisků o 4+ znacích), jednorázová slova o 4+ znacích: poslední slovo stránky 0,314 (n = 29), jiná vnitřní jednorázová slova 0,362 (p 0,005) — ALE proti jednorázovým posledním slovům jiných řádků 0,337 (p 0,12); proti popiskům jiných sekcí 0,278 vs 0,301 (p 0,11)
- → rozdíl dělá hlavně to, že slova na konci řádku a popisky sdílejí tvar „o samotě“ (D16); poslední slovo stránky se popiskům nepodobá průkazně víc než poslední slova jiných řádků

## Popisky v lázních (RemoteFox: „zkus ty popisky vody a ingrediencí v lázních“) — `scripts/balneo_labels.py`
- přepis ZL rozlišuje v sekci B popisky `Ln` (63 lokusů, postavy) a `Lt` (47, trubky a voda); ověřeno na skenu f84r: sedm popisků nad skupinami postav v nádrži je `Ln`, `ololal` u výtoku vody vlevo je `Lt`
- profil (postavy / trubky): začíná na `o` 55 / 70 %, na `d` 22 / 13 %; konec `-y` 56 / 41 %, `-l` 20 / 35 %; délka 4,83 / 5,57; nikdy v textu 16 / 33 %; typický počet výskytů v textu 11 / 2; dvouslovných 3 / 15 %
- druh z tvaru (naivní Bayes na předponě, začátku jádra, koncovce, posledním znaku, `e`, délce; jedna stránka vždy vynechána): 46,6 %; druhy zamíchané uvnitř stránek: průměr 48,5 %, 95 % 58,5 %; p 0,66 → **druh věci z popisku nepoznám**
- jednotlivé rysy (22 testů): `o-` na začátku −0,16 (p 0,040), ostatní p 0,12–1,0
- slova u obou druhů: darol, okain, okal, okaly, okchdy, okedy, okol, ykedy (8; zamícháno 5,6; p pro „tak málo nebo méně“ 0,97 → žádné oddělení slovníků)
- popisky na víc stránkách jsou nejčastější slova textu: `okedy` (f75v, f77r, f82v, f84r), `okain` (4 stránky), `okol`, `okchdy` (3)
- vazba na text vlastní stránky podle druhu (výskyt na 1000 slov; vlastní / téhož archu / zbytek sekce; permutace uvnitř archu): postavy 3,39 / 2,20 / 2,39, poměr 1,54, p 0,003; trubky 4,40 / 4,13 / 4,22, poměr 1,07, p 0,112; oba druhy 1,25, p 0,003
- popisky po sekcích (mezi 100 nejčastějšími slovy sekce / nikdy v textu / typický počet v textu): lázně 31 % / 24 % / 8; farmacie 16 % / 49 % / 1; zodiak 19 % / 37 % / 2; kosmologie 22 % / 35 % / 3; astro 18 % / 40 % / 2; náhodné slovo textu je mezi 100 nejčastějšími v 55–72 %
- → popisky v lázních nevypadají jako jména věcí: postava a trubka dostávají tatáž běžná slova. Popisky postav se ale opakují v textu své stránky víc, než dá arch → buď text mluví o tom, co je u postav napsáno, nebo se popisky braly ze slov, která se na stránce zrovna psala. Směr z textu určit nejde.
- vazba podle vzácnosti slova (vlastní stránka / stránky téhož archu, na 1000 slov): postavy — vzácná (≤ 5× v textu, 24 slov) 0,00 / 0,08, žádné na vlastní stránce; střední (6–49×, 24) 1,17 / 0,67; častá (≥ 50×, 16) 11,8 / 7,7; trubky — vzácná (29) 0,11 / 0,03, jen 3 % na vlastní stránce; střední 0,56 / 1,18; častá 16,3 / 14,9
- → signál u postav dělají běžná slova, která jsou na té stránce zrovna častější; vzácné popisky (ty, které by vypadaly jako jména) se v textu vlastní stránky nevyskytují vůbec. To sedí na „popisek = slovo z toho, co se na stránce zrovna psalo“, ne na „text zmiňuje jméno z popisku“.

## Jeden systém pro pět písařů? Pravidla po rukách (`scripts/hands.py`)
- skupiny: ruka 1 (A, 10 481 slov), ruka 2 (B, 10 806), ruka 3 (A 750, B 10 908), ruka 4 (bez určení, 503), ruka 5 (B, 873)
- společné: `q` na začátku slova 99,2 / 99,3 / 98,0 / 99,6 / 100 / 100 %; `n` na konci 99,0 / 99,0 / 97,5 / 98,7 / 100 / 100 %; slova se dvěma gallows 1,1 / 0,9 / 0,7 / 1,2 / 0,8 / 2,5 %; začátek řádku na `y/s/d` 36 / 40 / 40 / 44 / 52 / 39 % (uvnitř 22 / 13 / 16 / 6 / 22 / 20 %)
- podle ruky: bity na znak 2,16 / 1,87 / 2,02 / 1,95 / 2,20 / 2,06; konců na 90 % slov 23 / 13 / 14 / 16 / 19 / 18; konců na kmen 2,95 / 2,15 / 2,48 / 2,56 / 2,64 / 2,09
- šev: `qo-` po `-y` / po jiném konci 14 / 6 %, 32 / 6 %, 20 / 10 %, 31 / 8 %, 11 / 3 %, 16 / 5 %; zisk přesnosti odhadu začátku slova +0,0 / +10,9 / +7,2 / +7,5 / +2,9 / +0,0 bodu → **šev mají silný ruce 2 a 3, ruce 1 a 5 skoro žádný** (v míře „kolik pomůže hádat“; sklon `qo-` po `-y` mají všichni 2–4×)
- konec řádku: `-am` 6,3 / 11,5 / 21,2 / 19,5 / 20,0 / 18,1 % (uvnitř 0,5–2,5 %)
- stránka začíná gallows `p`: 47 / 57 / 0 / 43 / 0 / 86 %
- volné varianty: `t` mezi `k` a `t` 41 / 33 / 37 / 35 / 42 / 35 %; `sh` mezi `ch` a `sh` 32 / 44 / 35 / 29 / 37 / 40 %; `aiin` mezi `ain` a `aiin` 84 / 61 / 79 / 64 / 80 / 81 %
- → jádro písma (kde smí který znak stát, stavba slova, značka řádku) je u všech stejné; síla švu, zkratka na konci řádku a volné varianty jsou věc ruky. Ruka 3 má svůj šev i své `-am` v A i v B. Text tedy písaři sami tvořili (nebo měl každý svou předlohu); kdyby opisovali jednu předlohu, šel by styl za předlohou, ne za rukou.
- RemoteFox: „hlavně proč … na podvod prostě uděláš random shit, to v tý době nikdo nepozná“ → struktura nebyla potřeba k oklamání; je vedlejší produkt způsobu vzniku

## Analýzy po rukách (`scripts/hands_full.py`) — RemoteFox: „kde je ruka 4, udělej ty analýzy po rukách“
- kolik kdo napsal (stránek; slov v odstavcích / v kruzích a paprscích / v popiscích): ruka 1: 113; 10 481 / 173 / 273 (herbář 7 967, farmacie 2 306; A). Ruka 2: 46; 10 806 / 187 / 135 (lázně 6 240, herbář 2 351, text 1 782; B). Ruka 3: 33; 11 703 / 0 / 5 (hvězdy 11 126, herbář 577; B 10 908, A 750). Ruka 4: 27; 540 / 2 331 / 699 (kosmologie 1 197, zodiak 947, astro 727; převážně bez určení A/B). Ruka 5: 7; 873 / 0 / 52 (herbář 579, text 294; B)
- z 52 archů s textem píše 50 jedna ruka; dvě ruce na archu H1 (1+5) a N1 (2+4)
- síto B (21 faktů) na rukách v plné velikosti: ruka 1 16/21 (šev 0,136, shoda koncovek 1,136, vazba uvnitř řádku 139 mbit, Zipfův poměr 0,72, `qok` po `-y` 0,32); ruka 2 21/21; ruka 3 20/21 (vazba přes konec řádku 48 mbit — text hvězd/receptů zčásti pokračuje přes zalomení)
- společné všem třem velkým rukám: zisk slova 0,002–0,003; shluky 1,40–1,70; počasí koncovek 149–168; hapaxy 0,65–0,67; opakované dvojice 1,24–1,37; ABA 1,8–2,4
- zisk tříd 0,036 / 0,071 / 0,086; volnost koncovky 33 / 23 / 27 %; konců na kmen 2,95 / 2,15 / 2,57
- okna 500 slov (medián; rozsah): bity na znak 2,05 (1,94–2,12) / 1,70 (1,52–2,01) / 1,87 (1,64–2,04) / 2,11 (1,89–2,21) / 2,00; pevnost 0,78 / 0,80 / 0,80 / 0,76 / 0,79; různých slov 0,53 / 0,43 / 0,54 / 0,60 / 0,61; konců na 90 % 20 / 11 / 14 / 19 / 19; konců na kmen 2,43 / 1,68 / 2,00 / 2,64 / 1,90; šev 0,12 / 0,23 / 0,25 / 0,14 / 0,16
- → dvě skupiny rukou: 2 a 3 (silný šev, málo koncovek, předvídatelnější znaky) a 1, 4, 5 (slabý šev, víc koncovek). Ruka 5 se počítá k B, ale švem a počtem koncovek patří k ruce 1; ruka 4 (kruhové texty) taky. Hlavní výsledky (žádná návaznost slov, shluky, počasí, pevná místa znaků) platí u každé ruky zvlášť.

## Jsou data v koncovkách? (`scripts/ending_channel.py`) — RemoteFox: „a nejsou ty data teda v koncovkách nějak?“
- proud koncovek (jedna na slovo, 16 koncovek + „žádná“), zisk z předchozí koncovky, held-out, v bitech na koncovku; v závorce totéž po zamíchání slov v řádku: ruka 1 0,014 (−0,015), ruka 2 0,028 (−0,007), ruka 3 0,008 (−0,022), ruce 4+5 −0,063 (−0,076; málo dat). Ob jedno: −0,018 až −0,024, stejně jako zamíchané (ruka 2 −0,023 proti −0,051).
- kalibrace, 503 textů: proud písmen textu 5 % 0,366, medián 0,675, minimum 0,223; proud posledních písmen slov (gramatická shoda) medián 0,039, 95 % 0,163, zamíchaný medián −0,037
- → pořadí koncovek nese nad zamíchaný řádek asi 0,03 bitu; proud písmen jakéhokoli z 503 textů nejméně 0,22. Je to i míň než běžná gramatická shoda konců slov v jazycích (medián rozdílu 0,08).
- kapacita: koncovka sama 3,4–3,7 bitu na slovo; když je známý zbytek slova, zbývá held-out nejvýš 2,7–2,9 bitu (horní mez; dřívější odhad na častých kmenech G8 je 23–33 %, tj. asi 0,8–1,2 bitu). Sloupce „+ první znak dalšího slova“ a „+ arch“ vyšly held-out výš než bez nich (řídká tabulka), takže neříkají nic.
- → místo v koncovkách je (řádově jedno písmeno na jedno až čtyři slova), ale co v něm je, nemá žádné pořadí. Zpráva psaná písmeno po písmenu, slabika po slabice ani číslice po číslici tak nevypadá. Zbývá jen zpráva předem rozmíchaná klíčem (pak by nešla poznat z principu) — a proti ní stojí, že koncovky jdou za archem, za rukou a za tím, jestli za slovem něco následuje (H4, D16, H11).

## Přeskakování slov (`scripts/word_distance.py`) — RemoteFox: „zkoušela jsi přeskakovat slova? každý druhý… kde je ta souvislost“
- held-out zisk z celého slova o 1 / 2 / 3 / 4 / 6 / 8 / 12 míst zpět, nad stránku se zamíchanými slovy (bity na slovo): ruka 1 0,025 / 0,001 / 0,003 / −0,002 / −0,001 / 0,003 / 0,001; ruka 2 0,047 / 0,004 / 0,003 / 0,000 / 0,001 / 0,003 / 0,001; ruka 3 0,021 / 0,002 / −0,002 / −0,001 / 0,002 / −0,001 / −0,001
- 517 textů (10 000 slov, „stránky“ po 150): medián 0,201 / 0,070 / 0,030 / 0,015 / 0,007 / 0,004 / 0,002; 5 % 0,075 / 0,018 / 0,005 / 0,002 / 0,000
- → u Voynichu je všechno na vzdálenosti 1 (šev) a od vzdálenosti 2 nic; texty doznívají postupně přes 3–4 slova. Proud každého druhého nebo třetího slova tedy návaznost nemá. Na vzdálenosti 2 je Voynich pod 5 % textů.
- sloupec „page“ (zamíchaná stránka sama) je u všeho záporný — tahle míra stránkový efekt nevidí; ten je změřený jinde (shluky, počasí koncovek).

## Katalog částí (`scripts/part_catalog.py` → `docs/KATALOG.md`)
- 34 315 slov odstavců A+B; 7 předpon (včetně žádné), 16 koncovek + žádná, 2 219 různých jader, z toho 1 469 jednou
- polovinu slov pokryjí 4 jádra (`k` 6 514, prázdné 5 572, `ch` 4 039, `kch` 1 317), 80 % 51 jader, 90 % 195
- mřížka předpona × koncovka (112 políček): u `k` obsazeno 74, u prázdného jádra 73, u `ch` 68, u `kch` 56
- předpona a koncovka nejsou nezávislé: `d`+`ain` 2,2×, `o`+`l` 2,7×, `o`+`r` 2,2×, `qo`+`eedy` 2,5×, `s`+`n` 3,9×; `d`+`edy` 0,4×, `d`+`eedy` 0,2×
- A proti B: `edy` 0,1 % → 12,2 %, `eedy` 0,1 % → 5,1 %, `ol` 13,2 % → 4,7 %, `or` 9,1 % → 2,7 %, `qo` 9,5 % → 17,5 %, `d` 14,6 % → 6,6 %; jádro `lk` 6 → 580

## „Attention“ po částech slova (`scripts/part_attention.py`) — RemoteFox: „analýzu s attention po všech třech částech“
- pro každou dvojici (část dřívějšího slova → část tohoto slova) held-out zisk nad stránku se zamíchanými slovy, vzdálenosti 1–4; řez předpona / jádro / koncovka a hrubý řez první znak / prostředek / poslední dva (ten i na 517 textech)
- vzdálenost 1, řez Voynich (ruce 1 / 2 / 3): koncovka → předpona 0,028 / 0,114 / 0,090; koncovka → jádro 0,043 / 0,071 / 0,069; koncovka → koncovka 0,022 / 0,024 / 0,024; jádro → předpona 0,006 / 0,066 / 0,050; jádro → jádro 0,025 / 0,049 / 0,051; celý řádek „předpona → cokoli“ −0,006 až 0,013
- vzdálenosti 2, 3, 4: všech 81 políček mezi −0,020 a 0,017, tj. šum
- hrubý řez, vzdálenost 1: poslední dva → první 0,144 / 0,248 / 0,228 (texty 5 % 0,093, medián 0,208, 95 % 0,430 → šev je silou v rozsahu jazyků); poslední dva → poslední dva 0,033 / 0,052 / 0,068 (texty 5 % 0,152, medián 0,322 → pod všemi); první → první 0,03–0,05 (texty medián 0,080, 5 % 0,028); první → poslední dva 0,010–0,019 (texty 5 % 0,065)
- texty na vzdálenosti 2: medián 0,024–0,103 ve všech políčkách, na vzdálenosti 3 0,011–0,042; Voynich nula
- uvnitř slova: předpona → koncovka 0,11 / 0,11 / 0,04 bitu, jádro → koncovka 0,83–0,87; hrubý řez první → poslední dva 0,27 / 0,28 / 0,18 (texty 5 % 0,68, medián 1,25). Začátek a konec téhož slova jsou skoro nezávislé, v textech nikdy. Pozor: v textech dělají část té vazby krátká slova, kde první znak a poslední dva jsou skoro celé slovo.
- → jediná vazba mezi slovy vede z konce slova (koncovka, u rukou 2 a 3 i jádro) do začátku hned dalšího slova. Shoda koncovek sousedů, která je v jazycích nejsilnější políčko, je u Voynichu nejslabší ze všech textů. Od vzdálenosti 2 nic v žádné části.

## Čtení očima (`scripts/reading_files.py`, `docs/pozorovani/`) — RemoteFox: „ať ti subagenti použijou oči… nechci výstup gramatiky, chci ty pozorování“
- první pokus (čtyři slepé vzorky v přeházené abecedě, `scripts/agent_samples.py`, pravidla počítaná v Pythonu) RemoteFox zastavuje jako další statistiku; doběhly dva: latinský herbář agent rozluštil a přečetl, Voynich B poznal a vazbu našel jen na švu. Zbylé dva zastaveny.
- druhý pokus: sedm čtenářů, každý jeden díl v syrové EVA (asi 6 000 slov), jen čtení, pozorování s adresami řádků → `docs/pozorovani/cast_1.md` až `cast_7.md`, souhrn `docs/pozorovani/SOUHRN.md`. Namátkou ověřeno 30 citovaných řádků, všechny sedí.
- všech sedm nezávisle: písmeno navíc před prvním slovem řádku; `p/f` nahromaděné v prvním řádku odstavce; `-m` na konci řádku (v A i uvnitř); „barva“ stránky nebo úseku při nezměněné hlavičce
- víc čtenářů: koncovku neřídí sousední slovo, u téhož kmene se v jednom řádku vystřídá řada koncovek; ozvěna (slovo a vedle totéž bez začátku); řetězy dvojčat lišících se jedním písmenem; popisek je běžné slovo textu téže stránky; popisky skoro bez `qo-`; plovoucí `l/r/s` s nestálou mezerou; zlomy uprostřed stránky
- jen jeden čtenář, k ověření: pořadí začátků řádků na stránce (`p/f/t/k`, pak `d`, pak `qo`); `-edy` = `-ed` + vyměnitelný konec; `-aiin` + `shey` jako začátek řádku v receptech; opakovaný sled `qokal otal otam` na konci řádku
- vada: díl 6 neměl ve čtecím souboru mezery mezi odstavci (hvězdy/recepty) — opravit v `reading_files.py`

## První písmena řádků: abeceda nebo číslování? (`scripts/line_initials.py`) — RemoteFox: „nevypadne z toho abeceda? číslování typu 1. nebo a, b, c“
- odstavce podle značky `<%>` v přepisu (740 odstavců, 3 390 dalších řádků); `reading_files.py` opraven stejně (díl 6 měl odstavce slité)
- první řádek odstavce začíná `p` 45 %, `t` 23 %, `k` 11 %, `f` 4 % (uvnitř řádku začíná slovo na `p` 0 %, `t` 2 %, `k` 4 %)
- další řádky začínají skoro jen šesti znaky: `o s d y q t`; proti začátkům slov uvnitř řádku je navíc `y` (16–20 % proti 4 %), `d` (15–26 % proti 9 %), `s` (13–21 % proti 12 %), chybí `ch` (3–5 % proti 18 %)
- druhý řádek: `d` 26 %, `o` 23 %, `y` 20 %, `q` jen 6 %; od třetího řádku `q` 16–21 %
- číslování A (značka se v seznamu neopakuje): různých prvních znaků v odstavci o 6+ řádcích 4,49 (A) a 4,38 (B), po zamíchání řádků napříč textem 4,63 a 4,73 → znaky se v odstavci opakují stejně jako náhodně, spíš víc
- sousední řádky se stejným prvním znakem: A 6,7 % (zamíchané 15,3 %, 95 % zamíchání 13,0–17,5), B 11,6 % (14,9 %, 13,1–16,6)
- zisk z prvního znaku předchozího řádku: A 0,117 bitu (zamíchané v odstavci −0,061), B −0,001 (−0,075)
- přechody (násobek nezávislé volby) A: `o`→`o` 0,1 (4 případy), `q`→`q` 0,1 (2), `q`→`t` 0,1, `o`→`q` 2,1, `q`→`ch` 2,9, `y`→`q` 0,4, `y`→`o` 1,6, `y`→`d` 1,6; B: `q`→`q` 0,3, `q`→`ch` 3,5, `o`→`o` 0,7
- → abeceda ani číslování to není (šest znaků, opakují se, druhý řádek nemá pevný znak). Je tam ale svislé pravidlo: řádek nezačíná stejně jako řádek nad ním (`o` pod `o`, `q` pod `q` skoro nikdy v A), po `o` chodí `q`. Kalibrace na textech není (texty v `data/period` nemají řádky rukopisu); jestli je to známé z literatury, neověřeno.

## Písmeno navíc na začátku řádku, zvlášť od slova pod ním (`scripts/extra_letter.py`) — RemoteFox: „zkus to písmeno navíc zvlášť“
- slovo čtu jako „písmeno + základ“, když je základ bez prvního znaku uvnitř řádků častější než celé slovo (a je tam aspoň 3×). Totéž kritérium uvnitř řádku dá 28–34 % (tolik vznikne samo), na konci řádku 32 %, u prvního slova řádku 49–56 % → asi pětina až čtvrtina prvních slov řádků má písmeno navíc
- která písmena: první řádek odstavce `p` 50 %, `t` 27 %, `k` 9 %; další řádky `y` 22 %, `s` 20 %, `d` 16 %, `t` 11 %, `q` 9 %, `o` 8 %
- písmeno se řídí tím, co následuje: před `t` je to `y` v 93 %, před `k` `y` 76 %, před `l` `o` 84 %, před `a` `s` 52 %, před `sh` `d` 43 % / `y` 29 %, před `ch` `y` 35 % / `d` 28 %, před `o` `s` 29 % / `q` 27 %. První znak základu dává o písmenu 0,59 (A) a 0,76 (B) bitu; první znak řádku nad ním 0,10 (A) a 0,03 (B) nad zamíchané; poslední znak řádku nad ním nic
- svislé vyhýbání: stejné písmeno navíc ve dvou řádcích pod sebou A 8,2 % (zamíchané 15,2 %, 95 % 11,3–19,4), B 17,0 % (16,2 %) → jen v A. První znak slova, když ani jeden řádek písmeno nemá: A 6,2 % (18,9 %), B 8,5 % (16,9 %) → v obou. První znak základu celkem: A 16,3 % (17,3 %), B 12,2 % (13,2 %) → nic
- → vyhýbání se týká toho, co je na začátku řádku vidět (ať je to písmeno navíc, nebo holé slovo), ne slova pod písmenem. Písmeno samo se vybírá podle začátku slova, ke kterému se lepí.

## Paralelní místa (`scripts/parallels.py` → `docs/PARALELY.md`) — RemoteFox: „tahle struktura slov je tady a pak se opakuje tady, akorát se změnilo tohle“
- zarovnání okolí všech dvojic výskytů vzácných slov (2–12×), váha = vzácnost shodných slov
- míst s vahou ≥ 26: text 32, stránky se zamíchanými slovy 7; ≥ 28: 14 proti 1; ≥ 30: 7 proti 1; ≥ 20: 208 proti 128
- nejdelší doslovně shodný běh: 3 slova (4 místa: `okeol ockhey chol` f99r.48 = f104v.3; `daiin cthy schey` f3r.3 = f32r.13; …), 2 slova 57 míst; čtyři stejná slova za sebou se dvakrát nenajdou
- z prvních 220 míst je 209 na různých stránkách; oddíly: recepty–recepty 57, herbář–herbář 34, lázně–lázně 32, lázně–recepty 24
- kalibrace na textech zatím chybí (latinský herbář má formule o 7 slovech 13×) — doplnit `parallels` na korpus

## Popisky zodiaku jako čísla?
- prstence popisků v pořadí: v jednom prstenci se popisky opakují (`okaly` 3× a `okal` 2× na f72r2, `otaly` 2× na f73r, `oteody` a `ykey` 2× na f73v), žádný postup „o jedna“ → dny ani stupně to nejsou

## První pokus se sub-agenty na slepých vzorcích (doplněk)
- vzorek latiny v přeházené abecedě agent rozluštil sám jako prostou záměnu a četl (Platearius, „calidum est et siccum in secundo gradu“) — tedy: kdyby Voynich byla prostá záměna známého jazyka, agent ji přečte. Voynich ve stejném přestrojení nepřečetl.

## Noc 2. 10. — zadání RemoteFox: předpokládat normální jazyk, hledat transformaci proveditelnou z hlavy; statistika jen jako unittest; práce do 8:00, ráno update

## První slovo herbářové stránky jako jméno rostliny? (skeny)
- 128 herbářových stránek, první slovo: 79 jich je v celém textu jednou; všechna začínají na `p/t/k/f` (značka odstavce), základ bez prvního znaku se jinde vyskytuje u 73
- opakovaná první slova: `pchor` f19r, f21r, f52v; `kooiin` f2v, f29v; `podaiin` f54r, f55r; `tshor` f15r, f53v. Na skenech: `pchor` stojí nad třemi zcela různými rostlinami, `kooiin` nad leknínem (f2v) a nad jinou rostlinou (f29v), `podaiin` nad dvěma různými → opakované první slovo není jméno rostliny. Častá první slova (`tar` 41×, `tchedy` 34×, `tchy` 27×, `tor` 22×) jsou běžná slova textu.

## Akrostich: zpráva v prvních znacích řádků? (`scripts/acrostic.py`)
- sloupec prvních znaků řádků (řádky 2+ odstavce), pořadí = zisk z předchozího znaku nad zamíchanou stránku: A 0,169 (1 323 řádků, 7 znaků na 95 %, 2,89 bitu), B 0,077 (1 999 řádků)
- 297 textů, proud písmen zúžený na stejný počet tříd a stejnou délku: 5 % 0,053, medián 0,154, 95 % 0,305 (A); 0,073 / 0,182 / 0,328 (B). První písmena řádků obyčejného textu (každé 9. slovo): −0,058 / −0,001 / 0,061
- poslední znak řádku: A 0,003, B 0,015 (nic); první znak odstavce: A 0,026, B −0,069 (nic); druhý znak řádku: A 0,044, B 0,006
- rozlišení od zvyku: vzdálenost 2: A −0,052 (řádky 3+: −0,049), B 0,017–0,024; vzdálenost 3: A 0,030 / −0,034, B 0,058–0,060. Písmena textů (10 tříd): vzdálenost 2 5 % −0,021, medián 0,062; vzdálenost 3 medián 0,026. Simulace samotného zvyku „nezačni jako řádek nad tebou“: 0,037 na vzdálenosti 1, 0,001 na 2
- → A: silné pravidlo o jeden řádek (víc než pouhé vyhýbání: `o`→`q`, `q`→`ch`, `y`→`o/d`), ob řádek nic → ne proud písmen, akrostich v A padá. B: slabší na 1, nenulové na 2 a 3; malé, možná poloha řádku v odstavci — neuzavřeno.

## Tři lingvisté: pokus o gramatiku (`docs/gramatika/herbar_ruka1.md`, `lazne_ruka2.md`, `recepty_ruka3.md`)
- zadání: čtení očima, postoj „je to jazyk“, slovní druhy, tvary, šablony, 30+ rozebraných řádků, pravidla s protipříklady; tři kapitoly nezávisle
- všichni tři stejně: tvarosloví ano (slovo = pevné pořadí přihrádek plněných nezávisle; tabulky kmen × začátek × koncovka skoro nebo úplně plné; žádné nepravidelné slovo), skladba ne (slovosled nic nerozlišuje, žádná třída nemá vlastní koncovky, žádná stálá funkční slova, žádné formule herbáře/receptu)
- všichni tři: volbu koncovky neřídí sousedé, ale stránka; tvar závisí na místě v řádku písma (`p/f` v prvním řádku odstavce i uvnitř slov: `qotchody` ↔ `qopcheody`; `y-/d-/s-` na začátku řádku; `-m/-g` na konci); hranice slova nestálá (`daiin` / `d aiin`, `cheol kain` / `cheo lkain`); samostatná slovíčka = koncovky psané zvlášť (`otaram` / `otar am`)
- pravidla, která se nerozbila: před `q` nestojí řádková značka; `daiin/saiin` neotvírají odstavec; `l-` neotvírá odstavec; holé `aiin` neotvírá řádek; samostatné `s` jen před samohláskou; `dy` a `oly` neotvírají řádek; samostatné `am` jen na konci řádku — všechna jsou o poloze, žádné typu „po X má Y tvar Z“
- lázně: popisky jsou slova na `o-` a `d-`, skoro nikdy `ch-/sh-`; `qo-` se chová jako odlučitelná předpona „textového“ tvaru (popisky ji nemají); a-tvary (`qokain/qokal/qokar`) se pojí se slovem na `ch-`, e-tvary (`qokedy/qokeedy`) se řetězí samy (tendence)
- herbář: vracející se úseky mění právě koncovku, věž nebo začátek, kmen zůstává (f3r.19–20 ↔ f10r.5–6, f4r.1–2 ↔ f35v.21, f5r.3–4 ↔ f21r.1); některé řádky jsou „výpis paradigmatu“ (`yees ykchol oty ytor ytar ytchor ytaiin` f19v.13); `X s Y` jako nejlepší kandidát na spojku; `dain/daiin/daiiin` možná počítadlo
- recepty: jediná formule `y cheeo l` + slovo na `k/t` jako otvírák řádku (f106r.26, f106v.21, f113v.27, f115r.34); „jediná jazyková úniková cesta je verš“

## Přeskládaný text? (`scripts/grid_order.py`)
- zisk ze slova nad (řádek n, místo k) pro slovo na řádku n+1, místo k+posun (−3 až 3, od začátku i od konce řádku), celá slova i jádra, nad řádky zamíchané uvnitř: A i B všech 56 políček −0,010 až 0,008
- kontrola na 517 textech: psané po řádcích medián 0,000–0,003; psané po sloupcích (pokračování stojí pod slovem) posun 0: 5 % 0,068, medián 0,186, 95 % 0,459, ostatní posuny nula
- → text není psaný po sloupcích ani čtený svisle nebo šikmo mezi sousedními řádky. Spolu s `word_distance.py` (vzdálenosti 2–12 v řádku nula): návaznost není v žádném směru.

## Opakované fráze: unittest každé pevné šifry (`scripts/repeats.py`)
- pozic z 1000 uvnitř řady, která se v prvních 10 000 slovech vyskytne dvakrát (3 / 4 / 5 / 6 slov): A syrová EVA 13,6 / 0,0 / 0 / 0; B 35,9 / 0,8 / 0 / 0; ruka 1 (sloučené varianty) 38,0 / 0,5; ruka 2 99,7 / 5,6; ruka 3 34,7 / 0,0
- 517 textů: minimum 5,2 / 1,0 / 0 / 0; 5 % 64,8 / 13,8 / 3,0 / 0; medián 216 / 87 / 40 / 18
- řetězce znaků bez mezer (12 / 16 / 20 znaků): A 28,7 / 0 / 0; B 275,7 / 70,8 / 11,0; ruka 2 380,9 / 122,3 / 29,1; texty 5 % 72,9 / 19,0 / 5,3, medián 234,6 / 99,4 / 47,4
- texty pod šifrou se 2 nebo 4 náhodnými zápisy každého písmene: všechno 0 (medián 1,2 u tří slov)
- → pevný předpis (záměna písmen, slabik nebo slov, zkracování podle pravidla) by opakované řady slov zachoval; Voynich je má pod 5 % textů. Náhodné střídání zápisů písmen by naopak smazalo i opakování dlouhých řetězců znaků, která B má v rozsahu textů. Opakování je tedy hodně, ale ne v pořadí slov.

## Slovo jako číslo: počítají sousední slova? (`scripts/increments.py`)
- sousední slova v řádku, která se liší právě v jedné části: A začátek 52 (zamíchané řádky 43), jádro 402 (391), koncovka 158 (126); B 170 (148), 535 (446), 458 (423) → jen o málo víc než náhodou
- směr změny (podíl dvojic „dopředu“ při nejlepším jednom pořadí hodnot; náhodný směr): koncovka A 0,671 (0,611; 95 % 0,652), B 0,644 (0,575; 0,605); jádro 0,699 (0,695) a 0,686 (0,693); začátek A 0,769 (0,635; 52 dvojic), B 0,571 (0,568)
- kontrola: římské číslice počítající nahoru 0,97–0,98 (náhodný směr 0,57–0,61); 517 textů, hrubý řez, přebytek směru u posledních dvou písmen medián 0,124, 95 % 0,308; Voynich hrubý řez 0,034 (A), 0,069 (B)
- nejvíc jednosměrné přechody koncovek v B: `r`→`ain` 11:1, `eey`→`ain` 11:2, `ain`→`al` 8:1, `edy`→`ey` 13:4
- → řady sousedních slov nepočítají; slabý směr v koncovkách je menší než u běžných textů. Slovo jako číslo v počítané řadě (tabulka, pořadí) padá; slovo jako číslo bez pořadí (kód) tím vyloučené není, ale nic pro něj nemluví.

## Klíč, který se posouvá s každým slovem (`scripts/period_key.py`)
- poměr shody jednotek vzdálených o násobek periody ke shodě v celém úseku, periody 1–40, restart klíče na odstavci nebo na řádku; celá slova, jádra, koncovky, začátky
- restart na odstavci: všechno 0,85–1,06 kromě celých slov A na periodě 25 (1,21) a 39 (1,19) a B na 27 (1,11) — dlouhé periody s málo dvojicemi; periody 2–10 vždy kolem 1,00
- restart na řádku: A celá slova perioda 12: 1,96 a 11: 1,17, jádra 11: 1,44 — jen nejdelší řádky, málo dvojic, konec řádku; krátké periody 1,00
- kontrola: 517 textů jako proud písmen pod tabulkou s klíčem délky 7: na periodě 7 5 % 1,39, medián 1,70; jinde 1,00
- → žádný periodický klíč po slovech

## OPRAVA: rozklad syrové EVA na glyfy (2. 10., noc)
- `lines.GLYPHS` neznal `sh` jako jeden znak (starší skripty slučují `sh`→`ch` před rozkladem); noční skripty nad syrovou EVA (`line_initials`, `extra_letter`, `acrostic`, `bit_channel`, `increments`, `period_key`, `grid_order`, `parallels`, `repeats`, `crib_plants`, `substitution_solver`) četly `sh` jako `s`+`h`. Opraveno v `lines.py` (`c[ktpf]h|ch|sh|i+|.`), testy 3/3. `word_parts.ENDINGS` doplněno o syrový zápis `a`+`ii`+`n`.
- přepočteno: `line_initials` (řádky 2+ odstavce: stejný začátek pod sebou A 5,5 % proti 14,2 %, B 10,7 % proti 13,6 %; samostatné `s` 10–14 % začátků řádků proti 2 % uvnitř řádku, `sh` 3–7 % proti 9 %; přechody `o`→`o` 0,1, `q`→`q` 0,1 (A) a 0,3 (B), `o`→`q` 2,1, `q`→`ch` 2,9 a 3,5, `q`→`sh` 2,5 (B)), `extra_letter` (beze změny závěru: písmeno navíc u 54–57 % prvních slov řádků proti 30–38 % uvnitř; před `sh` `d` 44 % / `y` 29 %; před `t` `y` 93 %), `acrostic` (viz níže)
- nepřepočteno: `substitution_solver` (běžel; `sh` v něm vystupuje jako dvojice znaků), `grid_order`, `repeats`, `parallels` (na celých slovech se výsledek nemění)

## Akrostich — uzavření
- kontrola, která drží pořadí řádku v odstavci (znaky se míchají jen mezi řádky stejného pořadí): pořadí na vzdálenost 1 / 2 / 3: A 0,196 (sd kontroly 0,029) / −0,023 (0,036) / 0,055 (0,040); B 0,135 (0,027) / 0,024 (0,035) / −0,021 (0,044)
- → v A i v B jen vazba o jeden řádek; ob řádek nic. Proud písmen by měl vazbu i na vzdálenost 2 (medián 0,062). Akrostich padá v obou jazycích; zůstává svislé pravidlo „začátek řádku se řídí začátkem řádku nad ním“.

## Bit na slovo ve volných variantách? (`scripts/bit_channel.py`)
- kanály: první gallows `k`/`t`, první `ch`/`sh`, `ain`/`aiin`, `o`/`qo`, `e`/`ee` v koncovce; skupiny po 3–8 volbách; míra = entropie skupin při nejlepším zarovnání minus ostatní zarovnání
- souvislý proud: všechny kanály −0,001 až −0,06; mince se stejnou vahou a setrvačností až −0,04; 517 textů zapsaných pěti volbami na písmeno: u pětky 95 % −0,31, medián −0,46, u ostatních délek 0
- s restartem na stránce (stejný počet skupin u všech zarovnání) proti téže stránce zamíchané uvnitř: `k/t`, `ain/aiin`, `o/qo`, `e/ee` v rozsahu zamíchaných; `ch/sh` pod nimi u všech délek 3–7 naráz (A −0,08 až −0,29 proti −0,03 až −0,10) → začátek stránky volí `ch/sh` jinak než zbytek, ne kód
- → zpráva kódovaná pevným počtem voleb na písmeno v žádné volné variantě není

## Návrhy „nezávislých hlav“ (`docs/archiv/hypotezy_agenti/historik.md`, `typolog.md`, `koder.md`) a jejich testy (`scripts/line_key.py`)
- zadání třem agentům (historik šifer, typolog, kodér): mechanismy „normální jazyk → tento text“ proveditelné z hlavy, s příkladem a rozhodujícím testem
- shoda všech tří: žádná jazyková stavba ani pořadí zachovávající pevný zápis nedá nulovou návaznost; zbývá (1) klíč neperiodický po slovech, (2) řídká zpráva ve výplni, (3) zdroj bez pořadí (seznam hesel), (4) mezera neodděluje jednotky. Kodér: zpráva zachovávající pořadí se vejde nejvýš do ~1–1,5 bitu na slovo (~10–13 tisíc písmen v celém rukopise); plná rychlost jen pro neuspořádaný pytel hesel; statistika nerozliší pytel hesel od generátoru, rozhodne jen vnější kotva (páry téže rostliny, písařské opravy)
- **klíč po řádcích zapsaný prvním znakem řádku** (kotouč, Lull/Fontana): první znak řádku → slovo uvnitř řádku: A 1 102,8 mbit (první znaky zamíchané mezi řádky stránky 1 098,4, nejvýš 1 114,1), B 808,0 (811,9); kontrola (latina, 6 klíčů po řádcích) 2 584 proti 1 330. Zisk slova uvnitř jedné třídy řádků 0,002–0,009 (náhodné řádky −0,001–0,008); společné trojice ve třídě 3 a 19 (náhodné třídy 2,2 a 14,2) → padá
- **zpráva jen v označených slovech**: proudy slov s lavicí, s gallows, s lavicovou gallows, bez předpony, s `qo-`, bez koncovky, dlouhých: zisk z předchozího slova proudu −0,007 až 0,035 → padá
- **opakování v rukopise proti generátoru** (levný test historika): prvních 10 000 slov B: trojice 98,0 z 1000, čtveřice 4,8, řetězce 16 znaků 122,7; `gen_d` 26,7–51,8 / 0,8–2,4 / 28,5–33,6; slova zamíchaná v celém textu 28,9 / 0 / 27,7
- po rukách, proti míchání: jak psáno / řádky přeházené na stránce / slova zamíchaná v řádku / ve stránce: ruka 1 trojice 38,0 / 41,3 / 26,8 / 21,0; ruka 2 99,7 / 96,3 / 44,9 / 38,7; ruka 3 34,7 / 35,0 / 14,0 / 11,0; řetězce 16 znaků ruka 2 122,3 / 120,4 / 58,1 / 44,1
- které dvojice dělají přebytek (ruka 2, počet proti očekávání při zamíchaném řádku): rozpůlená slova `or ain` 39 (8,5), `s ain` 26 (4,0), `ar ain` 17 (5,2), `r ain` 12 (1,3); dvojice přes šev `chedy qokain` 47 (22,3), `ol chedy` 36 (13,4), `qokain chckhy` 23 (6,6), `qokal chedy` 26 (10,6). Trojic opakovaných ≥ 4×: ruka 2 osm (`ol chedy qokedy` 5, `chedy qokain chedy` 6, `ol s ain` 4 …), ruka 3 jedna
- → na pořadí slov v řádku záleží (opakovaných trojic je 2–2,5× víc než při náhodném pořadí téhož řádku), ale přebytek dělá šev a nestálá mezera, ne ustálené obraty. `gen_d` to podceňuje: nepíše rozpůlená slova. OPRAVA formulace „nulová návaznost“: návaznost je, jen celá ve švu.

## Útok přes jména rostlin (`scripts/crib_plants.py`, `data/plants/identifications.tsv`, `docs/reserse/plant_identifications.md`)
- identifikace od agenta s webem: 124 stránek, 324 řádků; shoda botaniků silná 13, střední 24 stránek (f9v Viola 6 zdrojů, f2r Centaurea 5, f2v leknín 4, f17v Dioscorea 4, f21r Polygonum 4, f6v Ricinus, f16r Cannabis, f18r Calendula, f35v dub s břečťanem …); středověká jména z paměti agenta, neověřená proti edicím
- hledá se libovolná funkce glyf → písmeno tak, aby na co nejvíc stránkách některé slovo stránky (i popisek; první slova řádků i bez prvního znaku) vyšlo jako jméno rostliny stejné délky; 7 jazyků, každý i jako souhlásková kostra; kontrola: rostliny rozdané stránkám náhodně, 30×
- skóre / plných shod (kontrola průměr; podíl kontrol stejně dobrých nebo lepších): latina 7,79 / 4 (8,82; 0,90), italština 8,70 / 5 (8,19; 0,17), němčina 5,07 / 2 (5,03; 0,37), franc.-okc.-katal. 7,17 / 5 (6,99; 0,30), řečtina 3,61 / 1 (4,21; 0,93), arabština 5,63 / 4 (5,14; 0,07), hebrejština 2,95 / 2 (3,09; 0,60), všechny 11,18 / 5 (11,71; 0,77); kostry 0,27–0,97
- → žádný klíč nečte slova stránky jako jméno nakreslené rostliny líp než u náhodně přiřazených rostlin

## Testy navržené typologem a kodérem (`scripts/paragraph_step.py`, `scripts/agent_tests.py`)
- **hranice odstavce** (společné typy slov mezi dvěma bloky 12 slov: uvnitř odstavce / přes hranici / poměr): Voynich A celá slova 1,52 / 1,10 / 1,39, jádra 1,10; B 1,22 a 1,06; `gen_d` (B) 1,16 a 1,07; zamíchané 0,97–1,04. 71 textů s odstavci: minimum 0,77, 5 % 0,96, medián 1,14, 95 % 1,97 (Dioscorides 1,10, Trotula 1,15, Platearius 1,35; irský herbář 0,89, Crescenzi 0,99). → metoda nerozlišuje: skutečné sbírky hesel mají skok malý nebo žádný (hesla začínají stejnou formulí) a generátor má stejný jako Voynich B
- **vzdálenosti do 300 slov** (zisk ze slova o `gap` zpět nad zamíchanou stránku): A vzdálenosti 3–70 průměr 0,0000, sd 0,0018, nejvýš 0,004; B vzdálenosti 3–300 průměr 0,0003, sd 0,0012, nejvýš 0,004. Kontrola: latina rozdaná do 17 sloupců a psaná po sloupcích: hrot 0,273 na vzdálenosti 20 → pořadí není rozbité pevným pravidlem ani na dálku
- **délka běhu ve volném tvaru** (zisk z předchozí délky běhu nad běhy zamíchané ve stránce): všech 18 kanálů a polarit −0,040 až 0,027; kontrola (latinská písmena jako délky běhů) 0,434 → padá
- **mezery srovnané podle okolních znaků** (většina mezer se stejnými dvěma znaky vlevo a vpravo): změní se 3,4 % (A) a 2,8 % (B) mezer; zisk slova nad zamíchaný řádek A 0,015 → 0,017, B 0,021 → 0,032; opakované trojice z 1000: A 13,6 → 17,3 (zamíchaný řádek 5,1 → 10,9), B 35,9 → 64,2 (15,4 → 23,8); čtveřice B 0,8 → 3,6; různých slov A 3 180 → 3 016, B 4 771 → 4 456 → nestálá mezera část opakování schovává; dotaženo v `order_beyond_seam.py`

## Drží si vzácné jádro svou koncovku? (`scripts/ending_fidelity.py`, návrh kodéra)
- jádra se 2–6 výskyty a aspoň 3 znaky, dvojice výskytů v různých blocích po 1100 slovech; podíl dvojic se stejnou koncovkou, v násobcích náhody: ruka 1 2,58, ruka 2 3,35, ruka 3 3,14, B 3,36; častá jádra (20+) 1,94–3,04; koncovky rozdané znovu uvnitř 300 slov 1,10
- `gen_d` 5,06–5,74 (vzácná), 2,58–2,65 (častá) — generátor losuje celá slova, drží koncovku víc než rukopis
- 297 textů, hrubý řez (kmen = slovo bez posledních dvou písmen): 5 % 6,91, medián 15,30, 95 % 30,4; častá 5 % 4,19, medián 11,25
- začátek slova (předpona při daném jádru a koncovce): 1,31–1,54; texty (první písmeno) 5 % 2,65, medián 12,33
- → vzácné jádro si koncovku drží 3× nad náhodu, v jazycích nejméně 7×; začátek si nedrží skoro vůbec. Koncovka a začátek patří z větší části místu (stránce, švu), ne slovu. Pozor: řezy nejsou stejné (Voynich předpona/jádro/koncovka, texty první písmeno / poslední dvě).

## Kolik pořadí je nad rámec švu (`scripts/order_beyond_seam.py`, `scripts/core_order.py`)
- kontrola, která šev zachová přesně: slova se na stránce prohazují jen mezi místy se stejným prvním i posledním znakem
- opakované trojice z 1000 (jak psáno / šev zachován / řádek zamíchán) a zisk slova (jak psáno / šev zachován), prvních 10 000 slov:
  - ruka 1: syrová EVA 13,9 / 9,5 / 7,2, zisk 0,013 / 0,004; + mezery 18,8 / 17,3 / 11,6; + volné varianty 54,1 / 40,1 / 32,0, 0,024 / 0,011; + bez krajních slov řádku 65,4 / 51,1 / 44,7, 0,026 / 0,005
  - ruka 2: 36,9 / 18,8 / 14,0, 0,024 / 0,012; 66,0 / 37,6 / 24,2, 0,041 / 0,019; 185,5 / 158,5 / 116,1, 0,075 / 0,036; 227,2 / 186,4 / 162,3, 0,085 / 0,043
  - ruka 3: 12,2 / 5,5 / 3,0, 0,012 / 0,003; 13,0 / 6,2 / 3,6; 67,6 / 48,1 / 32,4, 0,028 / 0,010; 103,1 / 68,1 / 58,0, 0,030 / 0,007
  - 517 textů: minimum 43,9 / 6,2 / 0,1, zisk 0,039 / 0,007; 5 % 100,4 / 30,5 / 2,3, 0,096 / 0,030; medián 246,1 / 115,2 / 20,4, 0,214 / 0,096
- poměr „jak psáno / šev zachován“: Voynich po normalizacích 1,22–1,51; texty minimum 1,11, 5 % 1,41, medián 2,01. Zisk nad šev: 0,021 / 0,042 / 0,023; texty minimum 0,031, 5 % 0,053, medián 0,111
- → normalizace zvednou opakování do rozsahu textů v absolutním počtu (ruka 2: 227, medián textů 246), ale stejně zvednou i kontroly; pořadí slov nad rámec švu zůstává na dolním okraji textů nebo pod ním
- jádro → jádro dalšího slova u dvojic, kde první slovo má koncovku a druhé předponu (šev se jader nedotýká): ruka 1 0,005 (vzdálenost 1) / 0,023 (2), ruka 2 0,041 / 0,028, ruka 3 0,040 / 0,017; 517 textů vzdálenost 1: 5 % 0,023, medián 0,106; vzdálenost 2: 5 % 0,004, medián 0,035
- co to dělá: úhlopříčka. Stejné jádro v obou slovech: ruka 2 20,3 % (nezávisle 18,2 %) na vzdálenost 1, 23,0 % (20,4 %) na 2, 21,5 % (18,6 %) na 3; `kch`→`kch` 2,3–3,2×, `pch`→`pch` 4–5×, `lk`→`lk` 2,2×, `lch`→`lch` 1,9×; mimo úhlopříčku 0,6–1,4 bez vzoru → ozvěna stejného jádra v blízkých slovech (do 3–4 slov), ne slovosled; `pch` navíc sazba prvního řádku odstavce

## Slovo není nejmenší jednotka: slepená slova
- slova s jediným výskytem, která jdou rozříznout na dvě slova s 5+ výskyty: A 33,5 % (2 216 slov), B 41,2 % (3 250); tatáž písmena zamíchaná 4,9 % a 4,1 %; jednorázová slova se 7+ znaky 23,7 % a 38,1 %
- běžná slova (5+ výskytů) s 5+ znaky, která jdou rozříznout na dvě běžná slova: A 80,0 %, B 78,6 %
- 337 textů (23 000 slov): jednorázová slova 5 % 1,1 %, medián 5,7 %, 95 % 16,8 %; běžná slova 5+ písmen 5 % 2,4 %, medián 12,4 %, 95 % 37,4 %
- běžné slovo + jeden znak na kraji (a nejde rozříznout na dvě slova): 5,9–6,5 % jednorázových (texty medián 3,7 %)
- → kusy slova (začátek s jádrem, koncovka) se vyskytují i jako samostatná slova; dlouhá jednorázová slova jsou z velké části dvě slova bez mezery. Sedí s P4 (nestálá mezera) a E11 (mezera daná okolím).

## Návod pro písaře: postup bez obsahu z výslovných pravidel a malých tabulek (`scripts/gen_e.py` → `docs/vystupy/navod_pisare.md`)
- proti `gen_d` (tvary slov z natrénovaného modelu znaků) jsou tu jen pravidla a tabulky o desítkách položek, spočítané na B: zásoba 60 jader; koncovka podle jádra; první znak podle posledního znaku předchozího slova; začátek (`qo`, `o`, `d`, `y`, `s`, nic) podle předchozího posledního znaku a prvního znaku jádra, zvlášť pro začátek řádku; koncovky posledního slova řádku; gallows před prvním slovem odstavce a `p` místo `k` v prvním řádku
- volby písaře: návrat slova z posledních 12 slov odstavce (17 %), ozvěna jádra z posledních tří slov (10 %), improvizace jádra vložením jednoho znaku (8 %), vynechání mezery (3,5 %), obliba koncovek a začátků jader přelosovaná po 1100 slovech (síla 0,5), odmítnutí stejného prvního znaku jako na řádku nad (35 %)
- síto: 19 / 19 / 19 z 21 na třech semínkách po opravě začátku odstavce (před ní 20 / 19 / 21; mřížka nastavení 18–21); padá vždy něco na hraně (jednorázová slova 0,57, počasí koncovek 221, rozptyl délky 1,77, ABA 4,1)
- noční testy, které síto nevidí (rukopis B / návod): věrnost koncovky u vzácného jádra 3,43 / 2,5–3,2; stejný první znak pod sebou 0,11 / 0,10–0,11; stejné jádro u sousedů 0,19 (nezávisle 0,16) / 0,21–0,23 (0,13–0,15); jednorázová slova složená ze dvou běžných 0,50 / 0,53–0,59; opakované trojice 98 (zamíchaný řádek 43) / 31–47 (15–31)
- → chybí mu polovina opakování uvnitř řádku; jinak sedí. Laděno ve třech kolech proti týmž 21 faktům (mřížka 12 + 24 + 12 nastavení) — přeučení nelze vyloučit; noční testy při ladění použity nebyly, jen čteny
- viditelné vady ukázky: hrubé slepence (`lamchchedar`), málo vzácných jader se strukturou (`checkhedy`, `ykeckhey` v rukopise)

## Lamač prosté záměny proti celému korpusu (`scripts/substitution_solver.py`, `data/substitution_solver.tsv`, `data/substitution/`) — RemoteFox: „mapovat na naši abecedu a střídat písmena, dokud to nezačne znít jako jazyk“
- pro každý z 463 textů (≥ 14 000 slov): model trojic písmen z první poloviny; horolezecký lamač hledá vzájemně jednoznačné přiřazení znak → písmeno (4 starty × 3 500 kroků) pro 6 000 slov šifrového textu
- kontrola: druhá polovina téhož textu pod náhodnou záměnou: rozlomeno 463 ze 463, obnoveno 100 % písmen (5 % i medián); skóre po rozlomení = skóre otevřeného textu (5 % 2,33, medián 2,65, 95 % 3,12 bitu na znak)
- cizí jazyk (latinský herbář, pro latinu italský text) zašifrovaný a lámaný týmž modelem: 5 % 4,09, medián 5,17, 95 % 5,85
- Voynich B: 5 % 4,05, medián 4,48, 95 % 5,12; Voynich A: 4,00 / 4,41 / 5,01. Lepší než cizí jazyk u 400 textů, na úrovni vlastního textu u žádného
- nejblíž (otevřený text / Voynich B / A): hebrejština Raši 3,23 / 3,88 / 3,77; perština Nizámí Arúzí 3,15 / 3,84 / 3,97; Bachja ben Ašer 3,18 / 3,89; židovská arabština Kuzari 3,24 / 4,01 / 3,87; arabština Damírí 3,12 / 3,92 / 3,86; furlanština 3,57 / 4,22 / 3,89 (tam je ale i cizí latina 4,00)
- → prostá záměna jakéhokoli jazyka korpusu vyloučena přímým lámáním; nejmenší mezera 0,65 bitu na znak (zápisy bez samohlásek). Pozn.: běh měl `sh` jako dvojici znaků (oprava rozkladu přišla během běhu).
- vzorky pro slepé čtení agenty: `data/substitution_read/` (pro 6 jazyků tři vzorky: rozlomený Voynich B, rozlomený cizí text, skutečný text s 8 % chybných písmen; klíč `data/substitution_read_key.txt`)

## Slepé čtení výstupů lamače šesti agenty (`data/substitution_read/`) — RemoteFox: „házet to subagentům, jestli to už náhodou nezní jako jazyk“
- šest jazyků (hebrejština Raši, arabština Damírí, perština Nizámí Arúzí, latina Platearius, italština Anonimo Romano, střední horní němčina Admontská řehole); každý čtenář tři vzorky po 400 slovech naslepo: skutečný text s 8 % chybných písmen, cizí text (latina, u latiny italština) zašifrovaný a rozlomený modelem čtenářova jazyka, Voynich B rozlomený týmž modelem
- skutečný text: 6 ze 6 čte souvislé věty, jistota 97–99 %, určili i dílo a místo
- cizí text: latinský model rozlomil italštinu do čisté italštiny a italský model latinu do čisté latiny (lamač najde příbuzný jazyk i se špatným modelem); u hebrejštiny, arabštiny, perštiny a němčiny čtenáři nezávisle: „vypadá jako skutečný ohebný jazyk pod špatným přiřazením písmen“ (opakující se dlouhé kmeny s různými konci, krátká funkční slova, rámec seznamu; německý čtenář poznal `aut … aut`, `qui`, `dixit`, `-que`)
- Voynich: 6 ze 6 „ne“, jistota 97–99 %; shodný popis: malá sada kmenů s točícími se konci, okamžité opakování slova, žádná funkční slova, žádná dvě sousední slova netvoří frázi, „šablona z přihrádek, ne gramatika“, „entropie moc nízká na přirozenou prózu“
- → čtenáři rozliší jazyk pod špatným klíčem od Voynichu i tam, kde jazyk nepřečtou; Voynich jako zašifrovaný jazyk nevypadá

## Hledání skrytých tříd slov (`scripts/hidden_class.py`, návrh kodéra) — NEROZHODNÉ
- výměnný algoritmus hledá rozdělení typů slov (300 nejčastějších zvlášť, zbytek podle konce) do 12 tříd, které maximalizuje vazbu ob jedno slovo na sudých řádcích; měřeno na lichých, nad zamíchaný řádek; v tisícinách bitu: celkem = stejná třída + různé třídy
- Voynich ruka 1 −4,0 = 5,7 − 9,7; ruka 2 5,6 = 22,7 − 17,2; ruka 3 −0,4 = −2,1 + 1,7
- návod bez obsahu (`gen_e`): 1,0 = 8,6 − 7,6; 3,7 = 9,1 − 5,5
- **kontrola: latina zasazená do návodu (první písmeno slova → jádro) v každém slově: −1,3 a 0,6; ve 30 % slov 1,8 a 3,1; v 10 % −2,5 a 4,9 → zasazenou zprávu metoda nenajde**
- 517 textů: minimum −4,6, 5 % 0,7, medián 15,3 (= −0,9 + 16,9)
- → metoda nemá sílu ani na skutečných textech (5 % textů pod 1 mbit) a zasazenou zprávu nevidí; nic nevylučuje. Kvalitativně: u Voynichu je vazba ob jedno jen ozvěna (stejná třída), u textů mezi různými třídami. Strop kodéra „po sdruženém testu 0,35 bitu na slovo“ tím potvrzen NENÍ; zpráva typu „první písmeno slova v jádru“ je statisticky neviditelná i při plné hustotě.

## Slepé srovnání rukopis × návod (`data/turing/`, klíč `data/turing_key.txt`)
- tři čtenáři, každý dvojice souborů (14 odstavců B: skutečný text / `gen_e` ve stejných řádcích), naslepo; mají určit rukopis a říct podle čeho
- první verze návodu: 3 ze 3 správně, jistota 75 %, 70 %, 65 % („dobrá imitace“, „slabý úsudek, obojí je dobré“)
- čím se návod prozradil: totéž slovo 4–8× v řádku (`cheey` 8×; rukopis nejvýš `ykain` 4× jednou); řádky z jedné rodiny slov; `-m` uprostřed řádku; zdvojené znaky z improvizace (`qokky`, `lkkl`); slepence ze dvou celých slov (`chedyqokal`); stejné první slovo odstavce 3×; slabé `y-/d-/s-` na začátku řádku; `p` rozházené mimo první řádek odstavce; text všude stejný (rukopis se posouvá)
- co v rukopise označili za těžko vyrobitelné pravidlem: dělené `s ain / los ain / odos ain` držené přes 18 řádků a pak pryč; shluky pravopisu (`saim … daim … daim`; řádek, kde je místo `-ain` všude `-an`); `g` a `x` jen na konci řádku (`chalg`, `kar amd`, `lal gm`); váhavé dělení `cheeo l keey`; slovo zlomené přes konec řádku (`… chk qop` / `pchedar`); první čtenář sám: „shluky umí i opisování s obměnou“
- návod po opravách (druhá verze): totéž slovo nejvýš dvakrát za sebou a zřídka víc než dvakrát v řádku; `-am` jen na konci řádku (90 %), občas `-g`; jádra s `p` mimo první řádek odstavce odmítána (80 %); improvizovaný znak jen z `e o d ch l k` a nesmí zdvojit souseda; jedna obliba zapomenuta a přelosována každých 120 slov; lepení 2,5 %, improvizace 12 %
- síto druhé verze: 21 / 19 / 19 z 21 (padá podíl jednorázových slov 0,56–0,57 a shlukování 1,23–1,25); noční testy: věrnost koncovky 3,4–3,7 (B 3,43), stejný začátek pod sebou 0,10–0,11 (0,11), stejné jádro u sousedů 0,19–0,22 / 0,13–0,16 (0,19 / 0,16), slepence 0,51–0,58 (0,50), opakované trojice 28–43 / 16–25 (98 / 43)
- druhé kolo čtenářů (páry 4–6) běží

## `p` a `f` nestojí před `e` (z druhého kola slepého srovnání)
- co následuje po gallows: `k` (9 191): `e` 39 %, `a` 31 %, `ch` 11 %, `y` 8 %, `o` 7 %; `t` (5 138): `a` 28 %, `e` 28 %, `ch` 18 %, `o` 12 %; `p` (1 293): `ch` 54 %, `o` 17 %, `a` 12 %, `sh` 6 %, `y` 5 %, `e` pod 1 %; `f` (353): `ch` 49 %, `a` 17 %, `o` 15 %
- → `p/f` nejsou obecná náhrada `k/t`; v prvním řádku odstavce nahrazují gallows jen před `ch` (a v lavicové gallows). Návod (`gen_e`) opraven: `kch` → `pch`, `ckh` → `cph`.
- druhé kolo čtenářů (verze návodu s chybným `p` před `e`): 3 ze 3 správně, jistota 88 %, 88 %, 70 %; hlavní důvod `qopeedy`, `peedy`; dál utržené začátky jako slova (`do`, `qo`), slepence, málo `-am` na konci řádku, slabé `y-/d-` na začátku řádku
- v rukopise označili jako „vypadá záměrně“: sloupec prvních slov sedmi řádků `ychedy / dar chedy / sokeedy / dchedy / ychedy / dchedy / schedy` (totéž slovo, střídá se písmeno navíc); stupňované řady `qopdain opdain opdairody opdaildo`; trhání vždy na švu `o|l` (`okeeo l keeo`, `cheeo lchey`); `qokol qokol qokol dain` jako konec odstavce; nepravidelnosti typu přepsání (`qoqokeey`, `qokddyar`)
- třetí verze návodu: síto 20 / 20 / 20 z 21 (jednorázová slova 0,54–0,55); třetí kolo čtenářů běží

## Třetí kolo slepého srovnání a konec ladění návodu
- třetí verze návodu (`p` jen před `ch`, řádková tabulka koncovek, méně lepení), páry 7–9: dva čtenáři správně (75 %, 70 %), **třetí označil za rukopis text návodu (75 %)**
- čím se návod prozradil u prvních dvou: useknuté konce řádků (`olchedy qok` — řádková tabulka koncovek obsahovala i „žádnou“), ozvěna ob jedno (`chdol oldy chdol`), žádné samostatné `dain/ol/dar` v úseku (obliba archu vypnula celou rodinu slov bez jádra), `e` vložené na začátek jádra (`qekain`), slepence
- třetí čtenář uvedl jako „záměrné“ v textu návodu: trojici slov zopakovanou na dalším řádku s posunem (`pcheol chol chedy lcheeey …` / `chol chedy lcheeey daral …`), dvě souběžné poloviny řádku (`sosol … dosol`), `sokeoal … dokeoal` → to, co čtenáři v rukopise připadá záměrné, vyrábí i pravidlo „vrať se ke slovu z posledních dvanácti“
- souhrn tří kol: 8 z 9 správně, jistota 75 / 70 / 65, 88 / 88 / 70, 75 / 70; jednou omyl (75 %)
- čtvrtá verze (poslední, dál neladím): řádková tabulka bez prázdné koncovky, improvizace nevkládá na začátek jádra, slova bez jádra vyjmuta z obliby archu; síto 19 / 20 / 20 z 21 (jednorázová slova 0,52–0,54; jednou shlukování 1,20); noční testy: věrnost koncovky 3,2–4,1, stejný začátek pod sebou 0,09–0,11, stejné jádro u sousedů 0,21–0,26 / 0,15–0,19, slepence 0,43–0,46, opakované trojice 24–28 / 11–16
- co návod pořád neumí (podle čtenářů i testů): dlouhá jedinečná slova na začátku odstavců (`dorkcheky`, `pchodalos`), vzácné znaky a zkomoleniny, pomalý posun slovníku po odstavcích v plné síle, polovina opakování uvnitř řádku, podíl jednorázových slov (0,53 proti 0,66)
- laděno celkem v pěti kolech proti 21 faktům a ve třech kolech proti čtenářům — přeučení na B možné; na A, na rukách zvlášť a na neladěných mírách neověřeno

## Písařské opravy v přepisu (kotva navržená kodérem)
- ZL značí `<!corr?>` u 20 míst na 38 tisíc slov (a jednou `<!erased?>`): `lchiody` f1v.7, `otey` f16r.2, `chol{oh}aiin` f27r.6, `tolchdaiin` f39r.12, `qo'd` f50v.8, `okaos` f79r.21, `daldy` f85r1.13, `pdaiiiy` f86v6.20, `qokeodaiin` f88v.20, `sheshe` f102v2.31, `kaich` f107v.44, `cheam` f108r.43, `ykair` f112r.1 … většinou neobvyklý nebo zkomolený znak
- → asi jedna možná oprava na 11 stran; bez srovnání s jinými rukopisy a bez prohlídky skenů to nerozhoduje (kdo píše výplň, nemá co opravovat — ale i čistopis má oprav málo)

## Návod s tabulkami spočítanými na A
- `gen_e` na odstavcích A, nastavení z B: 13 z 21 faktů do 20 % od hodnoty A; nejdál: různých slov na 9000 0,163–0,168 (A 0,241), jednorázová slova 0,53 (A 0,68), poslední znak proti slovu 2,25–2,66 (A 1,28), vazba přes hranici slova 0,10 (A 0,14)
- noční testy (A / návod): opakované trojice 36 (zamíchaný řádek 26) / 15–23 (11–20); věrnost koncovky 2,59 / 1,9–3,0; stejný začátek pod sebou 0,06 / 0,11; stejné jádro u sousedů 0,09 (nezávisle 0,06) / 0,16–0,21 (0,08–0,10); slepence 0,43 / 0,39–0,45
- → A má bohatší slovník, méně ozvěny a silnější svislé vyhýbání, než dává nastavení laděné na B; „tentýž postup s jiným nastavením“ nepotvrzeno ani nevyvráceno (neladěno na A)

## První slovo odstavce: nadpis, nebo ozdoba?
- podíl slov s jediným výskytem v celém textu / průměrná délka: první slovo odstavce herbář 44 % / 5,2, recepty 52 % / 5,8, lázně 45 % / 5,6, farmacie 45 % / 5,5; druhé slovo odstavce 15–23 % / 4,2–4,9; ostatní slova prvního řádku 14–23 %; první slovo jiných řádků 11–20 %; ostatní slova 7–12 %
- první slovo odstavce bez prvního znaku: jinde se vyskytuje 71 % (herbář), 71 % (recepty), 78 % (lázně), 61 % (farmacie); 5+ výskytů 50–60 %; různých prvních slov 212 z 247, 245 z 292, 78 z 86, 43 ze 44
- → jedinečnost dělá přilepená gallows; pod ní je běžné slovo. „Nikdy jinde“ po odříznutí (22–39 %) je na úrovni jednorázových slov prvního řádku. První slovo odstavce není nadpis ani jméno (potvrzuje E9, I16).

## Běžící klíč s restartem na odstavci nebo stránce (`scripts/running_key.py`, návrh historika)
- kolik říká pořadové místo (1–60) o slově, nad jednotku zamíchanou uvnitř (mbit; v závorce sd zamíchání): A jádro od začátku odstavce 15,3 (5,2), od začátku stránky 32,5 (5,3); první znak a koncovka 35,8 (7,6) a 56,9 (8,1); B jádro 13,2 (3,6) a 44,1 (6,1); první znak a koncovka 52,5 (5,8) a 30,8 (9,7)
- kontrola: latinská písmena pod běžícím klíčem délky 60 s restartem: 501,7 (1,3)
- → žádný klíč, který by na stejném místě od začátku odstavce nebo stránky dával totéž; zbytek 0,01–0,06 bitu je sazba (začátky a konce řádků na podobných místech, první řádek s `p`)

## Testy k nočním modulům (`tests/test_night.py`) a kontrola lamače z náhodného startu
- nové testy: rozklad `sh`, `ii`, `cth` na glyfy; řez slova v syrové EVA; počítání pozic v opakovaných řadách; lamač obnoví ≥ 95 % písmen latinského textu z náhodného startu; návod bez obsahu projde ≥ 18 z 21 faktů. Celkem 8/8.
- při psaní testu lamač selhal na umělém příkladu (30 slov opakovaných 40×, 600 slov šifry): 0 % → ověřeno na skutečných textech z náhodného startu (pořadí znaků zamíchané, takže první pokus nezačíná od pořadí četností): latina Platearius, hebrejština Raši, němčina Admont: 100 % při 4 i 12 startech, skóre = otevřený text (2,75 / 3,23 / 2,71). Noční kontrola „463 ze 463“ tedy nestála na snadném startu.

## RECENZE noční práce nezávislým agentem a opravy (2. 10., kolem 3:40)
Zadání: hledat chyby v kódu, špatné kontroly a tvrzení silnější než čísla. Nálezy, které mění závěr:
1. **Lamač vylučuje jen přísnou záměnu 1:1 se slovními mezerami.** Platearius: prostá záměna rozlomena na 2,75 (= otevřený text); dva znaky pro 5 nejčastějších písmen 80:20 → 3,94; 50:50 → 5,16; tři ligatury → 3,43; vlastní tvar posledního písmene → 5,94; mezery mimo hranice slov → 4,58; dvě písmena jako dvojice znaků → 5,32. Voynich 3,88–5,1. Laťka „vlastní text“ byla druhá půlka téže knihy; jiná kniha téhož jazyka: latina 2,8–3,2, hebrejština 3,0–3,45, arabština 3,4–3,7 → mezera 0,2–0,5, ne 0,65. V TSV nejnižší obnova 96,5 %, lepší než cizí jazyk 399 textů.
2. **Opakované řady:** kontrola `repeats.homophones` (2/4 rovnoměrně náhodné zápisy každého písmene) je slaměný panák; dva zápisy jen samohlásek 80:20 dají trojice 12–149, čtveřice 3–44, 16 znaků 12–63 z 1000 (Voynich B 35,9 / 0,8 / 59,2). Ruka 2 po `respace` + `merge`: čtveřice 29,6, pětice 3,7, šestice 1,2 (texty 5 %: 13,8 / 3,0 / 0). Moje dopočítání s kontrolou zachovávající šev: ruka 2 trojice / čtveřice / pětice / šestice 185,5 / 29,3 / 3,7 / 1,2 (šev zachován 152,7 / 17,3 / 0,7 / 0,0; zamíchaný řádek 118,3 / 7,8 / 0,3 / 0,0); ruka 1 54,1 / 1,3 / 0 / 0 (37,1 / 1,9); ruka 3 67,6 / 0,8 / 0 / 0 (47,8 / 1,0). V celé ruce 2 po normalizaci: 1 opakovaná šestice (`ol chedy qokain ol chey qokain` f75v.46, f80v.31), 4 pětice, 38 čtveřic, všechny z nejčastějších slov (`chedy`, `qokain`, `ol`, `qokedy`, `chey`, `qokal`).
3. **`gen_e` je z větší části kruh:** slova B zamíchaná v celém textu 13/21, v arších 15/21, `gen_e` se všemi volbami na nule 15/21, `BEST` 19/21. „Noční testy, které neviděl“: čtyři z pěti jsou přímo mechanismy návodu.
4. **Akrostich v A vyloučen není:** 70 textů, stejná délka a třídy: A vzdálenost 1 0,171 (49. percentil písmen), vzdálenost 2 0,000 (10 % textů stejně nebo níž); B vzdálenost 1 0,074 (1. percentil), vzdálenost 2 0,032 (11 %). B padá vzdáleností 1; A je s proudem písmen slučitelné. Zvyk „nezačni jako nad tebou“ dá 0,037, pozorováno 0,17.
5. **Věrnost koncovky:** poměr má strop 1/náhoda. Hrubý řez na Voynichu: koncovka 2,3–3,3, začátek 2,7–3,7 (texty 5 % 2,65) → „začátek si nedrží“ byl artefakt řezu se 7 hodnotami. Jako podíl stropu (shoda − náhoda)/(1 − náhoda): koncovka Voynich 0,31–0,36, Raši 0,45, latina a italština 0,73–0,79.
6. **Bitový kanál** nemá sílu při jediném skluzu: kontrola bez skluzu −0,33 až −0,54; jeden vypadlý bit na 100 → −0,015 až −0,049 (rozsah Voynichu). Skript sám zahazuje slova s `?`.
7. **`part_attention.gain` na slovech vrací 15–20 % skutečné vazby** (prior ≈ 900–1200 pseudo-počtů): zasazená vazba 0,054 → 0,008; 0,18 → 0,030; 0,42 → 0,070. `grid_order` tedy nevylučuje svislou vazbu do asi 0,05 bitu; šev „0,02–0,05“ je ve skutečnosti asi 0,15–0,3. Srovnání s texty stejnou mírou platí. `ending_channel.gain` je v pořádku (0,05 by viděl).
8. Rozpor v prvním znění updatu: „každý převod padl“ × „zpráva první písmeno → jádro je neviditelná“.
9. **Jména rostlin:** zasazené jméno na 8 stranách z 36 test nepozná (9,95 proti kontrole 9,17), na 19 ano (20,1 proti 8,7).
10. **Sloupce písmen na okraji:** `line_initials` bere jen loci P; okrajové sloupce jsou loci L (ty jsem vypsala zvlášť) a opakují se periodicky → číslování v cyklu vyloučené není.
Slabší: označená slova bez pozitivní kontroly (malé proudy bez síly); profil „od konce řádku“ v `grid_order` nic netestuje; „trojic 2–2,5× víc“ neplatí pro ruku 1 (1,4×); `fresh` 0,12 je jednou z osmi; `gen_e` po 60 neúspěšných pokusech tiše přijme odmítnutého kandidáta.
→ ranní update přepsán (druhá verze), FAKTA, KARTA, VLASTNOSTI opraveny.

## Akrostich: paměť sloupce za jeden řádek a opakování (`scripts/acrostic_order2.py`) — po recenzi
- sloupec prvních znaků řádků 2+ odstavce (A 1 271 řádků, B 1 671) proti (a) 200 simulacím čistého zvyku o jeden řádek s přechodovou tabulkou sloupce, (b) písmenům 297 textů zúženým na stejné třídy, četnosti a délky odstavců
- zisk ze znaku o dva řádky výš při známém řádku nad: A −0,104 (zvyk medián −0,126, 95 % −0,073; písmena 5 % −0,156, medián −0,047) → nerozlišuje, při téhle délce záporné i u písmen
- pozic z 1000 v opakované trojici: A 969,6 (zvyk medián 978,3; písmena 5 % 978,3, medián 988,5; podíl proudů písmen s hodnotou nejvýš takovou 0,01); B 970,3 (0,00)
- v opakované čtveřici: A 784,8 (zvyk 796,3; písmena 5 % 778,1, medián 853,9; podíl 0,06); B 780,1 (0,01)
- podíl simulací zvyku s hodnotou aspoň takovou: 0,28 / 0,96 / 0,71 (A), 0,23 / 0,87 / 0,62 (B) → sloupec je se zvykem o jeden řádek slučitelný ve všech třech mírách
- → akrostich v A: nepravděpodobný (opakuje trojice a čtveřice míň než 99 % a 94 % proudů písmen), v B padá; zvyk o jeden řádek stačí

## Věrnost koncovky a začátku jedním řezem (`scripts/ending_fidelity.py`, druhá část) — po recenzi
- řez první znak / prostředek / poslední dva znaky pro Voynich i texty; míra = (shoda − náhoda) / (1 − náhoda), tedy podíl dosažitelné shody nad náhodu; vzácné kmeny 2–6 výskytů | časté 20+
- koncovka: Voynich ruka 1 0,28 | 0,18, ruka 2 0,35 | 0,47, ruka 3 0,34 | 0,38; 297 textů 5 % 0,48 | 0,44, medián 0,70 | 0,74; Raši 0,44 | 0,75, Damírí 0,43 | 0,44, Platearius 0,74 | 0,70, Anonimo Romano 0,64 | 0,46
- začátek: Voynich 0,32 | 0,38, 0,51 | 0,71, 0,50 | 0,66; texty 5 % 0,68 | 0,64, medián 0,95 | 0,97; Raši 0,66, Damírí 0,79, Platearius 0,98
- → při stejném řezu je Voynich pod 5 % textů u koncovky (vzácné kmeny) i u začátku (vzácné kmeny); nejblíž jsou hebrejština a arabština. „Začátek si nedrží skoro vůbec“ neplatí (drží z třetiny až poloviny); časté kmeny rukou 2 a 3 jsou u začátku v rozsahu textů.

## Lamač s více znaky na písmeno (`scripts/homophone_solver.py`) — rodina otevřená recenzí
- klíč = libovolná funkce znak → písmeno (žíhání, 3 starty × 6000 kroků) proti modelu trojic písmen; první pokus bez omezení našel u prosté záměny „řešení“ s lepším skóre než pravý text a 12 % správných písmen (slévání vzácných písmen do častých) → přidána srážka za odchylku četností písmen rozluštěného textu od jazyka
- kalibrace, 16 textů (podíl znaků se správným písmenem, 5 % / medián; skóre): prostá záměna 94 % / 100 % (2,60 = otevřený text); dva tvary pěti nejčastějších písmen 80:20 100 % / 100 %; 50:50 61 % / 100 % (2,69); zvláštní tvar posledního písmene slova 85 % / 99 % (2,65); obojí 56 % / 96 % (2,74)
- Voynich B proti prvnímu textu každé z 74 jazykových skupin (medián otevřených textů 2,64): znaky jak jsou 5 % 3,33, medián 3,81; volné tvary sloučené 3,26 / 3,59; + srovnané mezery, bez písmene navíc a bez `p` v prvním řádku 3,13 / 3,56; (sloučená abeceda návodu) 3,42 / 3,77
- **kontrola: text návodu bez obsahu 3,32 / 3,72**
- nejblíž (otevřený text → rozluštěný Voynich): židovská arabština Maimonidés 3,18 → 3,26–3,27 (návod 3,41); furlanština 3,57 → 3,52 (návod 3,58); arabština Abú Bakr 3,12 → 3,43 (návod 3,38); latina Aegidius 2,85 → 3,23; páli 2,55 → 2,93; gruzínština 3,07 → 3,42; mongolština (návod) 2,67 → 2,92
- → s více znaky na písmeno se jazyku přiblíží i text bez obsahu; blízkost skóre nic nedokazuje. Rozhodne čtení rozluštěného textu.

## Slepé čtení výstupů lamače s více znaky na písmeno (`data/homophone_read/`, klíč `data/homophone_read_key.txt`)
- tři jazyky nejbližší podle skóre (židovská arabština Maimonidés, latina Aegidius, arabština Abú Bakr); každý čtenář tři vzorky naslepo: Voynich B (srovnané mezery, bez písmene navíc a `p` v prvním řádku, volné tvary sloučené) rozluštěný lamačem s 5 starty, text návodu `gen_e` rozluštěný stejně, skutečný text s 8 % chybných písmen
- skóre těchto běhů: Voynich 3,54 / 3,14 / 3,35, návod 3,45 / 3,47 / 3,46 (otevřený text 3,18 / 2,85 / 3,12); klíče skoro 1:1 (23 znaků → 19–21 písmen; návod 18 → 14–17)
- skutečný text: 3 ze 3 čte souvislé věty (98–99 %), určili dílo a místo
- Voynich: 3 ze 3 „ne“ (95–98 %); latina: náhodné zásahy `uita`, `perita` opakované desítkykrát, žádná fráze; židovská arabština: „řetězy samohláskových písmen“, pod 3 % skutečných slov; arabština: 15 % zásahů z pár typů, jednopísmenná slova
- návod: 3 ze 3 „ne“ (95–97 %)
- který z těch dvou vypadá víc jako jazyk: židovská arabština → návod (kmeny s různými předponami napodobují semitskou stavbu); arabština → návod, těsně; latina → žádný
- → Voynich po rozluštění lamačem s více znaky na písmeno není čitelnější než text bez obsahu. Nepokryto: ligatury (znak = dvě písmena), neslovní mezery; lamač v 5 % kalibračních případů obnoví jen 56–61 % písmen.

## Bez mezer: lamač a slepé čtení (`data/nospace_read/`, klíč `data/nospace_read_key.txt`)
- proud znaků bez mezer proti modelu trojic písmen jazyka bez mezer; lamač s více znaky na písmeno, 4 starty; 30 000 znaků
- kontrola: vlastní text bez mezer pod náhodnou záměnou: 100 % písmen ve všech šesti jazycích (latina Platearius, italština Anonimo Romano, hebrejština Raši, arabština Damírí, němčina Admont, židovská arabština Maimonidés)
- skóre (otevřený text / Voynich B se sloučenými volnými tvary / návod bez obsahu): latina 3,06 / 3,69 / 3,73; italština 2,99 / 3,47 / 3,50; hebrejština 3,81 / 3,54 / 3,56; arabština 3,63 / 3,27 / 3,40; němčina 3,31 / 3,75 / 4,04; židovská arabština 3,72 / 3,10 / 3,48
- → u semitských jazyků vyjde Voynich i návod „líp“ než skutečný text: nízkoentropický proud se dá namapovat na cokoli; skóre nic nedokazuje
- slepé čtení (židovská arabština, arabština, latina; tři vzorky po 2 400 písmenech bez mezer): skutečný text s 8 % chyb rozdělili na slova a přečetli 3 ze 3 (97–99 %, určili dílo); Voynich 3 ze 3 „ne“ (97–98 %); návod 3 ze 3 „ne“ (97–98 %); bližší jazyku: arabština → Voynich těsně, latina → Voynich těsně, židovská arabština → návod těsně
- popis obou: řetěz několika jednotek o 2–6 písmenech opakovaných s malou obměnou (`culeraculeraculera`, `אלהוא באלהוא`), žádná částice, žádná věta
- → ani při čtení bez mezer není Voynich čitelnější než text bez obsahu

## Páry rostlin určené předem a jen z obrázků (`scripts/plants/rating_sheets.py`, `data/plants/rating/`) — kotva mimo text
Postup zapsaný před vyhodnocením (5:10):
1. 96 výřezů rostlin z farmacie s nejlepší obrazovou shodou (DINOv2, `pairs.tsv`), ke každému tři kandidátní herbářové stránky v náhodném pořadí označené A, B, C; výřezy jsou bez textu, čísla folií na listech nejsou (24 listů po 4 řádcích, klíč `key.tsv`).
2. Tři agenti nezávisle, jen podle kresby: A / B / C / žádná, jistota vysoká / střední / nízká.
3. Pár je „předem určený“, když se aspoň dva shodnou na stejném kandidátu a oba mají jistotu aspoň střední. Seznam se zapíše do `preregistered.tsv` dřív, než se podívám na popisky.
4. Popisek výřezu přečtu ze skenu a dohledám v přepisu; kde to nepůjde jistě, pár vyřadím a zapíšu proč.
5. Test jako `label_test.py`: pořadí spárované herbářové stránky mezi všemi podle nejmenší upravené vzdálenosti popisku ke slovu stránky; kontrola = náhodné stránky; druhá kontrola = jiné popisky téže farmaceutické stránky.
Očekávání předem: u 24 slabých párů z literatury vyšlo 0,52 (žádný vztah), u 5 silných 0,21.

## Páry rostlin určené předem z obrázků: výsledek (`scripts/plants/prereg_test.py`, `data/plants/rating/`)
- hodnocení: tři agenti, 96 výřezů × 3 kandidáti naslepo; písmeno zvolili u 19 / 18 / 13 řádků, se střední jistotou u 4 / 3 / 4
- předem zapsané úrovně: 1 = aspoň dva se střední jistotou stejně (3 páry), 2 = všichni tři stejně (4), 3 = dva ze tří stejně (9); `preregistered.tsv`
- kontrola posuzovatelů: naslepo trefili tři páry známé z literatury (f89v2 ↔ f48r, f102r1 ↔ f37v, f102r2 ↔ f47v)
- popisky přečtené ze skenů (`labels.tsv`): 12 párů s popiskem (4 vyřazeny: u výřezu není čitelný popisek nebo stránka popisky nemá); 2 páry se dvěma možnými popisky, 2 přiřazené podle pořadí popisků
- pořadí spárované herbářové stránky (jak psáno / bez předpony / jen jádro): f89v1 `darshody` → f48r 0,46 / 0,79 / 0,52; f99v `arol` → f7r 0,58 / 0,61 / 0,61; f89v1 `otoikhy` → f36r 0,67 / 0,48 / 0,63; f99v `otal chor olekor` → f87v 0,92 / 0,93 / 0,50; f101v `sairaly otaldy` → f10r 0,89 / 0,94 / 0,86; f88v `otokol` → f36v 0,86 / 0,59 / 0,83; f89v1 `otorshos` → f7v 0,36 / 0,18 / 0,52; f89v2 `sheol chokam` → f36r 0,74 / 0,67 / 0,94; f99r `tsholdy` → f43r 0,12 / 0,19 / 0,41; f99v `otoldy` → f18v 0,58 / 0,33 / 0,08; f99v `saiino` → f93v 0,63 / 0,51 / 0,41; známý pár f89v2 `daseky` → f48r 0,37 / 0,19 / 0,26
- průměrné pořadí (p z 20 000 náhodných přiřazení; v závorce kontrola s jinými popisky téže farmaceutické stránky): úroveň 1, nové (2 páry) 0,520 (p 0,80) / 0,701 (0,97) / 0,565 (0,84); úrovně 1 a 2, nové (4) 0,658 (0,96) / 0,703 (0,98) / 0,566 (0,85); všechny nové (11) 0,620 (0,95) / 0,564 (0,81) / 0,574 (0,85); jen s jedním popiskem (8) 0,533 (0,68) / 0,459 (0,33) / 0,501 (0,49); kontrola 0,35–0,48
- → na párech vybraných předem a jen z obrázků se popisek slovům herbářové stránky nepodobá; nález I4 (5 silných párů, p 0,005, čtyři post hoc) se nepotvrdil. Omezení: shoda posuzovatelů většinou s nízkou jistotou; přiřazení popisků ruční.

## Přísný lamač ve čtyřech rozkladech textu na znaky (`scripts/solver_tokens.py`)
- první běh proti všem 463 textům se zastavil na dvouhodinovém limitu bez výstupu; zmenšeno na první text každé ze 74 jazykových skupin (otevřené texty pod vlastním modelem: 5 % 2,23, medián 2,64, 95 % 3,18)
- Voynich B, 5 % / medián: každý znak EVA zvlášť 4,07 / 4,58; glyfy 4,04 / 4,49; glyfy se sloučenými volnými tvary 3,75 / 4,28; časté skupiny jako znak (`qo`, řady `e`, `ain/aiin/air`, `ol`, `or`, `ar`, `al`, `dy`) 4,61 / 5,75
- nejmenší odstupy (otevřený text → Voynich): EVA furlanština 3,57 → 4,11, židovská arabština 3,18 → 4,04, polština 3,05 → 3,91; glyfy 3,57 → 4,04, 3,18 → 3,96, hebrejština Albo 3,04 → 3,97; sloučené 3,57 → 3,98, 3,18 → 3,74, arabština 3,12 → 3,79, polština 3,05 → 3,73; skupiny ge'ez 3,64 → 4,51, amharština 3,31 → 4,40
- → žádný rozklad nedá zásah; nejblíž sloučené volné tvary (odstup 0,41–0,68). Furlanský text je různorodá sbírka (slabý model).

## DRUHÁ RECENZE (nad tím, co přibylo po první) a opravy (kolem 5:45)
1. **Akrostich v A:** `acrostic_order2.scan` zužoval písmena na 10 tříd, sloupec A jich má 18 (10 vzácných) → rozdíl v opakování vzniká bez pořadí (zamíchaný sloupec 959,7 / 686,3, zamíchaný proud písmen 975 / 721). Po odečtení vlastního zamíchání: A +9,8 / +98,5, písmena medián +12,5 / +122,6; podíl proudů nejvýš jako sloupec 0,19–0,35 (trojice), 0,17–0,23 (čtveřice) → A ve 20.–30. percentilu, slučitelné s písmeny. B drží (0,03–0,04 / 0,01). Test „zvyk sedí“: na trojicích nemá sílu (skutečný proud písmen se od vlastního zvyku odliší v 5 %), na čtveřicích 64 % (A) a 85 % (B).
2. **`homophone_solver.letter_share`** průměroval P(a | kontext) přes všechny kontexty bez vah (22–52 % neviděných, tedy rovnoměrných): zploštělé četnosti, pravý text platil srážku 0,10–0,26 bitu na znak a klíč byl tlačen k 1:1. Opraveno: `Model.share` = skutečné četnosti písmen. Se skutečnými četnostmi (recenzent): Voynich proti Maimonidovi 3,12 a 3,24 (otevřený text 3,18), návod 3,21 a 3,42; rozluštěný Voynich má četnosti písmen 0,53 bitu od jazyka.
3. **Lamač není zkonvergovaný:** tři starty na stejném textu 3,16–3,83; rozdíly Voynich × návod × jazyk jsou pod šumem.
4. **Návod není kontrola obsahu pro skóre trojic:** Voynich se zamíchanými slovy bez mezer 3,53 a 3,26, nezamíchaný 3,54 a 3,10. Závěr stojí jen na slepém čtení.
5. **Kalibrace na jiné knize téhož jazyka** (varianta „obojí“): latina Platearius → Egerton 99,8 %; hebrejština Raši → Ramban 41 % (3,88 proti 3,22), jeden běh.
6. **Slepé čtení nemá kontrolu selhání lamače** (čtenáři dostali text s 8 % náhodných chyb, ne výstup s obnovou 41–61 %).
7. **Rostliny (`prereg_test.ranks`):** víceslovné popisky bral přes minimum (rozhodlo `chor`); krátké popisky mají pořadí skoro konstantní (`arol` stejná vzdálenost u 106 ze 128 stránek). Opraveno: průměr pořadí přes slova; hlavní číslo 8 jednoslovných párů 0,533 (p 0,68) / 0,459 (0,33) / 0,501 (0,49); všech 11 nových 0,584 / 0,528 / 0,554. Síla se zasazeným efektem (slovo stránky s jedním změněným znakem): 8 z 8 pravých → průměr 0,13, zachyceno 100 %; 5 z 8 → 0,27, 92 %; 3 z 8 → 0,38, 27 %; 2 z 8 → 0,44, 5 %. `tsholdy` → f43r má 0,12 / 0,19 (pořadí závisí na velikosti stránky, korelace −0,74).
8. Posuzovatelé: shoda nad náhodou (30 z 35 dvojic hlasů na stejném řádku, čekáno 12), ale jsou to běhy téhož modelu; dva další silné páry z literatury měli mezi kandidáty a nezvolili je.
9. Kosmetické: úprava „undone“ v `texts()` neodstraňuje písmeno navíc na řádcích 2+, jen první znak odstavce a `p` → `k` v prvním řádku (popis opraven); `h` a `c` jsou v syrovém čtení (`chephdy`); kontrola periodického klíče je jen pro periodu 7; popisky zodiaku jsou úvaha.
→ ranní update přepsán potřetí v dotčených částech; testy 8/8.

## Akrostich: přímý pokus sloupec rozlomit (`scripts/acrostic_solve.py`; `acrostic_order2.py` opraven)
- `acrostic_order2.py` po opravě (opakování jako přebytek nad vlastním zamícháním): A trojice 11,5, čtveřice 109,4 (podíl proudů písmen nejvýš takových 0,38 a 0,30; podíl simulací zvyku aspoň takových 0,80 a 0,49); B 14,7 a 85,8 (0,34 a 0,07; 0,33 a 0,24) → v A test nerozlišuje
- přímý pokus: sloupec prvních znaků řádků 2+ (A 1 321 znaků, 18 různých; B 1 937, 16) lámán přísným lamačem proti modelu trojic písmen bez mezer prvního textu každé jazykové skupiny (60 skupin s ≥ 30 000 slovy); srovnání s 12 simulacemi čistého zvyku o jeden řádek (přechodová tabulka sloupce) a se sloupcem zamíchaným v odstavcích
- kalibrace: skutečný text téže délky bez mezer pod záměnou: obnova písmen 5 % 24 % (A) a 1 % (B), medián 100 %; odstup skóre od simulací zvyku z téhož textu: 5 % 1,0 sd, medián 12,4 sd (A); 1,1 a 15,6 (B)
- sloupec: odstup od vlastních simulací zvyku A 5 % −2,20, medián −0,45, 95 % 0,81, nejvýš 1,06 (polština; rozluštěno 4,32, otevřený text 3,37); B −2,62 / −0,97 / 0,39, nejvýš 0,62; proti zamíchanému sloupci je lepší o 0,19 (A) a 0,06 (B) bitu na znak, tedy jen o to, co dělá vazba o jeden řádek
- → akrostich jako prostá záměna některého z 60 jazyků padá v A i v B (test skutečnou zprávu té délky vidí v asi 90–95 % případů); sloupec nemá nic nad pravidlo o jeden řádek. Otevřené: jiné kódování ve sloupci než prostá záměna.

## Kontrola slepého čtení: poznají čtenáři jazyk pod napůl špatným klíčem? (`scripts/read_samples_partial.py`, `data/partial_read/`)
- výhrada druhé recenze: čtenáři dostali jako kontrolu jen text s 8 % náhodných chyb, ne výstup napůl úspěšného lamače
- tři jazyky (latina Aegidius, židovská arabština Maimonidés, arabština Abú Bakr); každý čtenář naslepo tři vzorky po 400 slovech: skutečný text, kde je množina písmen soustavně zpermutovaná tak, že je špatně 42–49 % a 60–63 % písmen (9–23 písmen), a Voynich B rozluštěný lamačem s více znaky na písmeno
- skutečný text pod napůl špatným klíčem: 6 ze 6 „jazyk“ (93–98 %); čtenáři si opravy dopočítali a obnovili věty ve všech šesti (latina: „stomachi quoque vulnera sanat“ i při 62 % chyb; arabština: „ان شاء الله تعالى“, „الباب السابع والخمسون في مداواة“; židovská arabština: Gn 1 „וחשך על פני תהום ורוח אלהים“, „אלאסטקסאת אלארבעה“)
- Voynich: 3 ze 3 „ne“ (90–92 %), nic neobnoveno; důvody nezávislé na klíči: asi 10–12 písmen v oběhu, slova jako obměny jedné šablony, husté opakování téhož slova za sebou, žádná kostra funkčních slov, žádné ustálené fráze
- → slepé čtení má sílu i při napůl špatném klíči, pokud jsou chyby soustavné záměny písmen; rysy, podle kterých čtenáři jazyk poznávají, přežijí jakoukoli záměnu a Voynich je nemá. Nepokryto: zápisy, kde jednotkou není písmeno (ligatury, slabiky, zkratky), a slévání více písmen do jednoho znaku.

## TŘETÍ RECENZE (nad akrostichem a kontrolou čtení) a opravy (kolem 6:50)
1. **Akrostich (`acrostic_solve.py`):** kalibrační text měl plnou abecedu 21–33 písmen; sloupec má 18/16 znaků, ale prvních 8 pokrývá 97 % (A: `o` 0,20, `d` 0,18, `y` 0,17, `q` 0,15). Recenzentův přepočet na 5 jazycích (odstup od simulací zvyku): plný text A 7,9 / 14,5 / 0,14 / 7,7 / 9,9; text slitý na četnosti sloupce (10–14 znaků) A 1,69 / 1,65 / 1,78 / 0,76 / 1,12, B 1,93 / 5,66 / 2,23 / 3,19 / 9,55; sloupec sám −2,5 až +0,4. → v A test zprávu se slitými písmeny nevidí. Vyloučen je jen akrostich jako záměna 1:1 nad plnou abecedou, což plyne už z četností (čtyři znaky = 70 % sloupce).
2. **Kontrola čtení (`read_samples_partial.py`):** „soustavně špatná písmena“ jsou rotace uvnitř podmnožiny písmen, tedy pořád bijekce celého textu; rysy nezávislé na klíči ji přežijí z definice. Oba „skutečné“ vzorky každého čtenáře byl tentýž úsek → 3 nezávislé případy, ne 6. Voynich je odlišitelný povrchově (latina: 17 písmen proti 23, 200 různých slov proti 311, 12 opakování za sebou proti 1). → čtenáři poznají jazyk pod špatnou záměnou 1:1; pro klíč, který písmena slévá a štěpí, kontrola není.
3. `scan` bral abecedně první text skupiny a až pak filtroval délku: vypadlo 27 z 87 skupin, mezi nimi kastilština, katalánština, okcitánština, benátština, lombardština, němčina, stará čeština. Opraveno (první dost dlouhý text).
4. Odstup v sd je zašuměný (12 simulací, nezkonvergovaný lamač); u asi 5 % jazyků test nerozliší ani plný text.
→ akrostich přesunut z „padlo spolehlivě“ do „padlo slabě“; věta o kontrole čtení zúžena.

### 3. 10. 20:48 · Akrostich, celý běh po opravě (7:37)
`acrostic_solve.py`, 66 jazykových skupin (dřív 60), kalibrace i s textem slitým na třídy a četnosti sloupce.
- Sloupec proti simulacím zvyku o jeden řádek: A 5 % −2,21, medián −0,40, nejvýš 1,06; B 5 % −2,62, medián −1,00, nejvýš 0,72.
- Skutečný text s plnou abecedou: A 5 % 2,36, medián 11,28; B 5 % 1,06, medián 15,47.
- Tentýž text slitý na četnosti sloupce: A 5 % −0,30, medián 2,27, 95 % 6,55; B 5 % 0,00, medián 3,78, 95 % 42,2. Nad nejvyšší hodnotu sloupce vyčnívá v A u 70 % jazyků, v B u 85 %.
→ test zprávu se slitými písmeny vidí u většiny jazyků, ale ne u všech (síla 70 % / 85 %); akrostich zůstává „slabě vyloučený“. Recenzentův vzorek pěti jazyků byl pesimističtější než celý běh.

## Otevřená větev „písmo s více tvary na písmeno“: síto na skutečných textech v takovém písmu (2. 10. odpoledne)
`variant_script_sieve.py`, `data/variant_script_sieve.tsv`. První dlouhý text každé z 68 jazykových skupin (23 000 slov) přepsaný deseti písmy a puštěný přes 18 obecných faktů síta (Voynich B 18/18). První běh spadl na dělení nulou v `aba_ratio` (slova se neopakují); fakt se v tom případě počítá jako nesplněný.

| písmo | splněno (medián / nejlepší) | zisk slova ≤ 0,025 | entropie slov 8,4–9,6 | bity na znak 1,7–2,15 (medián) | pevnost pozic ≥ 0,75 | šev 0,15–0,45 |
|---|---|---|---|---|---|---|
| prosté | 4 / 9 | 0 z 68 (medián 0,357) | 31 | 1 (3,11) | 7 | 21 |
| volné tvary 80:20 u každého písmene | 3 / 7 | 47 (0,014) | 2 (11,3) | 0 (3,69) | 7 | 48 |
| volné tvary 50:50 | 4 / 9 | 67 (0,002) | 1 (11,9) | 0 (3,92) | 7 | 51 |
| koncové tvary | 5 / 10 | 0 (0,332) | 31 | 1 (2,98) | 68 | 26 |
| poziční tvary (začátek, uvnitř, konec) | 5 / 10 | 0 (0,332) | 31 | 1 (2,84) | 68 | 26 |
| slito do 12 znaků | 4 / 7 | 0 (0,450) | 31 | 0 (3,01) | 5 | 3 |
| slito do 8 znaků | 5 / 8 | 0 (0,489) | 31 | 0 (2,78) | 4 | 0 |
| 12 znaků + poziční | 5 / 8 | 0 (0,432) | 31 | 1 (2,77) | 68 | 5 |
| 8 znaků + poziční | 5,5 / 9 | 0 (0,477) | 31 | 1 (2,59) | 68 | 0 |
| 8 znaků + poziční + volné 80:20 | 4 / 7 | 31 (0,026) | 2 (11,1) | 0 (3,18) | 68 | 2 |

- Návaznost sousedních slov zmizí jen tehdy, když písař volné tvary střídá náhodně a často; tím se ale slovník rozpadne (entropie slov 11–12 bitů proti 8,4–9,6) a znaky nesou 3,2–3,9 bitu místo 1,7–2,15.
- Slévání písmen slovník drží, ale návaznost zesílí (0,45–0,49) a šev mezi slovy zmizí.
- Poziční tvary dají pevnost pozic a nic dalšího.
- Obojí najednou (zisk slova i entropie slov v rozsahu) má 1 řádek ze 680: havajština s tvary 50:50 (zisk 0,0237, na hraně; celkem 5 z 18).
→ souvislý text normálního jazyka v písmu z téhle rodiny Voynich nedá, a důvod je protisměrný tah: co skryje pořadí slov, rozbije slovník. Výhrady: rodina je moje (10 písem); slévání je mechanické (písmeno i podle četnosti → znak i mod N), volné tvary nezávislé kostkou; tvary volené podle sousedního znaku tu nejsou. Neprošlo recenzí.

## Přestavba dokumentů na „knížku“ (2. 10. odpoledne, zadání RemoteFox)
- projekt přesunut do `syncthing/public/tmp/voynich`, na starém místě symlink; prezentace `index.html` + `site/` (`scripts/build_site.py`)
- kořen = čtecí kapitoly: `KARTA.md`, `PROPERTIES.md` (přepsáno do souvislého textu), `HYPOTHESES.md` (přepsáno, z `docs/`), nové `SCRIBES.md`, `TODO.md`, `EXPERIMENTY.md` (221 položek, sestavil agent z FAKTA, logu a archivu)
- `docs/vystupy/` zrušeno: deník dvou nocí, ráno 30. 9. a ranní update 2. 10. jsou nahoře v tomto souboru jako Vyprávění; shrnutí pro kamaráda zahozeno; `writeup_*` → `docs/pozorovani/hranice_slov.md`, `poradi_slov.md`; `KATALOG.md`, `PARALELY.md`, `navod_pisare.md` → `docs/gramatika/`; `JAZYKY.md` → `data/`
- `docs/archiv/constraints.md` rozpuštěn: měřené položky jsou v `EXPERIMENTY.md` se současnou platností, zbylé údaje doplněny do FAKTA (D15, E4, I7, J), `HYPOTHESES.md` a `TODO.md`
- `parallels.py` píše k paralelním místům vysvětlení, tabulku proti zamíchaným stránkám (≥ 28: 14 proti 1; ≥ 20: 213 proti 133), odkazy na skeny a výřezy řádků z `images/paralely/`
- archiv zrušen: `hypotheses.md` a `hypothesis_card.md` jsou ve Vyprávění, `forward_results.txt` a `period_results.txt` v `data/`, starý README a předávka zahozeny (obsah je v tomto logu, `EXPERIMENTY.md` a `README.md`)
- `README.md` rozpuštěn: mapa je v `KARTA.md`, spouštění, sdílené moduly a pasti na konci `EXPERIMENTY.md`
- přibylo: `MANUSCRIPT.md` (historie, znaky, přepis, podoby A a B), `docs/popisky/` (49 stránek, kroužky u lázní), `docs/clanky/NAMETY.md`, `docs/reserse/LITERATURA.md` (200 položek, 170 ověřených na webu), popsané znaky v `images/paralely/`, všech 210 skenů z Yale v `data/scans/`

## Syntéza gramatiky a tři testy z ní (2. 10. odpoledne)
- agent přečetl všechny dokumenty, tři pokusy o gramatiku, pozorování a popisky → `docs/gramatika/SYNTEZA.md`. Verdikt: tvarosloví bez skladby, a většina toho tvarosloví je pravopis polohy; jméno od slovesa odlišit nejde. Po odečtení polohy zbývá ve slově jádro a rodina koncovky. Jediný kandidát na pořadí slov: `chol daiin` u ruky 1.
- **T2, `chol daiin` (`scripts/grammar_tests.py`)**, ruka 1, jen vnitřní místa řádku (7 445 slov): `chol` před `daiin` 21×, za ním 5×; zamíchaná vnitřní slova 11,2 / 11,4; zamíchání, které drží slovo v jeho pětině řádku, 9,9 / 7,5 → poloha v řádku to nevysvětlí. Ostatní slova na `-ol` před / za `daiin` 60 / 34, všechna slova na `-l` 90 / 47 (čekáno 58 / 50); slova na `-r`, `-n`, `-y` skoro bez směru (0,50–0,58). Z druhé strany: po `chol` slovo na `-n` 47×, před ním 22×.
- → je to šev znaků (`-l` → `d-`), který má i ruka 1; `chol` je o něco silnější než ostatní slova na `-l` (0,81 proti 0,63 na 26 případech, asi jedna ku pětadvaceti náhodou). Pořadí slov to není.
- **T1, je popisek jen slovo, za kterým nic není?** Lázně, jednoslovné popisky (99) / poslední slovo řádku (716) / vnitřní slovo (4 754): koncovka `-y` 27 / 26 / 11 %, `-ey` 0 / 4 / 8 % → konec ano, stejný jako na konci řádku. Začátek `o-` 63 / 29 / 22 %, `qo-` 3 / 16 / 26 %, bez začátku 6 / 39 / 42 % → popisek nemá slovo před sebou, proto výchozí `o-`. Ale jádro: vysoký znak 67 / 33 / 53 %, začíná `ch`/`sh` 1 / 11 / 27 %, prázdné jádro 2 / 19 / 17 %.
- → popisek není jen tvar konce řádku: má i jiná jádra (vysoký znak ano, `ch`/`sh` a slova bez jádra skoro ne).
- **T7, chovají se „popisková“ slova jako obsahová?** Ruce 2 a 3, 75 stránek, typy s 5–60 výskyty; na kolika stránkách slovo stojí proti náhodnému rozmístění (pod 1 = drží se stránek): jádro s vysokým znakem 0,93 (299 typů), začíná `ch`/`sh` 0,90 (79), zbytek 0,93 (167). Jako popisek se vyskytne 17 % / 10 % / 18 % typů.
- → žádný rozdíl. Slova stavěná jako popisky se nedrží stránek víc než ostatní; druh „jméno“ se v rozložení po stránkách neprojeví.

## Hesla bez pořadí řeči v písmu se švem (`scripts/seam_script_sieve.py`, `data/seam_script_sieve.tsv`)
Spojení dvou otevřených větví. 68 jazykových skupin, 23 000 slov, 18 obecných faktů. „Seznam“ = slova zamíchaná v blocích po 300. „Šev“ = první znak slova má tři tvary a vybírá ho poslední znak předchozího slova v řádku (první slovo řádku má čtvrtý tvar); „měkký šev“ platí v 60 % případů.

| písmo | splněno 5 % / medián / nejlepší | zisk slova | šev 0,15–0,45 | vazba uvnitř řádku | entropie slov 8,4–9,6 | typů/tokenů 0,12–0,26 | bity na znak (medián) | shluky častých slov |
|---|---|---|---|---|---|---|---|---|
| text, poziční tvary | 3 / 5 / 10 | 0 z 68 | 26 | 12 | 31 | 27 | 2,84 | 43 |
| text, poziční + šev | 2 / 3 / 8 | 0 | 0 (1,44) | 0 | 5 | 10 | 3,12 | 24 |
| seznam, prostý zápis | 4 / 7 / 9 | 68 | 0 (0,03) | 0 | 31 | 27 | 3,11 | 4 |
| seznam, poziční | 5 / 7 / 9 | 68 | 0 (0,04) | 0 | 30 | 27 | 2,84 | 3 |
| seznam, poziční + šev | 4 / 5 / 9 | 68 | 0 (1,34) | 0 | 4 | 6 | 3,13 | 3 |
| seznam, poziční + měkký šev | 6 / 7 / 10 | 68 | 12 (0,50) | 68 | 3 | 6 | 3,14 | 2 |
| seznam, 8 znaků + poziční + šev | 4 / 6 / 9 | 68 | 0 (1,30) | 0 | 5 | 7 | 2,87 | 2 |
| **seznam, 8 znaků + poziční + měkký šev** | **7 / 8 / 11** | 68 | **64 (0,41)** | **68** | 4 | 8 | 2,88 | 2 |
| totéž + volné tvary 80:20 | 5 / 6 / 10 | 68 | 18 | 68 | 0 | 0 | 3,46 | 3 |

- Šev jako vlastnost písma jde: s měkkým švem (60 %) vyjde vazba přes mezeru i uvnitř řádku do Voynichova rozsahu a přes konec řádku mizí. Tvrdý šev je třikrát silnější než ve Voynichu.
- Seznam dá nulovou návaznost zadarmo (to je definice zamíchání).
- Co nejde: slovník. Tři tvary začátku rozmnoží slova (entropie 10,6–10,8 bitu proti 8,4–9,6; různých slov 38–39 % proti 12–26 %). Znaky nesou 2,9–3,1 bitu místo nejvýš 2,15. A zamíchaný seznam nemá shluky častých slov (1,05 proti 1,25–2).
- „Poslední znak proti slovu jako prediktor“ přestřelí (medián 4–5, Voynich 1,05–3).
- → větev „hesla + písmo se švem“ nepřekoná dosavadní nejlepší (zkratka nad seznamem, 16 z 21). Chybí jí totéž co všem zápisům skutečných slov: Voynich má málo jader a předvídatelné znaky, a to dá jen silné zkrácení, nebo postup bez obsahu. Neprošlo recenzí.

## Zkratka nad hesly, tři opravy (`scripts/keyword_cipher.py`)
13 textů (první text každé páté jazykové skupiny), 21 faktů; zkratka „první dvě písmena → jádro, poslední písmeno → třída koncovky, koncovka volená podle návaznosti“ a „souhlásky + poslední samohláska“, vždy nad seznamem (slova zamíchaná po 300).

| úprava | první dvě + poslední: medián / nejvýš | souhlásky + samohláska: medián / nejvýš |
|---|---|---|
| jako dřív | 15 / 16 | 12 / 15 |
| koncovka nehledí přes konec řádku | 16 / 17 | 13 / 16 |
| + dvě slova bez mezery (7 %) | 14 / 17 | 13 / 17 |
| + bez 50 nejčastějších slov podkladu | 15 / 16 | 14 / 16 |
| + bez 50 nejčastějších + bez mezery | 14 / 15 | 13 / 14 |
| + bez 150 nejčastějších + bez mezery | 13 / 15 | 13 / 14 |

- Konec řádku: vazba přes zalomení zmizí, jak má; +1 fakt.
- Slova bez mezery: jednorázových slov přibude, ale rozbije se úzký rozptyl délky slov (padá ve 13 ze 13). Voynich má slepence i úzký rozptyl délek zároveň; náhodné lepení celých slov to tedy není.
- Hesla bez funkčních slov: shluky častých slov nevzniknou (padá dál skoro všude; u „souhlásky + samohláska“ v 9 ze 13) a pokrytí deseti nejčastějšími slovy i entropie slov se zhorší.
- Co padá skoro vždy, ať se udělá cokoli: podíl jednorázových slov, pokrytí deseti nejčastějšími slovy, shluky častých slov, opakování ob jedno, poměr „poslední znak proti slovu“.
- → strop zkratky nad hesly je 16–17 z 21. Tři opravy, které se nabízely z rukopisu, ho neposunou.

## Zkratka nad podkladem, který má shluky sám (`scripts/keyword_cipher.py bursty`)
Dvacet textů s nejsilnějšími shluky častých slov v originále (`data/burst_scan.tsv`; 16 z nich dost dlouhých), zkratka nad seznamem (slova zamíchaná po 300), koncovka nehledí přes konec řádku; 21 faktů.

- **„první dvě písmena + třída konce“:** medián 16, **nejvýš 19**: německá pozemková kniha (Žarov; padá podíl jednorázových slov 0,36 a pokrytí top 10 0,14) a kastilská encyklopedie *De proprietatibus rerum* (padá podíl jednorázových slov 0,42 a shluky 1,09). Dál 18 maďarský kodex, 17 Rází, kastilský astrologický spis, Zurara, Poridat.
- shluky před zkratkou → po ní: pozemková kniha 2,78 → 1,41, encyklopedie 2,23 → 1,09, Rází 2,62 → 1,08, tamilské hymny 4,23 → 1,07; do rozsahu 1,25–2 se po zkratce vejdou 4 texty ze 16. Zkratka slévá mnoho slov do jednoho tvaru a tím shluky ředí.
- podíl jednorázových slov padá u všech 16 (0,21–0,53; Voynich 0,58–0,74): zkratka dělá uzavřený slovník.
- bez 50 nejčastějších slov podkladu: medián 15, nejvýš 17.
- **„smíšená“ zkratka** (slovo, které je v podkladu nejvýš dvakrát, se píše úplněji: první tři souhlásky a poslední samohláska; ostatní jako dřív): podíl jednorázových slov 0,52–0,65 (v rozsahu u poloviny textů), shluky v rozsahu u 7 ze 16, ale medián 14,5: rozbije se entropie slov (až 10–12 bitů), rozptyl délky a bity na znak. Nejvýš 19 (kastilský astrologický spis *Judizios de las estrellas*: padá jen podíl jednorázových slov 0,56 a pokrytí top 10 0,14), encyklopedie 18, pozemková kniha 17.
- pokrytí deseti nejčastějšími slovy vychází skoro všude nízko (0,03–0,19; Voynich 0,18–0,28).
- → zkratka nad hesly z rejstříku, encyklopedie nebo astrologického spisu dá až 19 z 21; generátor bez obsahu 19–21. Výhrady: (1) tři nejlepší texty jsou vybrané z dvaceti a ze dvou zkratek, medián je 14,5–16; (2) tabulky jader a koncovek jsou z Voynichu, takže fakta o tvaru znaků procházejí zadarmo, stejně jako u generátoru; (3) „seznam“ je zamíchání po 300 slovech, skutečné rejstříky pořadí slov mají (F11) a nulovou návaznost tu vyrábí právě to zamíchání; (4) bez recenze.

## Testy T4–T6 ze syntézy gramatiky (`scripts/grammar_tests2.py`, spočítal agent)
- **T4, říká koncovka něco o druhu slova, nebo je to šev?** Podobnost okolí u slov se stejnou koncovkou a jiným jádrem, zvlášť vlevo a vpravo, proti slovům zamíchaným na stránce mezi místy stejného druhu: B vlevo 1,10 (zamíchané 1,03 ± 0,02), vpravo 1,47 (1,04); A 1,13 (1,06) a 1,29 (1,08). 14 skutečných textů: vlevo 1,32–2,76, vpravo 1,08–2,38, u 11 ze 14 je levá strana silnější. Zasazený signál vlevo se najde při 30 % míst (1,16), při 10 % ne.
- T4b v tisícinách bitu: koncovka → koncovka předchozího slova při daném začátku: B 278 proti permutaci 224 (přebytek 54), A 348 proti 324 (24); o dvě místa dál zbývá B 17, A 21 → sousedům vlastní je v B asi 35, v A nic; skutečné texty 40–165. Zbytek v B je ozvěna téže koncovky (`-edy` po `-edy` 534× proti čekaným 343, orientačně).
- → podobnost okolí při stejné koncovce je ve Voynichu hlavně vpravo, tedy šev; jazyky to mají obráceně. Koncovka slovo do třídy neřadí. Výhrada: jestli šev sahá až do koncovky dalšího slova, levý zbytek v B je taky šev.
- **T5, je `d` jedna vrstva v A i v B?** Po stránkách (182 stránek od 60 slov), na 100 slov, stránky seřazené podle podílu `che` proti `cho`: volné `d`-slovo (`daiin`, `dy`, `dar`…) 11,2 → 3,7; přilepené `-od…` 3,3 → 1,3; přilepené `-ed…` 0,1 → 22,8; součet 14,5 → 27,8 (1,91×; simulace stejného součtu 0,92–1,09). Uvnitř A (první dvě pětiny) součet drží: 14,5 a 13,5.
- → v silné podobě padla: `-edy` v B není přilepené volné `d` z A, je to z větší části nová koncovka (sedí s H1, `chol` ↔ `chedy`). Uvnitř A se volné `d` za `-od…` mění při stejném součtu.
- **T6, drží se slovo jednoho hesla v receptech?** 292 odstavců; dvojice (odstavec, základní tvar slova) aspoň na dvou řádcích a ne v sousedních odstavcích: 391, slova zamíchaná 384 ± 19, řádky zamíchané 380 ± 17. Latinský herbář (Egerton 747) 1 318 proti 854 (17 sd), Platearius 959 proti 566 (21 sd). Zasazené vlastní slovo: v 10 % odstavců se nenajde, ve 25 % 3,0–3,7 sd, v 50 % 5,8–7,2 sd.
- → slov vázaných na odstavec není víc než v zamíchaném textu; vyloučeno je, že vlastní slovo má čtvrtina hesel a víc. Skutečný herbář i lékařský spis je mají výrazně.
- k prověření: G1 říká „sousedé nemají shodu koncovek“ (1,04), T4b vidí ozvěnu `-edy` → `-edy`; srovnat obě míry.

## Zkratka nad hesly v původním pořadí, bez míchání (`scripts/keyword_cipher.py ordered`)
První dost dlouhý text každé jazykové skupiny; z podkladu vypadne 0, 200 nebo 500 nejčastějších slov, zbytek se v původním pořadí zapíše zkratkou „první dvě písmena + třída konce“ (koncovka nehledí přes konec řádku). Nic se nemíchá.

| podklad | textů | zisk slova: 5 % / medián | zisk ≤ 0,025 (jako Voynich) | fakta: medián / nejvýš z 21 |
|---|---|---|---|---|
| všechna slova | 63 | 0,019 / 0,092 | 5 | 15 / 17 |
| bez 200 nejčastějších | 62 | 0,002 / 0,015 | 44 | 14,5 / 18 |
| bez 500 nejčastějších | 47 | 0,000 / 0,006 | 42 | 15 / 19 |

- Návaznost slov tedy zmizí i bez míchání: stačí, že se běžná slova vynechají a zbytek se ztrátově zkrátí. V prostém textu má proud vzácných slov po vyhození 200 nejčastějších zisk medián 0,065 (F13); zkratka ho srazí na 0,015.
- Míra sílu má: se všemi slovy vidí pořadí u 58 textů ze 63 (medián 0,092).
- Nově ale často padá „opakované dvojice proti zamíchanému textu“ (nad 1,6): pořadí prosakuje do opakovaných dvojic slov, které Voynich skoro nemá. A dál jednorázová slova, entropie slov, pokrytí top 10, „poslední znak proti slovu“.
- nejvíc faktů: svahilský Nový zákon 19 (bez 500), kečujský, maorský a tagalský 18.
- → hlavní výhrada proti heslům („nulovou návaznost dělá umělé zamíchání“) padá: stačí vynechávat běžná slova. Zbývá jiná: opakované dvojice a nejspíš i delší opakované řady, které pevný zápis v pořadí řeči zachová a Voynich u rukou 1 a 3 nemá (F18). To je další test.

## Opakované řady slov u hesel ve zkratce (`scripts/keyword_cipher.py repeats`)
Pozic z 1000 uvnitř řady 2 / 3 / 4 / 5 slov, která stojí v prvních 10 000 slovech dvakrát (text jako jeden proud):

| text | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| Voynich A | 357 | 36 | 0,5 | 0 |
| Voynich B | 493 | 98 | 4,8 | 0 |
| prosté texty, medián (63) | 517 | 221 | 106 | 50 |
| zkratka, všechna slova, medián | 296 | 32 | 5,2 | 1,0 |
| zkratka, bez 200 nejčastějších, medián | 102 | 8,9 | 0,8 | 0 |
| zkratka, bez 500 nejčastějších, medián | 80 | 5,9 | 0,8 | 0 |

- Zkratka s volnou koncovkou opakované řady maže: ze 106 pozic ve čtveřicích zbude 5 (všechna slova) nebo 0,8 (hesla). Hesla v pořadí řeči tedy na opakovaných řadách nepadají; F18 je nevylučuje.
- Rozdíl je na druhou stranu: hesla bez běžných slov mají opakovaných dvojic a trojic několikrát míň než Voynich (102 a 9 proti 357–493 a 36–98). Voynich má hodně opakovaných dvojic, protože má pár velmi častých slov; zkratka nad hesly má slovník plošší (pokrytí top 10 kolem 0,14 proti 0,18–0,28) a zároveň míň jednorázových slov.
- Se všemi slovy sedí dvojice a trojice na Voynich A (296 a 32), ale návaznost slov je pak vidět (zisk medián 0,092).
- → co hesla nedávají, je tvar slovníku: Voynich má těžší hlavu (pár slov pořád dokola) i delší ocas (jednorázová slova) než zkratka. Vynechání běžných slov srazí návaznost, ale hlavu usekne.

## Popisky zodiaku jako číselná řada 1–30 (`scripts/zodiac_order.py`)
12 stránek, 294 popisků, prstence a pořadí po obvodu z přepisu. Každá míra proti týmž popiskům zamíchaným uvnitř stránky; kontrola: tytéž prstence popsané římskými číslicemi a latinskými číslovkami 1–30, s pětinou popisků nahrazenou jiným číslem, jednou se začátkem tam, kde ho má přepis, jednou s náhodným začátkem a směrem na každé stránce.

| míra | Voynich | zamícháno | odstup | kontroly (odstup) |
|---|---|---|---|---|
| popisek dvakrát na své stránce | 7 | 4,1 ± 1,8 | +1,6 sd | −9 až −11 sd (čísla se neopakují) |
| podíl popisků, které jsou na dvou a více stránkách | 8,9 % | | | 100 % |
| podobnost sousedů na prstenci | 0,335 | 0,325 ± 0,009 | +1,2 | +11 až +13 |
| podobnost na stejném místě dvou stránek | 0,283 | 0,281 ± 0,004 | +0,5 | +63 až +74 (známý začátek) |
| totéž při nejlepším posunu a směru | 0,338 | 0,339 ± 0,002 | −0,5 | +72 až +83 (i při neznámém začátku) |
| co říká místo o prvních dvou znacích (bity) | 0,386 | 0,410 ± 0,026 | −0,9 | +20 až +29 (známý začátek) |
| co říká místo o posledních dvou znacích | 0,463 | 0,470 ± 0,031 | −0,2 | +10 až +21 |
| střídání `ok` a `ot` po obvodu | 68 | 64,8 ± 4,9 | +0,7 | −5,5 až −7 (desítky jdou v blocích) |

- → popisky zodiaku nejsou číselná řada: ani stupně, ani dny, ani pořadí. Nic z toho, co by řada musela mít, tam není, a každou z těch věcí test na kontrole vidí desítkami směrodatných odchylek, i když nezná začátek a směr počítání.
- `ok`/`ot` nejsou desítky: střídají se jako při náhodném pořadí.
- popisky se na stránce opakují o něco víc než náhodou a mezi stránkami se skoro nesdílejí.
- vyloučeno není: jména (30 různých jmen na stránku, jiná na každé), nebo čísla psaná pokaždé jinak bez jakéhokoli systému.

