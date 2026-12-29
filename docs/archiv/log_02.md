## Dobové korpusy — `data/period/` (4 agenti) + `period_battery.py` → `period_results.txt`
- ~30 mil. slov, 24 jazykových skupin: arabština 3,5M (medicína), perština, hebrejština 2,2M (bez medicíny), judeo-arabština, řečtina (1 dílo), latina 0,65M (60 % medicína/astrologie), italština 1,1M (sever jen 29k veršů, benátština chybí), okcitánština 0,34M (OCR, jen verš+gramatika), katalánština 0,66M, kastilština 6,4M (OSTA, 2,3M medicína+herbáře), aragonština 3M, portugalština 1,3M (část modernizovaná), leónština, navarrština, judeo-kastilština (latinkou), aljamiado 1 soubor LATINKOU (arabským písmem nic použitelného), raná nová horní němčina 1,6M (ReF, diplomatická), střední horní němčina 0,58M (ReM), staročeština 1,07M (Vokabulář webový ÚJČ — JEN OSOBNÍ UŽITÍ, NEŠÍŘIT), střední angličtina 3,4M, střední francouzština 0,41M, střední holandština 1,25M, střední dolní němčina 1 dílo, polština 0,15M (OCR); maďarština nic (OCR nepoužitelné)
- vzorek 30k slov/jazyk, stejný díl z každého díla, kusy po 2000 slovech prostřídané; ſ, σ → s
- GRAFOVÉ PÁROVÁNÍ: Voynich B vs X ≈ ZAMÍCHANÝ Voynich B vs X u všech 24 jazyků (rozdíl ±0,02) → slovní graf Voynichu proti žádnému jazyku nic nevidí; „poměr k X vs X“ jen odráží pestrost pravopisu X (MHG 0,96, hebrejština 0,92 = artefakt) → jako určovač jazyka ZAHODIT
- OTISK (12 rysů): žádný prostý jazyk blíž než 0,305 (MHG), vzdálenost A–B 0,115; nejblíž H16 (bez samohlásek + půlka písmen 2 glyfy) u skoro všech jazyků 0,22–0,25 bez rozlišení → otisk vidí písmo, ne jazyk
- SHODA ZAKONČENÍ (k = 1, d = 1), NEJVÍC ROZLIŠUJÍCÍ:
  - vysoko: iberské 1,39–1,55, polština 1,53, staročeština 1,44, okcitánština 1,38, italština 1,36, semitské 1,23–1,28, řečtina 1,27
  - i BEZ SAMOHLÁSEK zůstává vysoko: iberské 1,33–1,49 (koncové -s/-r přežijí), staročeština 1,30, polština 1,40, okcitánština 1,26
  - nízko: germánské MHG/ENHG/MDU/MND 1,10–1,12, francouzština 1,17, latina 1,15, střední angličtina 0,98; italština bez samohlásek 1,08 / +koncové tvary 1,10 / H16 1,02 (italské koncovky jsou samohlásky → zmizí)
  - Voynich B 1,04 ∈ {germánské bez samohlásek, střední angličtina, italština/latina bez samohlásek}; Voynich A 1,14 ≈ latina 1,15, francouzština 1,17, germánské
  - → POKUD koncový glyf Voynichu nese skutečnou koncovku slova: vylučuje iberské jazyky, okcitánštinu, katalánštinu, staročeštinu, polštinu, arabštinu, hebrejštinu, řečtinu (v jakémkoli testovaném písmu); zbývá germánský jazyk, angličtina, francouzština, nebo italština/latina zapsaná bez samohlásek
  - výhrada: kdyby zakončení Voynichu nekódovala skutečné koncovky (razítko/výplň), test nic nevylučuje

## Je znak směs dvou písmen? (Bherzetovo „T“) — `split_test.py` — METODA SELHALA NA KALIBRACI
- model: okolí výskytu (1 vlevo + 1 vpravo, pak 2 + 2 uvnitř slova), 1 vs. 2 skryté „osobnosti“ (latentní třídy, EM), učeno na sudých, skórováno na lichých stránkách
- kalibrace italština/latina: skutečná písmena 512–2238 mbit (medián 978), uměle slité dvojice (n+r, e+o, c+t, m+n, b+p …) 352–1324 → slitá dvojice NEMÁ vyšší zisk než skutečné písmeno; čistota rozdělení 0,50–0,80 (0,5 = náhoda)
- → ze statistiky okolí nejde poznat, že jeden znak skrývá dvě písmena (skutečné písmeno je v různých slovech stejně „rozpolcené“); Voynich čísla (i nejvýš) proto nic neznamenají
- důsledek pro Bherzetův bod 4: dvě písmena téhož tvaru nerozliší ani obrázky, ani tahle statistika; rozlišit jde jen to, co se liší tvarem (agent glyfů)

## Nesou koncovky gramatiku? Řízení předchozím slovem — `ending_government.py`
- informace (mbit nad zamíchanými dvojicemi; podíl entropie znaku), kterou identita předchozího slova (top 50 + ostatní) nese o POSLEDNÍM / PRVNÍM znaku tohoto slova; a poslední znak → další slovo
- kontroly nad italštinou: razítko (koncovka losovaná) −2 mbit ✓; slovník (každé slovo pevná náhodná koncovka) 27 mbit / 0,9 %
- předchozí slovo → KONEC: románské 4–14 %, italština 4,4 %, střední angličtina 3,1 %, latina 2,2 %, staročeština 1,7 %, latina bez samohlásek 1,1 %, hebrejština 0,8 %, **Voynich A 0,6 %, B 0,6 %** (18 / 15 mbit) = pod všemi jazyky i pod kontrolou „slovník“ → koncovky Voynichu předchozí slovo neřídí
- předchozí slovo → ZAČÁTEK: **Voynich B 4,8 %** (mezi nejvyššími), A 2,1 %
- poměr začátek/konec: evropské jazyky ~0,5–1×; hebrejština 3,5×, judeo-arabština 3,6×, arabština 2,3×, kontrola slovník 2,9×; **Voynich A 3,5×, B 8×** → „semitský“ profil: závislost na předchozím slově přistává na začátku slova
- výklad (hypotéza): v hebrejském/arabském pravopisu se krátká funkční slova (a, v, ten, na: ve-, be-, ha-, le-, al-) píšou přilepená na začátek dalšího slova → testovat „evropský jazyk s přilepenými funkčními slovy“ (H17)
- výhrada: část začátkové závislosti u B je pravidlo -y → qo- (znak→znak), ne identita slova

## H17: přilepená funkční slova (hebrejský pravopis) — `glued.py` — FALSIFIED
- slova do 2 / 3 písmen přilepena na začátek dalšího slova, s/bez samohlásek (H14); italština, latina, kastilština, okcitánština, MHG, staročeština
- vzdálenost otisku od Voynichu B se ZHORŠÍ (italština H14 0,334 → glued ≤ 2 H14 0,392, ≤ 3 H14 0,487; totéž u všech jazyků)
- slova delší (5–8 glyfů vs. 4,38), rozptyl délek větší, hapaxy 0,72–0,89 (Voynich 0,66)
- poměr začátek/konec (řízení předchozím slovem) nejvýš 2,5 (Voynich B 7,7, A 3,3) → přilepené předpony se kombinují s čímkoli, silnou vazbu na předchozí slovo nevyrobí
- semitský profil hebrejštiny/arabštiny tedy není jen přilepenými slovy; Voynichova „začátková“ závislost zůstává hlavně pravidlo -y → qo-

## -m na konci řádku
- podíl slov na -m: konec řádku A 11,0 % / B 20,1 %, uprostřed 1,8 % / 0,6 % (6× / 33×); skoro vždy -am (B 85 %)
- záměna -m → -r/-l/-n/-y/-s nedává známá slova častěji než u kontroly (-m slova zevnitř řádku) → není poznat konkrétní zakončení, které -m nahrazuje
- co na konci řádku UBÝVÁ (B): -in −7,2 b., -y −6,2, -ar −3,9, -ol −2,3; přibývá -am +16,6, -om, -g → -am bere místo VÍCE zakončením
- (A): ubývá -ol −11,8, -or −7,4, -o −4,2; přibývá -am +6,3, -in +4,7, -g +3,3, -d, -om, -al
- `g` skoro výhradně na konci řádku (A 3,4 %, B 1,8 % vs. uprostřed 0,0–0,2 %)
- hypotéza: -am / -g = ZKRATKA NA KONCI ŘÁDKU (jako středověké zkracování při dorovnávání řádku: nosovka, -us značkou) — sedí s tím, že řádky vyplňují šířku

## -y → qo-: pravidlo hlásek na hranici (sandhi), ne gramatika
- co předpoví PRVNÍ znak slova: identita předchozího slova (top 50) vs. jen jeho poslední znak (mbit nad zamíchanými)
- poměr „poslední znak / celé slovo“: evropské a semitské jazyky 0,28–0,58 (rozhoduje, JAKÉ slovo předchází); stará čeština 0,92; **řečtina 1,37** (pravopisná pravidla na hranici slov: pohyblivé ν a elize — po -ν začíná další slovo samohláskou 44 %, po -ε 24 %; navíc polytonický přízvuk na konci slova závisí na tom, co následuje); **Voynich B 1,38, A 1,26**
- → vazba přes mezeru ve Voynichu je nesená znaky na hranici (jako sandhi / pravopisné spojování), ne vztah mezi slovy
- sedí s řádky: sandhi platí uvnitř úseku řeči a na pauze se přeruší → pravidlo neplatí přes konec řádku (lines.py) → čtení „řádek = úsek řeči / fráze“
- výhrada: top 50 slov nevidí vzácná slova, poslední znak má každé slovo; handicap je ale stejný pro všechny jazyky

## Směr vazby na hranici — `boundary_direction.py` + cílený test
- obecný test (uvnitř téhož typu slova, tip z hraničního znaku souseda, sudé/liché stránky, min. 5 pozorování): řečtina zpětně 3,6 % / dopředně 0,6 % (kalibrace ✓, pohyblivé ν je zpětné); Voynich B zpětně 2,8 % / dopředně 6,3 %; A ~0 / ~0; ostatní jazyky ±3 % (šum)
- cílený test, slova viděná s qo- i bez něj:
  - B: totéž slovo má qo- po -y v 52 % (n = 5376), jinak 17 % → 3,15× (DOPŘEDNĚ); jádro končí -y před qo- 85 % vs. 56 % → 1,52× (zpětně)
  - A: 27 % vs. 16 % → 1,68×; 52 % vs. 34 % → 1,55× (oba směry podobně)
- → v B se ZAČÁTEK slova mění podle konce předchozího (qo- se přidá po -y) — typ keltské mutace / italského zdvojení po určitých slovech (stará italština ho místy píše: a llui, e lla); v A symetrické
- kalibrace dopředného typu chybí (nemáme keltský text; velština mutuje podle identity slova, ne podle posledního písmene)

## H18: složený generátor ze všeho naměřeného — `composite.py` — NEPOMOHL
- italština (Boccaccio, úseky vět podle interpunkce): celé úseky na řádek; bez samohlásek + koncové tvary; koncová samohláska = společný znak Y; dopředné pravidlo QO- po samohlásce (p = 0,3 / 0,6, jinak p/4) jen uvnitř řádku; značka na začátku řádku (Y/S/D), zkratka M na konci; volná varianta K/T se setrvačností
- ověřené (stavební) rysy sedí: přes konec řádku 7,5 mbit (Voynich 4,4), uvnitř 150 (247), shoda koncovek 0,97 (1,04)
- NA NEPOUŽITÝCH RYSECH vzdálenost 0,41–0,50 = stejně jako prostá italština bez samohlásek (0,415); italština bez úprav 0,711, Voynich A 0,203
- nevysvětlené tvrdé jádro: informace na znak 1,89 (H18 2,5–2,8), rozptyl délky slova 1,54 (2,3), různá slova/všechna 0,19 (0,31–0,36), předchozí slovo → konec 0,6 % (2,3–3,0 %)
- → mechanismy na hranicích slov a řádků vysvětlují „tvar“, ne slovník: voynichovská slova jsou pravidelnější, méně pestrá a s předvídatelnějšími znaky, než dá jakýkoli zápis přirozeného slova, který jsme zkusili → chybí vrstva kódování SLOVA (pravidelný kód / slabikový zápis / nomenklátor?)

## H19: souhláskový skelet + společná koncová značka Y — `skeleton.py`
- nejdřív mřížka ztrátových zápisů (bez samohlásek, sloučení souhlásek do 6/10 skupin, zkrácení na 3–4 souhlásky): slučování souhlásek sníží informaci na znak na úroveň Voynichu (1,88), ale slovník se smrskne moc (různá slova/všechna 0,04–0,13 vs. 0,19, hapaxy 0,19–0,50 vs. 0,66) → homografie tudy NE
- ALE: italština jen bez samohlásek + koncová samohláska = jeden společný znak Y sedí na B ve 4 rysech najednou: rozptyl délek 1,55 (1,54), různá slova/všechna 0,18 (0,19), pevnost pozic 0,79 (0,80), hapaxy 0,56 (0,66); nesedí délka slova (3,3 vs. 4,4) a informace na znak (2,43 vs. 1,89)
- + část souhlásek jako pevná dvojice glyfů (0–60 %): prodlouží slova a sníží informaci na znak, ale ROZŠÍŘÍ rozptyl délek (1,8–2,9) → nejlepší MHG 20 % náhodných dvojic 0,245 (H16 dřív 0,22) — průlom ne
- klíčový rys: slova dlouhá a skoro stejně dlouhá — rozptyl/průměr délky Voynich 0,35 (A 0,38), zápisy přirozených slov 0,5–0,6
- předpona vs. délka zbytku slova (B): qo- u zbytku 3–5 glyfů 17–23 %, u 6–8 glyfů 4–8 % → dlouhá slova předponu nedostávají (strop délky ~7–8 glyfů); krátká se ale předponou nedoplňují (qo- u 1glyfového zbytku 11 %)

## Abeceda z obrázků — milník 1 (agent + dokončení) — `scripts/glyphs/`, `glyph_results.md`
- 28 skenů v plném rozlišení (`data/scans/`), linka segmentace → zarovnání s ZL3b → rozdělení slov na glyfy (HMM) → výřezy → shlukování; 4026 výřezů, 15 štítků, skoro vše písař 3 (recepty)
- kalibrace na uměle vykresleném textu se známými písmeny: Voynich se chová jako text z různých písmen s ~25–40 % chybných štítků; žádná dvojice EVA neklesla k 0,5 → EVA v tomto rozlišení nic nerozlišuje zbytečně
- k/t, ch/sh: tvarem různé (AUC 0,78–0,89 / 0,88–0,96), chováním stejné → „dva tvary, jedno písmeno“ (varianta ruky) potvrzeno kombinací tvar + chování
- čištění podle šířky výřezu zvedá 5-NN 0,57 → 0,69, párování 1:1 0,33 → 0,44; výjimka a/o: oddělitelnost s čištěním KLESÁ 0,87 → 0,79 (ve stejném okolí 0,69) → po prohlídce náhledů nejspíš artefakt řezání (výřezy o chytají tah sousedního glyfu, o + čárka ≈ a)
- slabiny: rozdělení slova na glyfy (koš výřezů přes 2–3 glyfy), slabé rysy, skoro jen písař 3, kalibrace jen na vykresleném písmu

## Jsou „písmena“ Voynichu skupiny glyfů? — `chunks.py` — rozvláčná záměna písmen NE
- rozřezání slov postupným slučováním nejčastějších dvojic (BPE); MDL jako stopka SELHAL (slučuje až k celým slovům: 131 jednotek, F1 0,62) → stopka na velikosti abecedy 25 / 30 / 35
- kalibrace: italština rozvláčnou šifrou (43 písmen → pevné skupiny 1–3 glyfů z 12): při 30 jednotkách F1 hranic 0,92 a otisk se VRÁTÍ k italštině (bity/jednotka 3,11 vs. 3,14; délka 4,79 vs. 4,54; rozptyl 2,82 vs. 2,60)
- Voynich B po rozřezání: 25 j. = holé glyfy (1,89 / 4,38 / 1,54); 30 j. 2,27 bitu / 3,28 j. na slovo / rozptyl 1,27; 35 j. 2,57 / 2,72 / 1,05 (A obdobně: 2,52–2,75 / 2,74–3,11 / 1,25–1,30)
- jednotky: e, o, ok, l, y, che, dy, a, r, q, ain, k, ch, d … / y, che, dy, o, ain, k, e, qok, ch, ok, d, ol, ee, ar …
- → po správném rozřezání by rozvláčná šifra ukázala přirozená písmena; Voynich zůstává daleko (málo bitů, krátká a stejně dlouhá slova) → omezení je na úrovni SLOVA (šablona / sloty), ne kódování jednotlivých písmen

## Samo-citace (Timm & Schinner 2020) — `self_citation.py` — NEVYLOUČENA, ale nevysvětlí hranice slov
- „skoro dvojče“ (1 editace) mezi posledními 5 slovy, pozorované / zamíchané na stránce: Voynich A 1,18×, B 1,14× (přesné opakování 1,32 / 1,24); jazyky 0,87–1,38 (nejvýš hebrejština 1,38, arabština 1,26 — kořenová stavba slov); zápis bez samohlásek ~1,0
- generátor „opiš jedno z posledních N slov + 0–2 náhodné změny“: N = 20 → 2,3–2,7×; N = 100 → 1,17× (= Voynich); N = 400 → ~1,0 → test dvojčat sám samo-citaci z posledních ~10 řádků NEVYLOUČÍ
- můj generátor mění slova náhodně a rozbije jejich stavbu (bity 3,6, různá slova/všechna ≥ 0,52) → tyhle rysy jako argument proti Timmovi nepoužívat (jeho změny jsou šetrnější, z paměti, neověřeno)
- tvrdý rozdíl: vazba přes mezeru — opisovací generátor 0,03–0,05, Voynich B 0,24; opisování samo nevyrobí pravidlo -y → qo- (platí i u hapaxů, jen uvnitř řádku, dopředným směrem)

## Soustava „mutací“ na začátku slova (uvnitř téhož jádra)
- jádra viděná s více začátky (qo-, o-, ch-, d-, y-, s-, holé); tabulka konec předchozího slova × začátek, buňka = pozorováno / očekáváno při nezávislosti
- UVNITŘ ŘÁDKU, B (17 361 dvojic):
  - po -y: qo- 1,69×, s- 1,52×, d- 1,28×; ch- 0,64×
  - po -n (-ain): ch- 1,63×, o- 1,44×; qo- 0,39×
  - po -r: holé 1,42×; qo- 0,28×, d- 0,32×, s- 0,26×
  - po -l: ch- 1,39×, holé 1,22×; qo- 0,46×
  - po -s: holé 2,22×; qo- 0,22×, d- 0,09×
  - po -o: holé 2,26×, d- 2,01×; o-/ch- ~0,4×
- A uvnitř řádku: stejná znaménka, slabší (po -y qo- 1,58×, po -s qo- 0,19×, po -o holé 1,78×, po -r qo- 0,52×)
- PŘES KONEC ŘÁDKU: tabulka plochá (bez systému, malé počty); začátky řádku mají vlastní rozložení (B: d- 21 %, s- 16 %, y- 15 %, qo- 15 % — značka začátku řádku)
- → celá soustava střídání začátku slova podle konce předchozího, platná jen uvnitř řádku = hláskové spojování (sandhi / mutace) uvnitř úseku řeči; „řádek po -m“ z ploché tabulky byl jen konec řádku
- literatura: oblibenost y|q na hranici slov je známá („Glyph combinations across word breaks in the Voynich manuscript“, academia.edu); tabulka uvnitř téhož jádra s kontrolou přes konec řádku — nově podle mě, NEOVĚŘENO
- odříznutí spuštěných předpon (qo-/d-/s- po -y, o-/ch- po -n …; B 7020×): KRUHOVÝ test — odříznutí podle předchozího slova samo vyrobí vazbu (bnd_mi 0,24 → 0,36, sousedé 177 → 214; náhodné odříznutí 0,16 / 126); čisté je jen: různá slova/všechna beze změny (0,19) → sloučení qokedy + kedy slovník nezmenší

## Kde ve slově sedí informace o sousedovi
- vazba mezi sousedními slovy (mbit nad zamíchanými, top 50 + ostatní), zvlášť pro celé slovo / začátek / jádro / konec (u jazyků první písmeno / prostředek / poslední písmeno); stejné dvojice ve všech sloupcích
- Voynich B: slovo 113, začátek 13, jádro 113, konec 12; A: 47 / 7 / 100 / 20
- jazyky, jádro: italština 94, latina 27, kastilština 149, MHG 84, staročeština 52, střední angličtina 126, hebrejština 45, arabština 100
- jazyky, konec: italština 121, latina 43, kastilština 196, MHG 60, staročeština 172, střední angličtina 44, hebrejština 33, arabština 49
- → jádra Voynichu nesou sousední vazbu jako kmeny přirozených slov; konce skoro nic (nejméně ze všech) → smysl v jádrech, konce ozdoba/výplň/zkratka; sedí se „skutečný text“ a s tím, že koncovky nejsou gramatika

## Kalibrace sandhi na psaném zdvojení staré italštiny
- dobové italské texty: psané zdvojení počáteční souhlásky (a llui) jen v Anonimo Romano (Cronica, římský dialekt, 14. stol.) 0,64 % slov a Novellino 0,43 %; ostatní ~0 (normalizované edice?)
- Anonimo Romano, jádra viděná se zdvojením i bez (5748 výskytů, 388 zdvojených): identita předchozího slova 222 mbit, jeho poslední písmeno 80 mbit → poměr 0,36 (spouští konkrétní slova: e, che, sì; po -e zdvojeno jen 17 %)
- Voynich: poměr 1,3–1,4 (spouští poslední znak, ne slovo) — jako řecká pravopisná pravidla (1,37)
- → Voynichova soustava na hranici NENÍ lexikálně spouštěné zdvojení italského typu; je řízená tvarem/zvukem posledního znaku (fonologické/pravopisné pravidlo)

## Soustava na hranici podle písařů a sekcí
- klíčové buňky (u jader s více začátky, uvnitř řádku, pozorováno/očekáváno):
  - písař 2 (B, lázně): y→qo 1,64 · n→qo 0,27 · r→qo 0,25 · s→qo 0,17 · n→ch 1,63 · y→ch 0,59 · s→holé 2,46 · o→holé 2,20 · y→d 1,22
  - písař 3 (B, recepty): 1,73 · 0,47 · 0,31 · 0,33 · 1,63 · 0,65 · 2,18 · 2,15 · 1,23
  - písař 1 (A, herbář): 1,60 · **1,05** · 0,54 · 0,19 · **1,02** · 0,72 · 1,37 · 1,77 · 1,12
  - sekce B (lázně), S (hvězdy/recepty), H v B: stejný obraz; H v A: jako písař 1
- → soustava nezávisí na písaři (písaři 2 a 3 skoro totožní) → patří k systému zápisu/jazyka, ne ke zvyku ruky
- → A a B se liší v JEDINÉM řádku: po -n (-ain/-aiin) v B o-/ch- a potlačené qo-, v A neutrální → Currierovy „jazyky“ se tu chovají jako dvě nářečí jednoho pravidla spojování, ne jako dvě šifry

## Značka na začátku řádku závisí na jádru
- co následuje po prvním znaku, začátek řádku vs. slova uvnitř řádku se stejným prvním znakem (B / A):
  - y-: začátek k 45 %, ch 48 % | uvnitř k 81 %, ch 5 % (A: 40/43 vs. 80/4)
  - d-: začátek a 54 %, ch 38 % | uvnitř a 80 %, ch 5 % (A: 45/39 vs. 71/10)
  - s-: začátek a 51 %, o 40 % | uvnitř a 63 %, o 24 %
  - o-: začátek k 45 %, l 25 % | uvnitř k 68 %, l 16 %
- → začátky řádků = obyčejná slova (chedy…) s předsazeným y-/d-/s-/o-; volba značky podle prvního znaku jádra: ch → y/d, k → y/o, a → d/s, o → s
- jednotný popis (hypotéza): qo-, o-, ch-, d-, y-, s-, holé = tvary jedné sady počátečních střídnic; vybírá je levý kontext (konec předchozího slova uvnitř řádku, nebo pauza na začátku řádku), u pauzy navíc první znak jádra — jako keltské mutace / předsazené hlásky po pauze

## Určení jazyka podle chování slov (nezávislé na pravopisu) — `word_typology.py`
- rysy: pokrytí 10 / 100 nejčastějších slov, různá slova/všechna, hapaxy, vazba sousedů a její pokles se vzdáleností, shlukování opakovaných slov
- kalibrace (půlky 24 jazyků): 33/48 najde svou druhou půlku; chyby skoro jen uvnitř iberské rodiny → RODINU pozná; vzdálenost půlek téhož jazyka medián 1,0, nejbližší jiný jazyk 1,3
- jádra (bez předpony a posledního znaku) se slijí moc (top 10 pokryje 40–46 %) → zahozeno
- Voynich od všeho 2,0–2,9 (dál než jsou od sebe dva různé jazyky) → přesná shoda s žádným jazykem
- top 10 slov pokryje 20–23 % = jazyky s mnoha malými slovy a málem koncovek (italština 0,20, francouzština a kastilština 0,24, střední angličtina 0,24); latina 0,16, stará čeština 0,17, semitské 0,08–0,13; bez samohlásek roste (italština 0,20 → 0,28, MHG 0,15 → 0,21, latina jen 0,17)
- pořadí nejbližších se mezi půlkami Voynichu MĚNÍ: B 1. půlka okcitánština bez samohlásek 1,99, italština bez samohlásek 2,31, střední dolní němčina, francouzština; B 2. půlka dolní němčina 2,75, okcitánština bez samohlásek, řečtina; A 1. půlka dolní němčina, francouzština, portugalština, okcitánština; A 2. půlka řečtina, raná nová horní němčina bez samohlásek, okcitánština
- STABILNÍ jen: blízko západoevropské jazyky s málem koncovek (okcitánština, francouzština, italština bez samohlásek, dolní němčina); vždy nejdál arabština, hebrejština, iberské bez samohlásek; latina ani slovanské jazyky nikdy nahoře
- dolní němčina = 1 dílo (Sedm mudrců) → nespolehlivé

## OPRAVA: slovo nese plnou informaci, ne polovinu
- entropie slov (četnosti slov, 20k tokenů): Voynich B 8,91, A 9,11 bitu/slovo; jazyky 8,3–11,3 (nejblíž: francouzština 9,12, italština bez samohlásek 9,08, kastilština bez samohlásek 9,13, okcitánština bez samohlásek 9,26, dolní němčina 9,01; latina 11,1, stará čeština 10,6, hebrejština 11,3, arabština 11,3)
- staré tvrzení „~½ informace na slovo“ (bity/znak × délka) bylo ŠPATNĚ: ten odhad u jazyků přestřelí skoro 2× (16–20 místo 9–11), protože model „znak podle předchozího znaku“ jejich slova popíše špatně
- nový přesný rys: poměr (bity/znak × (délka+1)) / entropie slov = Voynich B 1,14, A 1,17; jazyky 1,6–2,0; zápisy bez samohlásek 1,2–1,5 → voynichovská slova jsou skoro úplně popsaná pravidlem „který znak smí následovat po kterém“ (šablona / konečný automat), přirozená slova potřebují delší kontext
- → nízká informace na znak = rozvláčný, pravidelný zápis, ne ztráta obsahu; množství informace na slovo sedí na západoevropské jazyky s málem koncovek, případně zapsané bez samohlásek

## Zipfův zákon zkracování a kde je identita slova
- nejčastějších 20 slov: průměrná délka / průměr všech tokenů — jazyky (24, i bez samohlásek) 0,44–0,67; Voynich A 0,70; **Voynich B 0,96** (= náhodný kódový slovník 0,97); korelace log četnost × délka: jazyky −0,24 až −0,42, Voynich −0,23, kódový slovník 0,02
- jádra (bez qo-/o-/q- a koncové části edy/eedy/dy/ey/eey/y/ain/aiin/ol/ar/or/al/am/n/l/r): jádra 20 nejčastějších slov 0,84 (B) / 0,95 (A) glyfu vs. ostatní 2,25 / 2,44; 16–20 % tokenů častých slov má jádro prázdné; korelace četnost × délka na jádrech −0,39 (= jazyky) → Zipf platí NA JÁDRECH, šablona (předpona + koncovka) krátká častá jádra vycpává → vysvětluje i úzký rozptyl délek slov; kódový slovník NE
- nejčastější jádra B: k 22,4 % (!), ∅ 10,9 %, ch 10,7 %, d 4,5 %; A: ch 11,1 %, d 9,6 %, k 8,9 %, ∅ 7,1 % → „k“ (gallows) nejspíš část šablony, ne slovo
- podobnost okolí (PPMI, levý + pravý soused), stejné jádro / stejná koncovka / nic: italština 0,090 / 0,057 / 0,043; latina 0,068 / 0,046 / 0,039; staročeština 0,072 / 0,044 / 0,035; Voynich B 0,124 / 0,093 / 0,072; A 0,089 / 0,074 / 0,064 → jako v jazycích: roli nese hlavně jádro, koncovka o něco méně (B 1,29× nad nic vs. italština 1,33×)
- ZPŘESNĚNÍ: koncovky nejsou „jen ozdoba“ — nesou něco o druhu slova, ale ne shodu ani řízení mezi sousedy

## Slovosled: hledí častá slova dopředu, nebo dozadu?
- 20 nejčastějších slov: informace o NÁSLEDUJÍCÍM vs. PŘEDCHOZÍM slově (mbit nad zamíchanými), podíl „dopředu“
- kalibrace: románské 0,57–0,63 (italština 0,62, kastilština 0,60, okcitánština 0,58, portugalština 0,57; členy a předložky před slovem); staročeština 0,57, polština 0,54; francouzština, střední angličtina, holandština 0,54–0,55; MHG 0,52, ENHG 0,49, latina 0,50; hebrejština 0,50, arabština 0,48, perština 0,50 (semitské členy/předložky jsou přilepené, ne samostatná slova)
- Voynich B 0,48 (uvnitř řádků, i po odříznutí qo-/o-/q-/d-/y-/s- beze změny) → vyrovnané jako latina/němčina/semitské; Voynich A 0,56–0,58 → jako románské/slovanské
- výhrada: nejčastější „slova“ B jsou obměny jádra k (kain, kedy, keedy, kar, kal) → nejspíš ne funkční slova; A a B se tu liší víc než v ostatních testech

## Je první slovo stránky herbáře jméno rostliny? — NE
- první slovo stránky po odříznutí zdobného p/k (EVA p/f/k/t): opakování na téže stránce vs. očekávané z celkové četnosti
- herbář (128 stran): 1. slovo ×1,8 (opakuje se na 30/128 stranách), 2. slovo ×2,9, 3. slovo ×2,5 → první slovo se neopakuje víc než jiná slova
- po odříznutí značky jsou to běžná slova: pchol → chol, kchor → chor, pol → ol, por → or, kchody → chody
- lázně: pchedy → chedy ×20, kchedy → chedy ×31 (nejčastější slova sekce); farmacie ×3,8 u 16 stran (málo)
- → „jméno rostliny na začátku stránky, které se pak opakuje“ nesedí; začátek odstavce = zdobná iniciála + obyčejné slovo

## Gallows jako značka ano/ne — bez rytmu
- B 53 % slov s gallows, A 46 %; sousedé stejně (oba/žádný) B 0,541 vs. zamíchané v řádku 0,526 ± 0,003 (mírné shlukování, trojice GGG 1,32×), A 0,517 vs. 0,519 (nic)
- podle pozice v řádku: B první 50 %, druhé 45 %, uvnitř 55–57 %, poslední 43 % (A obdobně nižší na 2. a posledním místě)
- → žádné střídání (přízvuk/rytmus ne), jen mírná setrvačnost; slepá ulička

## Jsou A a B dva jazyky? (otisk chování slov)
- vzdálenost (průměr přes páry půlek): Voynich A půlka–půlka 2,66 (!), B půlka–půlka 1,29, jazyky medián 0,97
- známé páry: MHG–ENHG (dvě vrstvy) 1,84; kastilština–aragonština 1,30, –navarrština 2,20, –portugalština 2,26; katalánština–okcitánština 2,82; italština–kastilština 2,75; staročeština–polština 2,48; italština–MHG 2,78; latina–italština 3,64; hebrejština–arabština 3,94; latina–arabština 3,89
- **Voynich A–B 2,00** = mezi „dvě vrstvy jazyka“ a „blízcí příbuzní“, ale MENŠÍ než kolísání uvnitř samotného A (2,66; herbář vs. farmacie?) → A a B nejsou prokazatelně dva jazyky; sedí na jeden jazyk / dvě nářečí (souhlasí se soustavou na hranici: liší se jedním pravidlem)

## Sada faktů jako testy (nápad RemoteFox) — `scripts/facts.py`, `tests/test_facts.py`
- 13 faktů o Voynichu B s tolerancemi: bity/znak, pevnost pozic, rozptyl délek, hapaxy, různá slova/všechna, vazba přes mezeru, shoda koncovek, vazba uvnitř řádku, vazba přes konec řádku (jen uvnitř odstavce), poslední znak vs. slovo jako prediktor, Zipfův poměr top 20, entropie slov, pokrytí top 10
- obě půlky Voynichu B 13/13, italština 2/13; pytest 3/3 zelené (`uv run pytest tests`)
- skóre dosavadních hypotéz: Voynich A 8/13; italština bez samohlásek 5; okcitánština bez samohlásek 6; skelet + Y (H19) 5; MHG H19 5; složený H18 6

## H20: generátor podle šablony slova — `scripts/h20.py` — 10/13
- italština (Boccaccio, úseky vět na řádek): jádro = souhlásky slova (prázdné → výplňové gallows k), koncovka z malé sady, předpona podle konce předchozího slova uvnitř řádku (po y → qo, po n → o), značka na začátku řádku, zkratka am na konci
- koncovka podle koncové hlásky 6–7/13; koncovka jen ve 2 hrubých třídách 9/13; + jádro zkrácené na 2–3 souhlásky (první + poslední) 10/13 (bity/znak 1,74–1,95 ✓, Zipfův poměr 0,83–0,90 ✓, vazba uvnitř řádku ✓, přes konec řádku ✓, poslední znak jako prediktor ✓)
- mezi nejčastějšími slovy generátoru vznikají voynichovské tvary: kedy, kain, qokedy, qokain, okain
- neplní najednou: hapaxy (0,3–0,57 vs. 0,66), rozptyl délek (0,9–1,17 vs. 1,54), pokrytí top 10 (0,13–0,19 vs. 0,24 — slabší qo- zvedne pokrytí, ale zabije vazbu uvnitř řádku) → Voynichova jádra jsou krátká, ale HUSTÁ (rozlišují hodně na malém prostoru: ckh, cth, řady e); prosté zkrácení skeletu to nenapodobí
- význam: takový systém STAČÍ na většinu faktů; neprokazuje, že je to ten pravý

## Pokusy o rozluštění jader
### 3. 10. 20:48 · Grafové párování jader se slovy — `core_matching.py` — METODA NEFUNGUJE ani na kalibraci
- kalibrace: jádra z H20 (italština, 1. půlka) vs. slova italštiny (2. půlka): podobnost 0,421 vs. zamíchaná 0,413, správně spárováno 0/50 → ztrátové jádro (víc slov → jedno jádro) rozbije graf slov; párování slovo-na-slovo je u takového zápisu principiálně bez šance
- Voynich jádra vs. 10 jazyků: reálná − zamíchaná −0,012 až +0,008 (nic)

### 3. 10. 20:48 · Záměna znaků jader za souhlásky — `core_cipher.py`
- řešič: horolezec se záměnou 1:1 (znak jádra → souhláska), model = dvojice souhlásek ve skeletech jazyka; mnoho-na-jednu SELHALO (vše → jedna souhláska), opraveno
- kalibrace: H20 italština s přejmenovanými znaky → 100 % znaků vráceno správně, zisk 0,59 bitu/znak nad zamíchanými
- Voynich: zisk B 0,08–0,22, A 0,10–0,31 (italština 0,31 u A; katalánština, MHG, staročeština, kastilština, italština ~0,20–0,22 u B; latina a okcitánština nejníž) — o dost menší než kalibrace a jazyky se neliší
- podíl rozluštěných jader, která jsou platný skelet jazyka: reálná 68–84 %, ZAMÍCHANÁ STEJNĚ (±3 %) → krátké skelety pokrývají skoro všechny kombinace, test nerozlišuje
- „čtení“ vypadá lákavě (italština: l, d, dl, s, lr ≈ la, di, del, se, loro), ale kastilština i latina dají stejně „dobré“ čtení → shoda četností, ne rozluštění
- ZEĎ: pokud Voynich zapisuje slova ztrátově krátkým jádrem (vše tomu nasvědčuje), text sám nemá dost informace na jednoznačné rozluštění — tatáž jádra jdou „přečíst“ v mnoha jazycích; potřebovali bychom delší kontext / záchytné body (popisky s jistou identifikací, dvojjazyčný kus)

## Severoitalské a okcitánské korpusy (agent) + nové určení jazyka
- staženo (MANIFEST_candidates.md): benátština 461k slov (Tristano veneto, Milione VB, Navigatio Brendani, Barbaro 1453 …), lombardština/severní 169k (janovská próza, Bonvesin, Alione — verš, OCR), francouzsko-italština 83k (Prise de Pampelune, Macaire — verš, OCR šum), okcitánština +494k (Las vertutz de las herbas ×4, Thesaur de pauvres, receptáře, Legenda aurea, NZ z Lyonu, Thalamus); italská medicína 81k (Rusio, Moisè — OCR); lombardská próza, OVI, Biblioteca Italiana nedostupné
- entropie slov: benátština 9,57, lombardština 9,51, severní 9,37, francouzsko-italština 9,73, okcitánština 9,68; bez samohlásek 8,36–9,01 (Voynich 8,9–9,1)
- typologie (chování slov): u VŠECH čtyř půlek Voynichu na 1. místě francouzsko-italština (A 2,86 / 2,19, B 2,07 / 2,17) — ALE:
- kontrola žánru: kastilské verše 1,60 a okcitánské verše 1,54 jsou u B1 ještě blíž; próza téhož jazyka daleko (benátská próza 3,5–4,8, okcitánská 4,2–5,4) → francouzsko-italština vyhrála jako VERŠ, ne jako jazyk; hlavní rys: slova se neshlukují podle tématu (Voynich 1,05, verše ~1,0, próza 1,2–1,3)
- řádek = verš? NE: poslední řádek odstavce je ve všech sekcích kratší (0,56–0,71 ostatních), verše mají řádky stejné (Berceo cv 0,09, Flamenca 0,15, benátská legenda 0,12) → rozložení prózy v odstavcích
- → typologie chování slov je silně ovlivněná žánrem; Voynich se chová „neprózovitě“ (jako verš nebo formulový text / seznam, např. recepty), určení jazyka touhle cestou tím padá

## Stejný žánr: Voynich vs. lékařské texty — NESTABILNÍ
- lékařské skupiny (próza): kastilská 557k, latinská 144k, okcitánská 64k, staročeská 190k, ENHG 95k, střední angličtina 128k, arabská 320k, italská 63k (OCR, veterinární); vše + bez samohlásek; 5000 slov na půlku kvůli velikosti sekcí Voynichu (herbář A 7967 slov, recepty B 10 836, lázně B 6240, herbář B 3462)
- recepty B 1. půlka: staročeská medicína bez samohlásek 2,67; 2. půlka: ENHG medicína 1,89 → pořadí se mezi půlkami mění; vzdálenosti ~2× kolísání uvnitř skupiny (1,27)
- → typologie chování slov na malých vzorcích nestačí; cesta k určení jazyka přes chování slov VYČERPÁNA (žánr ji zkresluje, stejný žánr je na Voynichu moc malý)

## Robustnost vůči nejistým mezerám (`,` v ZL3b)
- jisté mezery (.) samotné: B qo po -y 32 % vs. 8 % (×3,95), A ×2,02; vazba poslední→první znak 210 / 101 mbit
- nejisté mezery (,): vazba znaků 559 / 489 mbit (jako uvnitř slova), qo- za nimi skoro nikdy (1–11 %) → souhlasí s Rozanova & Temerev 2026: nejisté mezery = spoje uvnitř slova
- slova dělená JEN na jistých mezerách: B qo po -y ×3,88, poslední znak / slovo jako prediktor 1,49 (dřív 1,38); A ×1,95 / 1,34
- → soustava na hranici stojí na skutečných mezerách, není artefakt nejistých mezer

## qo-/o- jen u jader na gallows: vkládání hlásky na hranici
- 97 % (B) / 90 % (A) výskytů s qo- má jádro viděné i bez qo- → qo- není pevná součást slova
- qo- se lepí jen na jádra začínající gallows k (keedy 59 %, key 57 %, kedy 52 %, kain 50 %); jádra na ch NIKDY (0 %)
- jádra na ch: 99–100 % holé ch… po jakémkoli konci (uvnitř řádku); na začátku řádku 85–90 % ch, 8–14 % och
- jádra na k, podíl k / ok / qok podle konce předchozího slova (B, uvnitř řádku): po -y 12/29/59 %; po -n 3/74/23; po -r 9/70/20; po -s 11/62/27; po -l 42/33/24; po -o 53/16/31; začátek řádku 44/17/39
- A: po -y 37/30/33 (bez preference); po -n 9/57/34; po -r 10/66/24; po -s 5/84/11; po -o 71/12/17; po -l 21/51/28
- → po souhláskovém konci (n, r, s) se před k vkládá o- (jako pomocná samohláska mezi souhlásky); po -o se nevkládá (holé k, bez zdvojení samohlásky); po -y qo- (jen B) → chová se jako fonologické vkládání hlásky v souvislé řeči (epenteze / vyhýbání se hiátu), omezené na jádra na gallows
- podíl předpony podle prvního znaku jádra (B / A): k 83 % / 70 %; e 73 / 63; l 48 / 76; p 48 / 44; ckh 49 / 17; r 33 / —; d 12 / 8; a 6 / 21; s 2 / 4; y 1 / 3; ch 1 / 2
- → dvě třídy: předponu dostávají jádra na k (gallows), l, r, p, e; nikdy jádra na ch, d, s, y, a → hypotéza: ch/d/s/y/a se chovají jako „samohláskové“ začátky (pomocná samohláska není potřeba), k/l/r/p jako souhláskové
- H20 s pravidlem „vkládání hlásky“ (předponu jen jádra na p/t/c/b/g/l/r/q/k, podoba podle tabulky jader na k u B): pokrytí top 10 0,18 ✓, různá slova/všechna 0,20–0,24 ✓, ale vazba přes mezeru 0,10 (potřeba ≥ 0,15) a uvnitř řádku 83 mbit (≥ 150) → 9/13; bez něj 10/13 → ve Voynichu vazbu nedělá jen vkládání, ale i to, jaké DRUHY jader chodí po jakých koncovkách (po -ain hodně jader na ch); ladění generátoru ukončeno (klesající výnos)

## Nepovinné mezery u krátkých kousků + vazba mezi dlouhými slovy
- konec předchozího slova → druh následujícího jádra (bez předpony): B 131 mbit, A 67; po -ain jádra na ch 1,61×, po -r/-s jádra na a 3,4× / 5,5×
- to druhé = krátká „slova bez jádra“ (ain, ar, al, air, am) po s/or/ar/r: or ain 64×, s ain 41×, ar ain 36×, r ain 31×
- tentýž řetězec psaný dohromady i zvlášť (B): sain 142 vs. s ain 41; rain 81 vs. r ain 31; olain 45 vs. ol ain 13; orain 37 vs. or ain 64; sar 51 vs. s ar 9 → u krátkých kousků je mezera NEPOVINNÁ, i „jistá“ (souhlasí s Rozanova & Temerev)
- vazba poslední → první znak podle délky slov (bity): B všechna 0,247 / obě ≥ 4 glyfy 0,160 / ≥ 5 0,121; A 0,138 / 0,071 / 0,068; qo po -y B ×4,28 / ×3,06 / ×2,44
- kalibrace, slova ≥ 5 písmen: italština 0,025, latina 0,013, MHG 0,044, okcitánština 0,054 (bez samohlásek podobně, 0,006–0,059)
- → asi polovina vazby přes mezeru = kolísání mezer mezi krátkými kousky; zbytek je skutečný a 2–5× silnější než v jazycích

## Popisky: výchozí tvar jader na k
- jednoslovné popisky s jádrem na k (348): k 6 %, ok 92 %, qok 2 %; podle sekcí: zodiak 99 % ok (n = 136), farmacie 88 %, lázně 92 %, kosmologie 95 %, astro 91 %
- v textu se podoba mění podle konce předchozího slova (po -y qok 59 %, po -n/-r ok 70–74 %, po -o k 53 %); začátek řádku k 44 / ok 17 / qok 39 % → začátek řádku ≠ osamocené slovo
- → osamocené slovo má stálý výchozí tvar ok-, v souvislém textu se mění = chování hláskového spojování (izolovaný tvar + kontextové varianty); alternativa: o- jako značka jména / člen v popiscích — zatím nerozlišeno
- ROZHODNUTÍ (popisky vs. text, podíl o- podle prvního znaku jádra): popisky k 93 %, p 97 %, ckh 100 %, e 86 %, l 79 %, r 69 % | ch 9 %, d 13 %, s 20 %, a 17 %, y 3 %; text (ne začátek řádku) k 40 % (+ qo 42 %), l 40, r 32, p 46 | ch 0, d 7, s 3, a 3, y 0
- → o- dostává v popiscích stejná třída jader jako v textu → HLÁSKOVÉ pravidlo, ne obecná značka jména (slabá složka „jméno“ možná: ch/d/s v popiscích 9–20 % vs. text 0–7 %)
- soudržný popis (hypotéza): o = pomocná samohláska před jádry třídy k/l/r/p/e; přítomná samostatně a po souhlásce (n, r, s), vypadá po -o, po -y se mění na qo; ch/d/s/a/y na začátku se chovají jako „samohláskové“ začátky

## Obdoba ve staré toskánštině: psaná prostesi (i- před s + souhláska)
- dobové toskánské texty + Boccaccio (1,28M slov): 251 kmenů s+C viděných s i- i bez, 749 tokenů s i- (istato, iscienzia, istoria, ispazio, ispesso …)
- podíl tvaru s i- podle posledního písmene předchozího slova: po samohlásce 5,4 % (n = 9180), po -n 50 %, po -r 51 %, po -d 91 %, po -l 9 %, jiné souhlásky 6 %
- Voynich B, jádra na k, podíl ok-: po -n 74 %, po -r 70 %, po -s 62 %, po -o 16 % (holé k 53 %), po -l 33 %
- benátština: prostesi skoro nepíše (4 kmeny, 6 tokenů / 460k); janovština zkreslená zájmenem ista
- → SHODA TYPU PRAVIDLA: pomocná samohláska po souhláskovém konci, po samohlásce vypadá, jen před určitou třídou začátků — psaná obdoba v toskánštině 14. stol.
- výhrady: Voynich u mnohem větší třídy (k/l/r/p/e, ~40 % výskytů vs. italské s+C), Voynich má navíc qo- po -y (italština nemá), třída k/l/r/p ≠ nutně s+C → paralela, ne určení jazyka
- KONTROLA OSTATNÍCH JAZYKŮ (i-/e- + s + souhláska, podíl tvaru se samohláskou po souhlásce / po samohlásce): italština 54,6 % / 9,7 % (5,6×); okcitánština 90,8 / 77,9 (1,2×); aragonština 73,3 / 71,8; katalánština 29,7 / 28,1; portugalština 94,0 / 91,8; kastilština 96,5 / 97,3; latina 92,7 / 85,2; francouzština málo dat
- → kontextově podmíněnou pomocnou samohlásku PÍŠE z testovaných jazyků jen ITALŠTINA (v iberských jazycích je e- trvalou součástí slova); Voynich o- před jádry na k: po souhlásce 62–74 %, po -o 16 % (~4×) = italský typ
- stále paralela typu pravidla (jiná třída začátků, qo- po -y bez obdoby), ale první typologický rys, který mezi románskými jazyky ukazuje konkrétně na italštinu
- KDO SPOUŠTÍ: italské i- z třetiny 4 funkční slova (per 11 %, in 9 %, con 6 %, non 5 %; top 5 = 34 %) → lexikálně soustředěné; Voynich ok-/qok- po libovolném slově se správnou koncovkou (top 5 předchůdců jen 13–25 %: ain, okain, qokain, chedy, dain …) → obecné hláskové pravidlo
- → italská obdoba sedí v PODMÍNKÁCH (souhláska před, třída začátku, vypadnutí po samohlásce), ne v rozsahu: Voynich zapisuje spojování obecně, jako fonetický zápis souvislé řeči; italský pravopis jen po několika předložkách
- SPEKULACE (neověřeno, zapsáno jen jako směr): toskánština má na hranici slov dvě pravidla — prostesi (samohláska po souhlásce) a raddoppiamento sintattico (zdvojení souhlásky po přízvučné samohlásce a po určitých jednoslabičných slovech). Tři podoby jader na k by mohly odpovídat třem kontextům: ok = pomocná samohláska po souhlásce (-n, -r, -s), holé k = po nepřízvučné samohlásce (-o), qok = zdvojení po „spouštěči“ (-y). Test by potřeboval korpus s psaným raddoppiamento a mapu, které koncovky Voynichu odpovídají přízvučným samohláskám.

## Rešerše záchytných bodů a literatury — `anchors.md` (agent, ověřeno [V] / druhotné [S] / neověřené [?])
- PRIORITA (co už je publikované): y → qo Currier 1976; Smith & Ponzi 2019 (Cryptologia) — počítají uvnitř řádků, rozdíl A/B v buňce n → o, navrhují velšskou mutaci; Rozanova & Temerev 2026 — vazba přes mezeru 0,197 bitu, přes konec řádku ~0, nejisté mezery = uvnitř slova; Parisel 2026 — dopředný směr; řádek jako jednotka: Currier, Vogt 2012, Bowern & Lindemann (včetně -m/-g na konci a s- na začátku řádku jako pravopisných variant)
- CO JE U NÁS PODLE VŠEHO NOVÉ (agent: „nenašel jsem“, ne důkaz absence): tabulka uvnitř téhož jádra s očekávanými hodnotami; kalibrace směru (řečtina, Anonimo Romano); test popisků (výchozí tvar ok-, třída jader); italská obdoba (kontextová prostesi jen v italštině); tvrzení, že A/B se liší jen v řádku po -n; odpověď na otevřenou otázku z voynich.ninja (thread 6034, 21. 8. 2026): mění se začátek plánovaného slova
- žádný generátor (Naibbe, Timm-Schinner) vazbu přes mezeru nevyrobí (0,006–0,009 vs. 0,197), Parisel vyloučil i slotový generátor a Cardanovu mřížku
- OPRAVA: názvy měsíců na zodiaku (mars, aberil, may, jong, iollet, augst, septembre …) čte Zandbergen (voynich.nu) jako severní francouzštinu (langue d'oïl, Sauvaget 2012), okcitánština je menšinový názor; pozdější ruka, o jazyce textu nic neříká
- f116v: německo-pseudolatinská směs (gotické písmo 1. pol. 15. st.); „rot“ u barev → německý iluminátor
- zodiak: 30 popisků na znamení ≈ 30 stupňů (Zandbergen „almost certainly“); náš dřívější test ukázal, že to nejsou čísla psaná stejně → spíš jména (hvězd/stupňů)
- rostliny: jen slabé identifikace bez popisků (f9v viola, f6v ricinus, f21r Polygonum, f27r Asarum, f35v břečťan+dub) → jako zvuková kotva nepoužitelné

## Tabulka jader na k jen na jistých mezerách
- B: po -y k/ok/qok 10/30/60 %; po -n 3/74/22; po -r 9/71/21; po -s 8/64/28; po -l 31/40/29; po -o 36/23/41 (n = 66, dřív holé k 53 %)
- A: po -o holé k 56 %; po -s ok 86 %; po -r ok 67 %
- → vzor drží; „blokování po -o“ je u B slabší, než vypadalo (malý vzorek), u A drží

## Zodiak: jsou popisky řada čísel (stupně 1–30)?
- 12 kruhů, 294 popisků (Lz), pořadí podle číslování lokusů kolem kruhu
- sousední popisky: editační vzdálenost 0,621 vs. zamíchané 0,638 ± 0,009 (p = 0,034); společný začátek 1,23 vs. 1,21 glyfu (p = 0,39)
- → jen nepatrná podobnost sousedů (umí ji i setrvačnost ruky); posloupnost čísel se sdílenou stavbou (ventuno, ventidue …) nepotvrzena, nevyloučena; NEROZHODNUTO

## Profil koncových hlásek: chybí -s a -t
- podíl slov končících samohláskou / podíl n,l,r,s,m mezi souhláskovými konci / nejčastější koncovky:
  - Voynich B (y, o jako samohlásky) 48 % / 95 % / y 45, n 17, l 14, r 14, m 2, s 2, o 2; Voynich A 38 % / 94 % / y 32, l 18, r 17, n 16, o 5, s 5
  - italština 83 % / 80 % (souhláskové konce jen n 5, l 5, r 3); benátština 77 / 85; lombardština 68 / 70; severní 78 / 78
  - kastilština 55 / 92 (s 19 %!); okcitánština 47 / 71 (s 16, t 8); katalánština 53 / 77 (s 16, t 8); francouzština 43 / 56 (t 19, s 14); latina 34 / 65 (s 18, t 17, m 15)
  - germánské: MHG 27 / 57 (n 23, t 14), ENHG 20 / 55 (t 15); stará čeština 59 / 29
- Voynich: skoro žádné -s (2–5 %) a žádné -t → nesedí jazyky s množným číslem na -s (iberské, okcitánština, katalánština, francouzština, latina) ani germánské (-t); souhláskové konce jen n/l/r jako v ITALOROMÁNŠTINĚ (množné číslo změnou samohlásky)
- háček: toskánský pravopis končí souhláskou jen 17 % slov, Voynich 50–60 % → sedělo by na severoitalská nářečí s odhazováním koncových samohlásek po n/l/r (can, mal, mar, bon); naše benátské/lombardské texty píšou spisovněji
- výhrada: platí, jen pokud koncové glyfy odrážejí koncové hlásky (test shody koncovek to zpochybnil)
- shoda koncovek sousedů (d = 1) / předchozí slovo → konec / → začátek: italština 1,39 / 4,4 % / 2,3 %; benátština 1,46 / 4,9 / 3,5; lombardština 1,33 / 4,4 / 3,9; severní 1,48 / 4,9 / 3,2; francouzsko-italština 1,03 / 2,5 / 2,7; okcitánština 1,44; kastilština 1,55; francouzština 1,18; Voynich B 1,04 / 0,6 % / 4,8 %
- → severoitalské texty v našem (spisovném) zápisu mají shodu silnou jako toskánština; Voynichu se v tom podobá jen francouzsko-italština (verš, OCR, francouzské němé -e) → severoitalská stopa nezesílila; rozhodne text s psaným odhazováním samohlásek (agent)

## Sada faktů rozšířena na 16
- přidáno: jádra na k — qok po -y (0,45–1), ok po -n (0,55–1); jádra na ch s předponou (0–0,03); Voynich B obě půlky 16/16 (qok po -y 0,60 / 0,57; ok po -n 0,79 / 0,71; ch s předponou 0,010 / 0,011), italština 2/16; pytest 3/3

## Co přesně spouští qok / ok / holé k (podle posledních 3 glyfů předchozího slova)
- B, podíl qok: -edy 66 % (n = 1862), -eckhy 65, -chey 59, -ody 58, -eey 55, -chckhy 55, -eky 53, -chdy 50, -key 47 → všechna koncová y podobně → spouští hláska y, ne druh slova
- B, podíl ok: -ain 74 %, -kar 75, -air 73, -dar 68, -kal 55 → souhláskový konec
- B, holé k: -ol 64 %, -chol 53 %, -eol mix (k 34 / qok 44) → -ol se chová jako samohláskový konec, -al jako souhláskový (spekulace: vokalizované l po o, jako fr. al → au)
- A: po -chy holé k 75 %, po -chey 52 %, po -eey 40 % → v A se koncové y chová spíš samohláskově (holé k), qok jen po -ody 49 %; po -ain ok 56 % → rozdíl A/B je i v řádku -y, ne jen -n

## Hypotéza: q = souhláska rušící hiát (s protidůkazem)
- výklad: o = pomocná samohláska před jádry třídy k; po samohláskovém -y by vznikl hiát y+o → vloží se q (y qo…); po souhlásce (-n/-r/-s) jen o-; po -o se pomocné o nevkládá (holé k)
- předpověď 1: osamocené slovo (popisek, nic před ním) → qo- vzácné: 2 % ✓
- předpověď 2: začátek řádku jako pauza → qo- vzácné: B 39 % ✗ (A 36 %) → buď začátek řádku není pauza (ale vazba přes konec řádku je ~0), nebo q znamená něco jiného
- u B po -o (jen jisté mezery, n = 66) qok 41 % — také proti (malý vzorek)
- stav: hypotéza zapsána, NEPOTVRZENA

## qo- na začátku řádku
- jádra na k na začátku řádku (ne první řádek odstavce), podle konce předchozího řádku (B): po -y qok 54 %, po -r 61 %, po -l 56 %, po -n 47 %, po -m 32 % → qok ~50 % BEZ ohledu na konec předchozího řádku (uvnitř řádku po -r jen 21 %)
- první řádek odstavce: holé k 84 % (B) / 88 % (A) = zdobná iniciála
- prozodická hypotéza (-y uzavírá úsek, qo- otevírá; začátek řádku = začátek úseku): složení jader po -y vs. začátek řádku JSD 0,346, po -n/-r/-s 0,290 → po -y se začátkům řádku podobá MÉNĚ → NEPOTVRZENO
- stav: qo- po -y a qo- na začátku řádku zatím nevysvětlí ani hiát, ani prozodie

## Nástroj `scripts/candidate_check.py` — všechny rozlišující rysy pro libovolné skupiny
- sloupce: podíl samohláskových konců, -s, -t, n/l/r mezi souhláskovými konci, shoda koncovek, pomocná samohláska po souhlásce / po samohlásce, entropie slov, top 10, Zipfův poměr
- dnešní stav: Voynich B 0,48 / 0,02 / 0,00 / 0,86 / 1,04 / 0,68 / 0,19 / 8,91 / 0,23 / 0,92; italština 0,83 / 0,00 / 0,01 / 0,76 / 1,40 / 0,57 / 0,15 / 10,04 / 0,19 / 0,46; iberské a okcitánština -s 0,16–0,19; francouzština -t 0,19
- běží: agent „apokopa“ (severoitalská nářečí s psaným odhazováním + sardinština, korsičtina) a agent „rešerše nářečí“ (která nářečí mají pomocnou samohlásku podle souseda, vkládání souhlásky do hiátu, množné číslo bez -s, odhazování po n/l/r, vokalizaci l, zdvojení/mutace)

## H-fonet: Suchotin vs. soustava na hranici
- Suchotinův algoritmus (samohlásky ze střídání znaků): kalibrace italština/latina/okcitánština → a e i o u ✓
- Voynich B samohlásky: o e a y n (+ vzácné c h u z); souhlásky: k ch d l i r q s p ckh m; A: o a y n e
- shoda s hranicí: y, o, a samohlásky ✓; k, l, r, p souhlásky ✓
- neshoda: ch, d, s (bez pomocné samohlásky) jsou podle Suchotina souhlásky; e (s pomocnou samohláskou) je samohláska; n samohláska jen kvůli střídání v ain
- → „ch/d/s = samohláskové začátky“ padá; pomocná samohláska se vkládá jen před určité souhlásky (jako italská jen před s + souhláska)
- slabičná stavba (Suchotinovy třídy): střídání V/C, podíl dvojic CC, podíl slov končících V, nejčastější vzory
  - Voynich B 0,80 / 0,09 / 0,65 / CVCV, CVC, CVCVCV, VC; A 0,80 / 0,09 / 0,54 / CVC, CVCV, CV
  - italština 0,78 / 0,16 / 0,83; benátština 0,80 / 0,11 / 0,77; okcitánština 0,78 / 0,15; kastilština 0,79 / 0,13; latina 0,81 / 0,12; MHG 0,77 / 0,13; staročeština 0,80 / 0,13; francouzština 0,71 / 0,17
  - → Voynich má NEJMÉNĚ souhláskových shluků ze všech (0,09); nejblíž benátština (0,11) — severoitalská nářečí ztratila zdvojené souhlásky, toskánština je má (0,16)
- ZDVOJENÉ SOUHLÁSKY: podíl slov se stejným souhláskovým znakem dvakrát za sebou: Voynich B 0,3 %, A 0,3 % (ll 23, chch 16, dd 12); italština 12,6 %, severní 8,1 %, francouzština 8,1 %, latina 6,9 %, katalánština 6,8 %, lombardština 6,0 %, benátština 5,7 %, kastilština 5,7 %, MHG 5,4 %, okcitánština 4,0 % → Voynich souhlásky skoro NIKDY nezdvojuje (samohlásky e, i ano)
- výklady: (1) jazyk bez zdvojených souhlásek ve výslovnosti + fonetický zápis (severoitalská nářečí je ztratila; toskánština, latina mají), (2) zdvojení se značí jinak, (3) písmo opakování souhlásek nepoužívá

## Simulace severoitalského zápisu — kdy zmizí shoda koncovek
- odhození koncového -e/-o po n/l/r + zrušení zdvojených souhlásek (italština, benátština): n/l/r mezi souhláskovými konci 0,86–0,89 ✓ (Voynich 0,86), podíl samohláskových konců 0,63–0,72 (Voynich 0,48), ALE shoda koncovek zůstane 1,26–1,51 ✗ (zbylé -a/-i se shodují)
- + všechny koncové samohlásky jedním znakem: shoda italština 0,98, italština + severní změny 1,02, benátština 1,00–1,02 (Voynich B 1,04) ✓; kastilština 1,21, okcitánština 1,23 (shodu nese -s), MHG 1,10
- → Voynichovu shodu ~1 dá jen jazyk, kde shodu nesou samohlásky (italorománština), zapsaný písmem, které koncové samohlásky nerozlišuje; jazyky se sigmatickým plurálem ji nedají ani tak
- (sloupce „samohláskové konce“ a n/l/r v této simulaci neplatné: nový znak Y se počítá jako souhláska)

## Rešerše nářečí (agent) — `dialect_survey.md`
- F1 pomocná samohláska podle souseda, F2 souhláska do hiátu, F3 plurál bez -s, F4 apokopa po n/l/r, F5 vokalizace l, F6 zdvojování/mutace podle souseda; 17 variet, ověřeno jen Repetti 2012, Cossu 2019, Angelini 2020, zbytek [U]
- ŽÁDNÁ varieta nemá F1+F3+F4+F6; rysy se dělí podél hranice La Spezia–Rimini: sandhi (F1, F6) toskánština/střed/jih/Korsika/Sardinie; konce bez -s + apokopa (F3, F4) galoitalská nářečí (lombardština, emilština, piemontština, ligurština, benátština), ta nemají prostezi podle souseda ani zdvojování
- top 3: toskánština (F1, F3, F6 ano; F4 jen troncamento); emilsko-romaňolské pomezí (F3, F4 ano; F6 částečně; F1 neověřeno); kampidánská sardinština (F1, F6 ano, samohláska jen po souhlásce jako kopie předchozí: /is skolas/ > [izi skolaza]; ale drží -s)
- fonetické/soukromé písmo pro italské nářečí 1350–1500 nenalezeno (Alberti De cifris, Simonetta = kryptografie; Trissino až 1524)
- → H-sever vysvětlí jen F3/F4; F1/F6 ukazují na Toskánsko; kombinace = pomezí Toskánska a Emílie–Romagny, nebo písmo zapisující sandhi obecněji než řeč

## Přímý pokus o rozluštění podle H-sever — `word_solver.py` — NASYCENÍ
- slovo = jádro (bez samohláskových znaků, klíč 1:1 na souhlásky) + třída koncovky (y/o → samohláska, n/l/r/s); slovníky 8 jazyků po severoitalských změnách; klíč na sudých odstavcích, hodnocení na lichých
- podíl tokenů, které se rozluští na existující slovo: reálná 86–93 %, zamíchaná 86–93 % (rozdíl −0,3 až +2,3 %; A staročeština +7,6 % — degenerace slovníku, ne signál); klíče zdegenerují (většina znaků → jedna souhláska: s|V, d|V)
- → redukce (koncovka jen jako třída, jádro bez samohlásek) nechá tak málo informace, že „platné slovo“ je skoro cokoli
- dilema: pokud koncovka nese jen třídu → jádra moc krátká na čtení; pokud nese víc (samohlásky) → nejde o prostou záměnu písmen (vyloučeno pevnými pozicemi znaků) → přímé rozluštění zablokované v obou variantách; zbývá: obrázky (abeceda), záchytné body, nebo nový model šablony, kde koncovka nese část kmene

## H-samohláska: koncovka = přízvučná samohláska kmene — generátor 13/15
- rozklad entropie slova (B): předpona 1,41 + jádro|předpona 5,26 + koncovka|jádro 2,24 bitu (A 1,10 + 6,11 + 1,89) → koncovka nese ~¼ informace slova, ne jen třídu; se sousedy se neshoduje → nemůže to být italská koncová samohláska
- hypotéza: jádro = souhlásky slova, koncovka = přízvučná samohláska kmene (se sousedy se neshoduje, nese ~1–2 bity)
- samotné slovo (bez pravidel na hranici, Boccaccio): 9/16 — shoda koncovek 0,96 ✓, entropie 9,10 ✓, pestrost 0,23 ✓, hapaxy, rozptyl délek, Zipf 0,82 ✓ (žádný předchozí model to nedal)
- + hláskové spojování a řádky (h20.py, ending_mode="stressed"): Boccaccio 8–9/15; ŽÁNR: Cenniniho recepty 11/15 (pestrost 0,23, entropie 9,45, top 10 0,18 ✓)
- + sloučení znělých/neznělých souhlásek (p/b, t/d, c/g, f/v, s/z): 12/15 (bity/znak 2,20)
- + předpona podle souseda u všech jader na souhlásku: 13/15 (chybí jen entropie slov 9,76 a pokrytí top 10 0,15 — předpony štěpí slovník)
- (fakt „jádra na ch bez předpony“ generátor splnit nemůže — znak ch nevytváří; vynecháno)
- VÝHRADA: model má ~8 nastavení laděných proti týmž faktům → fakta přestávají být nezávislým testem; výsledek = takový systém STAČÍ (italské recepty + souhláskové jádro + přízvučná samohláska jako koncovka + sandhi + řádky), ne důkaz
- KONTROLA NA NELADĚNÝCH RYSECH (Cennini, 13/15 varianta): souhláskové shluky (Suchotin) generátor 0,14 vs. Voynich B 0,09; skoro-dvojčata 0,96× vs. 1,13×; slovosled (podíl „dopředu“) 0,62 vs. 0,48 → VŠECHNY TŘI SELHALY
- → 13/15 = přeučení na fakta; generátor zdědil italský slovosled (0,62), který Voynich B nemá (A 0,56–0,58 je na hranici); souhláskové jádro bez samohlásek dává víc shluků než Voynich → H-samohláska s italštinou NEPOTVRZENA

## Slovosled — robustnost (podíl informace „dopředu“ u nejčastějších slov, předpony odříznuty, jen uvnitř řádku)
- top 10 / 20 / 50: Voynich B 0,46 / 0,48 / 0,48; Voynich A 0,60 / 0,55 / 0,49
- italština 0,63 / 0,61 / 0,52; okcitánština 0,57 / 0,57; kastilština 0,59 / 0,59; francouzština 0,52 / 0,55; stará čeština 0,59 / 0,56; střední angličtina 0,59 / 0,54; latina 0,56 / 0,50 / 0,46; MHG 0,49 / 0,49 / 0,52; ENHG 0,52 / 0,49 / 0,50; hebrejština 0,54 / 0,49 / 0,48
- stabilita: B poloviny 0,46 / 0,48, třetiny 0,44 / 0,48 / 0,45 (stabilní); A poloviny 0,55 / 0,54, třetiny 0,59 / 0,45 / 0,48 (kolísá)
- → B má slovosled nerománský (všechny románské ≥ 0,54 u top 20; B ≤ 0,48), blízko germánským jazykům, latině, hebrejštině; A na hranici; rozdíl A–B neprokazatelný kvůli kolísání A
- → NEJVÁŽNĚJŠÍ protidůkaz proti italské hypotéze pro B (výhrada: nejčastější „slova“ B jsou obměny šablony jádra k, ne nutně funkční slova)
- NA JÁDRECH (bez předpony a koncovky; jazyky: slovo bez posledního písmene) top 10 / 20: Voynich B 0,48 / 0,51, A 0,54 / 0,52; italština 0,60 / 0,57, kastilština 0,60 / 0,58, okcitánština 0,55 / 0,54, latina 0,58 / 0,53, MHG 0,59 / 0,58, hebrejština 0,54 / 0,55 → na jádrech jazyky nerozlišuje, Voynich pod všemi
- → Voynichův nízký podíl „dopředu“ nejspíš nafukuje zpětná složka z hraničních jevů (konec předchozího slova předpovídá druh jádra; kolísání mezer u krátkých kousků), ne slovosled
- OPRAVA: „nejvážnější protidůkaz proti italské hypotéze pro B“ STAŽEN — slovosled se tímhle měřítkem u Voynichu změřit nedá (maskují ho hraniční jevy); generátor H-samohláska ale stejně selhal na shlucích a skoro-dvojčatech

## Počet e v koncovce: vázaný na slovo (na rozdíl od k/t)
- tip varianty z jádra slova (učeno na sudých stránkách B, zkoušeno na lichých), podíl zbývajících chyb, které jádro odstraní: e vs. ee před -dy/-y +23 % (n = 2976); k vs. t +1 % (n = 5096); ch vs. sh na začátku +1 % (n = 2456)
- → k/t a ch/sh = volné varianty (potvrzeno); počet e je zčásti LEXIKÁLNÍ (nese informaci jako hláska — kandidát na samohlásku nebo délku), ne zvyk ruky
- další dvojice (jádro předpoví variantu, podíl odstraněných chyb), B / A: ain vs. aiin −3 % / −7 % (VOLNÉ — zvyk písaře); al vs. ol +37 % / −5 %; ey vs. eey +35 % / +8 %; edy vs. dy +19 % / −15 % (A 96 % edy, málo dat); ar vs. or +10 % / +7 %
- → koncovka B má stavbu SAMOHLÁSKA + KONEC: a/o před l/r/n, e/ee před y; samohláska je zčásti vázaná na slovo (nese informaci), počet čárek i ne; v A slabé (převaha jedné varianty, malé vzorky)
- → podporuje model „koncovka = samohláska kmene + třída konce“ (H-samohláska), aspoň pro B
- samohláska v koncovce (a, o, e, ee, ∅ + konec n/l/r/dy/y/m): B a 35 %, e 19, ∅ 19, o 15, ee 12; A o 36, a 29, ∅ 25, e 6, ee 4
- přízvučná samohláska (≈ předposlední): italština e 34, a 22, o 18, i 18, u 8; benátština e 37, a 21, i 18, o 17, u 7; okcitánština e 34, a 23, o 18, i 14, u 11; kastilština e 35, a 21, o 17, u 14, i 12; latina i 30, e 27, u 17, a 15, o 11
- → B má 5 tříd s tvarem jako románské přízvučné samohlásky (jedna ~35 %, zbytek rozprostřený), přiřazení nerozhodnutelné; latina jiný tvar; A výrazně jiné (téměř bez e) — další velký rozdíl A/B

## A vs. B: stejný slovník, posun o → e
- 49 jader s ≥ 15 výskyty v A i B; Spearman podílu samohlásky v koncovce přes jádra (A vs. B): a↔a 0,84, e↔e 0,88, ∅↔∅ 0,92, o↔o 0,55; mimo diagonálu záporné (A:e vs. B:a −0,56 …)
- → jádra si drží relativní preference koncovek → stejný slovník
- ale celkový posun u části jader: sh/ch — A o 226 / ∅ 65 / e 61 vs. B e 630 / ee 182 / o 111 (chol/shol v A ↔ chedy/shedy v B); cth — A o 123 vs. B e 34
- → A a B = jeden slovník ve dvou nářečích/pravopisech, s posunem části o-koncovek na e-koncovky (+ jiné pravidlo po -n, jiné chování -y na hranici)

## Nářečí s psanou apokopou (agent, MANIFEST_apocope.md) — předpověď P1 SELHALA
- psaná apokopa jen: starolombardský verš 13. st. (Barsegapè, bergamský Dekalog), janovské rýmy, furlanština, rétorománština (16. st., OCR), piemontské Sermoni (12. st.), sardinská Carta de Logu (tisk 18./19. st.); renesanční lombardské a boloňské kroniky píšou koncové samohlásky
- samohláskové konce / -s / -t / n,l,r mezi souhláskovými / shoda: Voynich B 0,48 / 0,02 / 0,00 / 0,86 / 1,04; janovština 0,74 / 0,00 / 0,00 / 0,87 / 1,25; starolombardština 0,78 / 0,00 / 0,02 / 0,73 / 1,40; furlanština 0,51 / 0,07 / 0,08 / 0,48 / 1,31; piemontština 0,48 / 0,10 / 0,11 / 0,44 / 1,35; rétorománština 0,33 / 0,15 / 0,08 / 0,36 / 1,37; sardinština 0,62 / 0,15 / 0,11 / 0,24 / 1,55
- → ŽÁDNÝ skutečný text nemá kombinaci „~50 % souhláskových konců, skoro jen n/l/r, bez -s/-t“; janovština má správnou sadu konců, ale jen 26 % souhláskových; furlanština/piemontština správný podíl, ale s -s/-t → P1 NEPLATÍ; Voynichovy konce -n/-l/-r nejspíš nejsou (jen) skutečné souhláskové konce slov (šablona? -ain jako nosová samohláska?)
- vedlejší: sardinská Carta de Logu — pomocná samohláska po souhlásce 1,00 / po samohlásce 0,14 (malý vzorek) → kontextová prostesi i v sardinštině

## Závěrečná formule receptů („probatum est“)? — NE
- 5 nejčastějších posledních slov odstavce pokryje: recepty (S, 292 odst.) 13 % vs. všechna slova 12 %; herbář (247) 18 % vs. 13 % (dain 24 — v herbáři časté i jinde); lázně (94) 21 % vs. 21 %
- poslední dvojice slov skoro všechny unikátní (max chol dain 4×)
- → žádná opakovaná závěrečná formule; kribr z konce receptů nevzniká

## Formule v herbáři (vlastnosti rostliny „calida et sicca in secundo gradu“) — CHYBÍ
- trojice slov na nejvíce různých stránkách: kastilský Macer herbolario (pseudo-stránky po 150 slovech) que sy es 37/107, et sy es 34/107, de las virtudes 33/107, el çumo della 26/107 (zamíchaná slova v rámci stránky 2,8) → formulovitý jazyk ✓
- Voynich herbář A (95 stran): nejčastější trojice 4/95 (zamíchané 1,8); dvojice chol dain 34/95 vs. zamíchané 15,9 (jen ~2×); herbář B (32): trojice 3/32, dvojice s ain / or ain 12/32 (krátké kousky s nepovinnou mezerou)
- na úrovni jader: jen řetězy nejčastějších jader (ch, k, ∅) = jako zamíchané → formule nejsou ani pod obměnami koncovek
- → Voynich postrádá formule, které dobové texty jeho žánru mají (3. případ: začátky receptů, konce receptů, vlastnosti rostlin) → buď nejde o obvyklý herbář/receptář, nebo zápis vyjadřuje stejná slova pokaždé jinak (homofonie/obměny), nebo text bez obsahu (bod pro Timm & Schinner)

## Smysl vs. opisování: opakování dvojic slov podle vzdálenosti
- podíl opakování dvojice do 200 slov a celkový podíl opakovaných dvojic, vůči témuž textu celkově zamíchanému:
  - jazyky: lokální ×4,5–10,9 (italština 6,3, latina 5,0, kastilština 5,8, MHG 10,9), opakované ×1,7–2,9
  - opisovací generátor (z posledních 100 / 400 slov): lokální ×11,4 / ×16,4, opakované ×2,9 / ×2,2 (z posledních 20: extrémní)
  - Voynich B: lokální ×2,9–3,0, opakované ×1,22–1,24; A: ×2,0, ×1,26–1,37
  - po odříznutí qo-/o-/q-: B ×2,35 / ×1,13 (klesne — předpony dvojice neštěpí); jen jádra ×1,1 / ×1,0
- → Voynich je MÉNĚ lokálně shlukovaný než jazyky a o hodně méně než opisovací generátory → lokální samo-citace (Timm & Schinner) ho nevysvětlí; zároveň má méně ustálených spojení slov než přirozené jazyky (sedí s chybějícími formulemi)
- italský lidový herbář (Crescenzi, kniha VI, ~1350; agent italianmed, MANIFEST_italianmed.md, 197k slov): trojice del mese di 23/130, e vi si 17, ed ha virtù 17, caldo e secco 16, e secca nel 16 (zamíchané 4,1) → formule vlastností ✓; italská lékařská a receptová próza: opakování dvojic lokální ×3,73, opakované ×2,28 (Voynich B ×3,0 / ×1,22)
- → chybějící formule a slabé opakování dvojic ve Voynichu potvrzeny i proti italskému herbáři stejného žánru
- OPRAVA (jednotlivé texty stejného žánru místo vzorků složených z více děl): lokální ×1,5–3,7 (Alphita 2,55, Egerton 2,16, Platearius 3,65, Trotula 1,82, Macer 2,80, Crescenzi 2,21, Libro dei colori 3,14, Libro di cucina 1,52, staročeský herbář 1,49); opakované dvojice ×1,75–2,76
- Voynich lokální ×1,9–3,2 = JAKO JEDNOTLIVÝ TEXT (dřívější „jazyky 4,5–11×“ = artefakt vzorku z více děl); opisovací generátor ×11–16 pořád úplně jinde → argument proti lokálnímu opisování platí
- Voynich opakované dvojice ×1,24–1,25 = NEJMÉNĚ ze všech (i méně než slovníček Alphita 1,75) → platí; sedí s chybějícími formulemi
- sloučení obměn (bez předpony, e+ → e, o → a): Voynich B opakované dvojice ×1,24 → ×1,09, A ×1,28 → ×1,17; italské texty při sloučení koncové samohlásky ×1,86–1,96 → ×1,61–1,64 → hypotéza „totéž slovo zapsané pokaždé jinak“ NEPOTVRZENA; slabé opakování dvojic je vlastnost Voynichu, ne obměn zápisu
- sada faktů: přidáno 17. fakum „opakované dvojice vs. zamíchané“ 1,0–1,6 (B 1,26 / 1,46; italština 2,11); pytest 3/3

## Přeházená slova uvnitř řádku? — NE
- vazba mezi slovy (bez předpon) uvnitř řádku ve vzdálenosti d = 1 / 2 / 3 / 4 (mbit): Voynich B 146 / 45 / 33 / 33 (d2/d1 0,31); A 105 / 38 / 27 / 17 (0,37); italština 245 / 66 / 26 / 23 (0,27); latina 88 / 18 / 16 / 12 (0,21); MHG 169 / 55 / 33 / 27 (0,32); tytéž jazyky přeházené uvnitř řádku: plochá křivka, d2/d1 0,75–1,02
- → Voynich má vrchol u sousedů jako přirozený text → pořadí slov zachované; slabší vazba sousedů (146 vs. italština 245) má jinou příčinu (slabá, ale ne přeházená)

## Abeceda z obrázků — milník 2 (agent) — `glyph_results.md` sekce „Milník 2“
- nový řádkový HMM (slova i glyfy najednou, stav „smetí“), blokové stopování odstavců, brány jen podle velikostí (clean/strict/loose); syntetická chyba řezu 13,4 % → 1,0–2,1 % s branami
- výřezy (strict): písař 1 1061, 2 4172, 3 5584, 4 73 (kruhy a paprsky — nezvládnuto), 5 524
- kalibrace na skutečném gotickém rukopisu (Leipzig UB Ms 758, 14. st., CREMMA): 5-NN 0,80–0,87, párování 1:1 0,41–0,51; Voynich písař 3 5-NN 0,80–0,85, 1:1 0,41–0,44 → stejná úroveň
- a/o 0,93–0,96 (pokles v M1 = artefakt řezání, potvrzeno); c/s (ch/sh) 0,71–0,78 a k/t 0,78 = nejhůř oddělitelné u všech rukou, ale ne totožné → dva tvary jednoho písmene (chování stejné); n/r 0,92–0,96, d/l 0,91–0,95, r/s 0,92–0,94
- i/ii/iii: počet svislých tahů v inkoustu = počet i v přepisu u 99–100 % (i) a 93–100 % (ii) po branách (bez bran 89 / 64 %) → čárky jsou skutečné oddělené tahy
- ruka: písaři 2, 3, 5 stejné k; písař 1 jiné; pořadí „těžkých“ dvojic se mezi písaři shoduje (Spearman 0,61–0,84)
- gotika: naslepo i vs. {u, n, m} odliší (ARI 0,52–0,57), u/n/m mezi sebou NE → písmena ze stejných tahů linka naslepo nerozliší; Bherzetův „T“ pro čárky otevřený

## Šifra „písmeno → slovo z tabulky“ (typ Trithemius Ave Maria) — NE
- růst slovníku (Heapsův exponent / podíl nových slov mezi 8k a 16k / různá slova v 16k): Voynich A 0,69 / 0,199 / 1950; B 0,65 / 0,151 / 2817; italština 0,83 / 0,233; latina 0,78 / 0,313; kastilština 0,75 / 0,190; MHG 0,84 / 0,277; staročeština 0,76 / 0,265 (vzorky z více děl → nafouknuté); tabulková šifra (40 slov na písmeno) 0,24 / 0,013 / 943
- → Voynichův slovník je otevřený jako u přirozeného jazyka; šifra s konečnými tabulkami slov (písmeno → slovo) vyloučena
- VERŠE: opakované dvojice ×1,49 (Libro de buen amor) – ×1,86 (Frezzi); Flamenca 1,61, Breviari 1,79, Berceo 1,83, Prise de Pampelune 1,78, Jacopone 1,69, Dalimil 2,58, Macer Floridus (lat. verš) 4,59; próza Crescenzi 1,98, kastilský Macer 1,84 → Voynich (1,24–1,28) NEJMÉNĚ ze všech skutečných textů, próza i verš
- výklad: vazba sousedů ve Voynichu je normální (146 mbit; latina 88, italština 245), ale přesných opakovaných dvojic málo → vazba stojí na hláskových jevech na hranici (konec → začátek), ne na ustálených spojeních; slova se řadí téměř bez idiomů a formulí — nevysvětlené
- přilepení funkčních slov (≤ 2 / ≤ 3 písmena) v italských receptech: opakované dvojice 1,88–1,97 → 3,9–6,8 / 11,9–18,0 (slovník roste, v zamíchané verzi mizí náhodná opakování) → vysvětlení „funkční slova schovaná v předponách“ NEPLATÍ; nízké opakování při malém slovníku (0,19; kastilský Macer 0,17 má 1,84) zůstává anomálií

## Slovní vs. hlásková vazba sousedů (podmíněná vzájemná informace)
- informace předchozího slova o dalším slově (top 100, bez předpon) celkem / nad rámec prvního znaku dalšího jádra (u jazyků prvního písmene): Voynich B 130 / 51 mbit (39 %); A 94 / 56 (60 %); italština 206 / 139 (67 %); latina 89 / 69 (78 %); kastilština 358 / 226 (63 %); MHG 176 / 121 (69 %); staročeština 86 / 59 (68 %)
- → u B je vazba z větší části hlásková (třída začátku podle konce předchozího slova), u A normální; slovní složka ale nezmizí (51–56 mbit ≈ latina 69, staročeština 59 = jazyky s volným slovosledem) → ne „pytel slov s hláskovou úpravou“, spíš jazyk se slabou vazbou slov (volný slovosled?) — sedí se slabým opakováním dvojic

## Rozklad vazby sousedů: slovní vs. hraniční (`scripts/lexical_share.py`)
I(předchozí; další) = I(předchozí; první znak dalšího) + I(předchozí; další | první znak). Top 100 typů + zbytek, vše nad zamíchaným textem; „lag3“ = totéž pro slova ob dvě (jen téma), adj-lex = lexical − lag3. Hraniční člen = I(poslední znak; první znak).
(Předchozí zápis 39 %/60 % měl chybu: první znak nebyl funkcí zlumpované proměnné, chain rule neplatila. Opraveno.)

| text | total | lexical | lag3 | adj-lex | poslední→první |
|---|---|---|---|---|---|
| Voynich A (uvnitř řádků) | 148 | 19 | −2 | 21 | 132 |
| Voynich B | 249 | 30 | 16 | 14 | 245 |
| Voynich A / B jádra | 71 / 99 | 39 / 32 | 13 / 15 | 26 / 17 | |
| italština slova / slabiky / bez funkčních slov | 344 / 613 / 61 | 140 / 254 / 16 | 18 / 43 / 6 | 122 / 211 / 10 | 85 / 326 / 28 |
| latina | 110 / 671 / 37 | 70 / 257 / 12 | 13 / 30 / 11 | 57 / 227 / 1 | 19 / 312 / 11 |
| kastilština | 433 / 827 / 156 | 236 / 359 / 49 | 41 / 85 / 16 | 195 / 274 / 33 | 67 / 252 / 29 |
| MHG | 212 / 392 / 50 | 119 / 153 / 8 | 33 / 26 / 18 | 86 / 127 / −10 | 35 / 211 / 21 |
| staročeština | 201 / 583 / 80 | 99 / 241 / 28 | 29 / 54 / 10 | 70 / 187 / 18 | 44 / 226 / 32 |

- funkční slova = typy z top 40 s délkou ≤ 3; přilepení funkčních slov (`glue`, H17) dává podobně nízké adj-lex (italština 7–17), ale hraniční člen zůstává 13–65
- jednotlivé texty (30k slov): adj-lex Alphita 164, Herbarium Egerton 196, Platearius 198, Macer (verš) 92, Aegidius (verš) 43, Ricettario Galante 376, Crescenzi 286, kuchařky 264–333, Rashi 118, Sefer Hasidim 57, Ibn al-Baytar 105, Rhazes 69
- → **sousední Voynichova slova si navzájem skoro neurčují, které slovo to bude** (adj-lex 14–21 mbit, nejméně ze všech skutečných textů, i z těch s přilepenými předložkami); celá vazba sousedů je v tom, jak další slovo začíná podle konce předchozího (B 245 z 249). Tak se chová jazyk jen s plnovýznamovými slovy, ne slabiky (ty mají adj-lex 127–274).
- největší hraniční páry B: `s|a` 6,1×, `o|l` 5,0×, `r|a` 3,4×, `l|k` 2,5× — nepovinné mezery u krátkých kousků; po odtržení `q/o` z dalšího slova zbývá 147 z 247 mbit

## Nulový model pořadí (`scripts/order_null.py`) a třídy slov
- přeházení vnitřních slov řádku v odstavci + přelosování `qo-/o-/q-/∅` u gallows jader podle nového souseda (10 losů): B skutečnost / nula: lag1 248 / 51±6, lag2 53 / 19±5, adj-lex 13,6 / 0,3±7,7, hranice 245 / 60±4, opakované dvojice 272 / 230±2 na 1000; A: 146 / 25, 51 / 17, 12,7 / −7±6, 133 / 32, 165 / 137
- → pravidlo `k`-předpon vysvětlí jen ~čtvrtinu hraniční vazby; zbytek je **volba slova podle konce předchozího**: B `n|ch` lift 1,61 (+50 mbit), `y|ch` 0,66 (−46), `y|q` 1,72 (+114, tvar), `n|q` 0,38; spojení slov existuje jako slovo 0 % (`y|q`, `n|ch`, `y|l`) vs 31–40 % (`r|a`, `s|a`, `o|l`, `l|k`, `l|ch` = nepovinné mezery: `or ain`, `s ain`, `ol chedy`)
- typický sled B: `chedy qokain chedy qokain` — slovo na `ch…y` → `qok…`; slovo na `…n` → `ch…`
- třídy (začátek po odtržení předpony × poslední znak), MI nad globálním zamícháním, lag 1/2/3/4/6: B 236/19/1/12/15, A 130/9/−12/33/68, italština 400/119/63/60/48, latina 162/49/39/30/6, kastilština 498/170/76/65/22, MHG 283/102/64/46/42, staročeština 378/193/143/103/77
- ale po zúžení na 40 tříd a odečtení toho, co předpoví řetězec 1. řádu (T²): přebytek lag2 B 28, A 13, italština 26, latina 12, kastilština 51, MHG 19, staročeština 23 → **syntax tříd sahající za souseda je v jazykovém rozsahu**; nízký lag2 v hrubé tabulce jen relativně k velkému lag1
- shrnutí: Voynich = normální vazba tříd (včetně druhého řádu) + silná hraniční fonologie + **skoro nulová slovní kolokace**. Funkční slova jako samostatná slova nejspíš chybí (nebo slova nejsou stabilní identity).

## Jazykový model na held-out datech (`scripts/lm_gain.py`)
Bity/slovo na lichých blocích (200 slov), trénink na sudých; třída = první znak (po odtržení `qo-/o-/q-` před gallows) + poslední znak, u jazyků první + poslední písmeno; lineární interpolace, jedna váha na model z mřížky.

| text | unigram | třídní bigram | slovní bigram | zisk tříd | **zisk slova** |
|---|---|---|---|---|---|
| Voynich B | 9,24 | 9,14 | 9,14 | 0,10 | **0,005** |
| Voynich A | 9,39 | 9,35 | 9,35 | 0,04 | **0,003** |
| italština / latina / kastilština / MHG / staročeština (vzorky) | | | | 0,03–0,23 | 0,08–0,24 |
| Platearius / Herbarium Egerton / Crescenzi / Aldobrandino | | | | 0,22–0,38 | 0,47–0,67 |
| Rashi / Rhazes | | | | 0,11 / 0,20 | 0,23 / 0,40 |

- u Voynichu je optimální váha slovního bigramu ~0: **identita předchozího slova nepomáhá předpovědět další slovo nad rámec jeho třídy**; platí i s předchozím slovem redukovaným na jádro + konec (0,008 / 0,005)
- velikost to není: Aldobrandino má trénink ~6k slov jako Voynich A a zisk 0,62
- **hypotéza „bez funkčních slov“ padá na frekvencích:** Voynich top10 pokrývá 20–22 % a top100 55–60 % (jazyky 15–24 % a 32–50 %; bez funkčních slov 4–7 % a 18–27 %) — Voynich má častá slova jako jazyk s funkčními slovy, jen neurčují sousedy
- podíl informace o volbě dalšího jádra, který nese poslední znak předchozího slova: Voynich 79 %, jazyky 39–56 %, jazyky bez funkčních slov 63–84 %
- Juilland D top-30 slov: Voynich medián 0,84–0,86 (2–4 slova > 0,9), texty 0,86–0,92 (7–19), Rhazes 0,81 (1) — slabý signál, že Voynich nemá rovnoměrně rozprostřená „gramatická“ slova
- **H-záměnnost:** uvnitř řádku jsou Voynichova slova až na hraniční slučitelnost (konec → začátek) a téma navzájem záměnná. Běží sken všech dobových textů ≥ 12k slov (`lm_scan.py`): existuje skutečný text se ziskem slova ~0?
- **generátor Timm–Schinner** (opisování z posledních 20 slov s 0–2 úpravami, nasazený slovy B/A): zisk slova 0,000 / 0,002 → nulový zisk slova má i opisovací nesmysl; jazyky ne
- **homofonie na úrovni slov** (každé slovo k náhodných zápisů) na Crescenzim / Plateariovi: k = 2 → 0,19 / 0,20; k = 4 → 0,055 / 0,058; k = 8 → 0,012 / 0,015; unigram přitom +2,3–2,5 bitu (9,3→11,8; 10,4→12,8) → na nulu by výchozí jazyk potřeboval unigram ~7 bitů (Voynich 9,2)
- **LM na jádrech** (cíl i kontext redukované): B jádro 1494 typů, zisk tříd 0,012, zisk slova 0,001; jádro+konec 0,048 / 0,001; A 0,002 / 0,000 a 0,014 / 0,001. Kalibrace — souhláskové kostry jednotlivých textů: zisk tříd 0,06–0,38, **zisk slova 0,13–0,32** (Crescenzi 0,13, Aldobrandino 0,22, Platearius 0,32, Macer 0,15, Rashi 0,14, Rhazes 0,25) → sled jader je záměnný; veškerá sekvenční struktura sedí v předponách a koncovkách
- **transpozice?** lexikální MI (top 100) nad „dvě náhodná slova z téhož odstavce“, B / A: lag1 165 / 96 (hraniční třída), lag2 21 / 42, lag3–6 −21…21, pod sebou 23 / 18, úhlopříčky 7–23, ob řádek 22 / 8 → žádný geometrický vztah nenese lexikální vazbu; jednoduchá sloupcová transpozice slov vyloučena
- syntax tříd za sousedem — **nerozhodnuto**: přebytek MI na lagu 2 nad T² přežije i jen na vnitřních slovech řádku (B 32, A 22; jazyky 14–52), ale held-out zisk třídního trigramu nad bigramem je malý všude (Voynich 0,000; jazyky 0,001–0,027; Folz 0,000, Rashi 0,001) — třídy podle písmen jsou na to hrubé; přebytek MI může být téma
- sken `lm_scan.py` (průběžně, 289 textů): nejnižší zisk slova latinský *Philobiblon* 0,031, raně novohornoněmecké verše 0,041–0,06 (rozkolísaný pravopis), Poggio 0,049
- **sken hotový (`data/lm_scan.tsv`): 412 dobových textů ≥ 12k slov**, zisk slova min 0,031 (Philobiblon), medián 0,24; mezi 302 texty s unigramem < 10 bitů (slovník chudý jako Voynich) min 0,054 (Narrenschiff). **Voynich 0,003–0,005 — desetkrát pod nejnižším skutečným textem.** Nejnižší jsou veršované raně novohornoněmecké texty (rozkolísaný pravopis) a latinská rétorická próza.
- **hledání optimálních tříd** (`class_search.py`, výměnný algoritmus, K = 20, held-out zisk třídního bigramu nad unigramem): Voynich B 0,046, A −0,009 (vnitřek řádků 0,047 / −0,010); Crescenzi 0,41, Platearius 0,12, Rashi 0,04, Folz −0,02, Philobiblon −0,02; **simulovaná písmenková šifra** (každý typ slova B náhodně přiřazen písmenu italštiny, písmeno psáno slovem ze své sady podle frekvence) 0,045, se zamíchanými písmeny −0,016 → metoda má malou sílu, Voynich B je od šifry nerozlišitelný
- **ta šifra má i v `lm_gain` zisk slova 0,011** (zamíchaná písmena 0,000), unigram 8,9 → **nulový zisk slova NEznamená nesmysl**; znamená „Voynichovo slovo není slovo otevřeného textu“: vylučuje přirozený jazyk a každé kódování zachovávající identitu slov (substituce, nomenklátor, zkratky), nevylučuje nesmysl ani písmeno/slabiku na slovo s výplní
- sken dvojic jednoduchých rysů (glyf na pozici 1–4 od začátku/konce, délka, jádro, předpona, počet e/i, gallows): Voynich B nejsilnější `e1→s1` 247, `e2→s1` 191, `e1→s2` 184 (hranice); u simulované šifry max 18 → šifra s náhodným přiřazením slov je pro rysové testy neviditelná
- **literatura (`word_order_literature.md`, agent):** jádro je publikované — Rozanova & Temerev 2026 (token→token MI ≈ 0: B 0,35 % H(T), próza 2–10 %; hrana last→first 0,197 bitu, „whole preceding token predicts the next first glyph no better than its last glyph“), Reddy & Knight 2011 (kontext předchozího slova zlepší predikci VMS B o 8,85 %, angličtina 151 %). Nové u nás: vnořený held-out test na celé další slovo, kontroly pravopis/kostry, sken 412 textů, a že písmenková šifra s výplní dává taky ~0.
- **popisky vs. šifra po jednotkách:** 1029 popisků (L loci), 87 % jednoslovných (2 slova 10 %, 3 slova 3 %); podle sekcí: farmacie 94 %, kosmo 97 % (T), herbář 91 %, lázně 91 %, zodiak 86 %, kosmologie 78 %, astronomie 77 % → při „slabika na slovo“ by jméno mělo 1 slabiku (nepravděpodobné); při „písmeno na slovo“ by popisky musely být klíčová písmena (odkazy a/b/c do textu), s homofony by vypadaly různorodě → písmenková varianta přežívá jen v této podobě

## Zarovnaná opakování a ABA (skrytá opakování otevřeného textu?)
- míra „w_i = w_j a zároveň w_{i+k} = w_{j+k}“ vůči zamíchání v blocích po 200 slovech, k = 1/2/3/4: Voynich B 1,97/1,11/1,03/1,06, A 1,51/1,15/1,13/1,04; simulovaná písmenková šifra 1,64/1,15/1,08/1,01 (zamíchaná písmena 1,00/0,99/1,04/0,96); Crescenzi 1,38/1,64/1,10/1,06, Platearius 2,03/1,53/1,58/1,21, Folz 2,28/1,36/1,34/1,30; **Timm–Schinner 4,12/5,70/4,24/4,94** → opisovací generátor vyloučen i tímto
- nulové modely pro B: přeházení v odstavci + přelosování předpon 1,18/0,98/1,02/1,02 (±0,01–0,03); slovo z P(slovo | poslední glyf předchozího) globálně 1,38/1,01/0,99/0,99, po odstavcích 1,62/1,16/1,15/1,14 (přeučení zvedne vše plošně) → B má **specifický hrbol na k = 2**
- hrbol je **opakování slova ob jedno (ABA)**: B 0,0191 vs řetězec 1. řádu 0,0074 (2,6×), A 1,9×; nejčastěji `chedy qokain chedy`, `qokain chedy qokain`, `chol … chol`. Kalibrace poměru: jazyky 0,5–1,15 (Crescenzi 0,99, Aldobrandino 1,15, Platearius 1,01, Folz 0,81, Macer 0,50), Rashi 3,80 (citace hesla), šifra 0,80, **Timm–Schinner 48,7**
- → podobnost profilu se šifrou byla náhoda; Voynich má mírný sklon opakovat slovo ob jedno (střídání dvou slov), 20× slabší než opisovací generátor, silnější než jazyky

## Plná MI sousedů (bez lumpování) — nerovnost zpracování dat pro šifru „písmeno → slovo“
- plug-in MI slovo→slovo minus zamíchané: Voynich B +0,266 bitu; simulovaná šifra +0,172 (pravá vazba písmen ≥ ~1 bit, odhad silně podhodnocený, ale detekovatelný); šifra se zamíchanými písmeny −0,009
- nad posledním glyfem (permutace v rámci stejného posledního glyfu): B +0,149, A +0,081, šifra +0,165, zamíchaná −0,004; nad posledními dvěma glyfy B +0,113, A +0,039, šifra +0,152
- nad téma + poslední glyf (permutace v rámci odstavec × poslední glyf; vychýlení malých skupin ≈ −0,02 až −0,03 podle zamíchané šifry): B +0,073 (≈ 0,09 po korekci), A +0,021 (≈ 0,04), šifra +0,142 (≈ 0,16)
- → B má ~0,09 bitu sousedské informace nad tématem a hranicí, kterou held-out model nevidí (rozprostřená po vzácných párech — stejně jako u šifry). Nevylučuje (b), neprokazuje ji.
- podobnost sousedů (editační vzdálenost 0/1/2/≥3, poměr k permutaci odstavec × poslední glyf): B 0,48/1,23/1,03/1,00, A 0,51/1,21/1,09/1,00, šifra 0,29/1,12/1,01/1,02, Crescenzi 0,01/0,72/0,75/1,06, Platearius 0,07/1,01/0,86/1,02 → mírný nadbytek sousedů lišících se o 1 znak (i šifra má 1,12 = vychýlení metody); přímé zdvojení slova je potlačené. Nerozhodné.

## Obrázky, milník 3 — skrytá písmena (agent, detail v `glyph_results.md`)
- duální test „kontext → tvar“ (tvar podle kontextu, učení na sudých stránkách, test na lichých): pozitivní kontroly a+o z 16,9 (písař 3) / 13,1 (písař 2), e+c 13,0 / 4,1; negativní k+t z 0,5–0,9, ch+sh −0,6 až −1,0; písař 1 a+o jen 1,9 (jeho ruka a/o nerozlišuje); síla od n ≈ 400
- **žádný glyf se nepřiblížil kontrole a/o → skryté písmeno nenalezeno** (o, e, y, d, a, l, i, k: jedno písmeno; r, n, s, ch, t pod prahem síly)
- `t` (Bherzetův „T“): strict jen 54–55 výřezů; na široké bráně (n = 511) z 4,0, zisk 0,18 proti a+o 0,36–0,49 při stejném n; menší shluk jsou ořezané kusy gallows → nerozhodnuto, spíš ne
- `y` podle předchozího glyfu (`dy` vs `ey`, AUC 0,77 / 0,68): spojitý rozdíl, ne dvě třídy; `k` před `h`: příčka lavice v řezu (ligatura)
- slepé shlukování tvaru je málo citlivé (ve Voynichu nenajde ani a/o) → „jedno písmeno“ nese duální test

## Útok na (b) „písmeno na slovo“ jako na homofonní šifru (`scripts/letter_hmm.py`)
HMM: skryté stavy = písmena jazyka, přechody pevně z bigramů písmen (bez / s mezerou jako písmenem), emise P(slovo | písmeno) učené EM na sudých odstavcích; held-out zisk nad nezávislými stavy na lichých; kontrola = slova zamíchaná v odstavci. Srovnává se **skutečný − zamíchaný** (samotné přeučení dává zápor).
- kalibrace, simulovaná šifra (italština bez mezer): skutečný +0,060 (italština první), zamíchaný −0,216 → **italština +0,28**, ostatní jazyky +0,15 až +0,21, varianty s mezerou +0,11 až +0,15 → útok správný jazyk najde
- **Voynich B: +0,01 až +0,07** (MHG+mezera 0,067, kastilština+mezera 0,059, italština 0,050, okcitánština 0,010) — 4–5× méně než šifra pro jakýkoli, i nesprávný jazyk
- **Voynich A: −0,02 až +0,08** (latina 0,084, ostatní ≤ 0,044)
- → **(b) v podobě „písmeno evropského jazyka na slovo“ výrazně oslabena**: skrytý řetězec písmen o síle přirozeného jazyka ve Voynichu není; zbytek odpovídá hraniční třídní vazbě. Otevřené zůstávají složitější jednotky (dvojice písmen, slabiky s výplní — ty ale naráží na jednoslovné popisky).
- **síto faktů rozšířeno na 19** (`facts.py`): `word-bigram gain (bits)` rozsah −0,02–0,025 (B poloviny 0,002 / 0,002, italština 0,299), `ABA vs last-glyph chain` 1,5–4 (B 2,33 / 2,07, italština 0,98); B 19/19 a 19/19, italština 2/19; pytest 3/3. Pozor: simulovaná písmenková šifra by zisk slova prošla (0,011) — ten fakt ji nevylučuje, vylučuje ji `letter_hmm.py`.

## Drift návyků vs. obsah (podobnost slovníku stránek, kosinus bez top 30 slov)
- herbář A, písař 1 (95 stránek), podle vzdálenosti v pořadí rukopisu d1/d2/d3/d5/d9/d17/d33: 0,122/0,099/0,096/0,100/0,097/0,090/0,087 → **žádný pomalý drift** (od d2 skoro rovně); úseky po 120 slovech ve skutečných herbářích klesají víc: Egerton 0,131→0,043, Crescenzi 0,153→0,073, Macer 0,086→0,064 (úseky ale trhají hesla; pozor, listy herbáře jsou přeházené vazbou)
- uvnitř listu (recto→verso, jiná rostlina) 0,136, přes hranu listu 0,108, vzdálené 0,091 (A/1; B/2: 0,162 / 0,130 / 0,116) → poměr k vzdáleným 1,49 / 1,19
- kalibrace po heslech: Macer (74 hesel) sousední/vzdálená 1,21; Egerton (18) 1,11; Crescenzi (31) 1,08 → přes hranu listu Voynich = skutečný herbář; uvnitř listu mírně víc (sezení písaře?). Nerozhodné. Opisovací generátor s driftem (Timm–Schinner) by dal dlouhý pozvolný pokles — ten tu není.
- **(c) smysluplná slova, pořadí v řádku zamíchané** (+ kaligrafické, ne fonetické pravidlo `qo-/o-`, obdoba *r rotunda*): předpověď = slova z téhož řádku souvisejí na všech vzdálenostech víc než slova z téhož odstavce. Kalibrace (italština/latina, 9 slov na řádek zamíchaných, baseline se stejným n): lag 2/3/5 Crescenzi +40/+36/+34, Platearius +26/+22/+37 mbit (neporušené pořadí +212/+73/+33 a +88/+43/+6). Voynich (dřívější měření, baseline stejné n): B lag 3–6 +11/+4/+3/−21, A −3/+21/−16/+2 (šum ~±20) → (c) oslabena, ne vyloučena.
- **(b) slabika na slovo — útok HMM (`syllable_hmm.py`, stavy = 150 nejčastějších slabik + ostatní):** simulovaná slabiková šifra (italština) skutečný − zamíchaný: italština +0,044, latina +0,045, kastilština +0,018, MHG +0,027, staročeština +0,036 → **malá síla, jazyk nerozliší**; Voynich B +0,028 / +0,051 / +0,065 / +0,034 / +0,024 = na úrovni simulace → nerozhodnuto. Proti slabikové variantě mluví hlavně 87 % jednoslovných popisků.
- **(d) většina slov jsou nuly:** podmnožiny podle 16 rysů (začátek ch/qo/o/d/s, gallows ano/ne, konec y/dy/n/l/r, délka ≥6 / ≤4, `ee`, `a`), sled uvnitř odstavce přes nuly, held-out zisk slova minus zamíchaná kontrola: B max +0,004 (qo-), A max +0,004 (-n), ostatní ~0. Kalibrace síly (italská slova bez nul, stejné bloky): n 1500 → +0,055, 4000 → +0,10, 7000 → +0,22 → **žádná rysem označená podmnožina nenese jazykový sled**; libovolné podmnožiny neotestovány.
- **popisky v textu vlastní stránky** (přesná shoda slova, stránky s popisky a ≥ 20 slovy textu): farmacie 12,0 % vs jiné stránky sekce 10,0 % (1,20; 241 popisků), lázně 29,4 vs 27,9 % (1,05; 126), kosmologie 10,6 vs 5,3 % (2,0; 207, jen 4 stránky), herbář 14,3 vs 19,6 % (0,73; 28) → popisky se na text své stránky skoro neodkazují víc než na jiné; bez kalibrace (nemáme ilustrovaný text s popisky), jen pozorování

## Generátor (a) bez obsahu (`scripts/gen_a.py`)
- bez Voynichova slovníku: tvary slov z glyfového trigramu (trénovaného na výskytech B, délka 2–9), globální slovník 3000 vygenerovaných slov se Zipfem 0,9 podle pravděpodobnosti, každý odstavec vlastní podslovník (50 + 40 čerstvých, podíl 0,45), výběr slova převážený tabulkou „první glyf jádra po posledním glyfu“ (B), `qo-/o-` u gallows podle předchozího konce, ABA 1,2 %, délky řádků z B
- **18/19 faktů** (seedy 101, 7, 8 stejně); neprojde jen **podíl hapaxů** 0,50–0,52 (rozsah 0,58–0,74, B 0,66). Oba neladěné sekvenční fakty prošly: zisk slova 0,000 (B 0,005), ABA 1,8–2,5 (B 2,47). Ladění: 4 kola na faktech o stavbě slov a slovníku.
- → jednoduchý postup bez obsahu (psaní podle pravidel písma + téma stránky + hraniční tabulka) napodobí všechna měřená sekvenční fakta; Voynich ale vyrábí jednorázová slova častěji, než umí zipfovský slovník s podslovníky — potřebuje mechanismus stálé tvorby nových slov (skládání / obměňování).
- výhrada: generátor dokazuje dostatečnost, ne že to tak bylo; tabulka hranice a pravidlo předpon jsou převzaté z B (jako „pravidla písma“).
- hapaxy podrobně: Voynich B hapaxy delší (6,0 vs 4,9 glyfu) a pro glyfový model méně pravděpodobné (log p −12,9 vs −9,1); podíl hapaxů podle délky 2…10: Voynich 0,35/0,42/0,51/0,59/0,70/0,77/0,88/0,95/0,97, gen_a 0,13/0,16/0,26/0,37/0,40/0,46/0,57/0,62/0,82 → Voynich má víc jednorázových tvarů v každé délce, i krátkých (možná zčásti varianty čtení v přepisu); skládání na místě (q = 0,15–0,25) zvedne podíl jen na 0,50–0,55
- robustnost vůči přepisu: surové EVA bez slučování variant (t/k, f/p, sh/ch…): B 4785 typů, unigram 10,04, zisk tříd 0,123, **zisk slova 0,001**; A 3217 typů, 10,07, 0,039, **0,002** → nezávisí na našich úpravách přepisu
- krátké hapaxy B (2–3 glyfy, 77 kusů) jsou často zlomky se vzácnými glyfy (`ag`, `dg`, `gm`, `qa`, `qe`, `xar`, `chx`) → část nadbytku hapaxů je šum přepisu

## Vnější kotva: stejná rostlina ve farmacii a v herbáři (`pharma_herbal_matches.md`, agent)
- 38 publikovaných párů (9 silných: ≥ 2 navrhovatelé + Stolfi + Zandbergen; 7 z nich na f102), 13 s popiskem u kresby (4 silné ověřené: koldarod f102r2.21 → f18v, odalydary f102r2.22 → f23r, loralody f102v1.17 → f19r, daseky f89v2.28 → f48r); přesná shoda popisku se slovem spárované stránky: 0 zásahů
- měkký test: nejmenší normalizovaná editační vzdálenost popisku ke slovům stránky, percentil spárované stránky mezi všemi herbářovými (nula 0,5): koldarod 0,23, odalydary 0,07, loralody 0,08, daseky 0,35, chokam (popisek jen odvozený) 0,86 → **silné ověřené 4: průměr 0,18 (~2,2 sd)**, silných 5: 0,32 (1,4 sd); všech 23: 0,56 (šum, slabé páry jsou nejisté)
- → **náznak**, že dvakrát kreslená rostlina nese podobné slovo; malý vzorek, mírně post hoc výběr; neodliší obsah od návyku písaře (stejná kresba → stejné oblíbené tvary). Stojí za rozšíření, až bude víc párů (Markova tabulka ~108 párů není veřejná).
- nejbližší slova spárovaných stránek jsou vzácná: odalydary ↔ `dalory` (hapax f23r, vzdálenost 4), loralody ↔ `qolody` (hapax f19r, 3), koldarod ↔ `daror` (3× v textu, 4), daseky ↔ `daldy` (18×, 3) → podobnost nestojí na běžných kusech; to, že spárovaná stránka má jednorázový tvar blízký popisku, je slabé znamení obsahu (nebo místní paměti písaře)
- poloha podobných slov: `dalory` = poslední slovo f23r (ř. 11/11, konec odstavce), `qolody` f19r ř. 11/13, `daror` f18v ř. 8/10 → ne na začátku (kde by v herbáři stálo jméno), spíš ke konci stránky; nesedí na „popisek = jméno z úvodu hesla“
- zisk slova po sekcích (≥ 2500 slov): hvězdy/recepty B 10 835 slov 0,001; herbář A 7 962 slov 0,003; lázně B 6 227 slov 0,002 (unigram jen 7,96); herbář B 3 462 slov 0,001 → **žádná sekce nemá slovní vazbu**; hypotéza „část smysluplná, část výplň“ po sekcích neprochází

## H-slabika s nástupem/kodou na okrajích slova — vyloučeno
- slabikové proudy (první + poslední písmeno slabiky jako třída), held-out: Crescenzi 1022 typů, unigram 7,67, **zisk tříd 0,95**, zisk slova 0,25; Platearius 8,16 / **1,06** / 0,46; Macer 8,41 / **1,02** / 0,36. Voynich B 9,24 / 0,10 / 0,005, A 9,39 / 0,04 / 0,003 → okrajové glyfy slov nenesou okraje slabik (jinak by zisk tříd byl ~1 bit). Shoda hraniční MI (Voynich 245 vs slabiky 211–326 mbit) je tedy náhoda velikosti, ne stopa slabik. Slabika s náhodným přiřazením ke slovům zůstává neodlišitelná.

## Lidský gibberish (Gaskell & Bowern 2022, `data/gibberish/`, 35 vzorků ≥ 150 slov)
- hraniční vazba poslední→první písmeno uvnitř řádků nad zamícháním ve vzorku, vzorky ~270 slov: gibberish medián 73 mbit (kvartily 14/73/136), maxima DC_16 327 (pokračuje v abecedě přes hranici: `kklm nop rtu`), DC_32 247 (recykluje fráze), DC_03 194; Voynich B medián 207 (180/207/273), A 109 (80/109/160); Crescenzi 92 (44/92/148), Platearius 73 (41/73/109)
- → typický improvizátor má hranici jako jazyk; B-úroveň jen u 3/35 lidí, a to díky osobnímu triku (abeceda, fráze) → silná hraniční vazba **může být návyk**, ne fonologie
- sloučeno přes vzorky (baseline ze stejného vzorku): gibberish uvnitř řádku 17, přes konec řádku 2 mbit; Voynich B 243 / −4, A 126 / −24 → lidé mají každý jiný návyk (sloučení ho rozředí); Voynich má **jeden společný hraniční systém napříč písaři** (dřív: písaři 2 a 3 skoro totožná tabulka) → spíš naučené pravidlo písma než individuální improvizace
- **opisování ze řádku nad sebou (Timm–Schinner)?** min. editační vzdálenost slova ke 3 slovům nad ním vs ke 3 vzdáleným ve stejném předchozím řádku: všechny pozice B +0,123 (přesné shody 1,16×), A +0,087 (1,19×), jazyky +0,03–0,04; **bez prvních/posledních 2 pozic řádku** B +0,004 (1,03×), A +0,057 (1,60×, n 1095), Crescenzi +0,023, Platearius +0,023 → efekt byl pozice v řádku; svislé opisování B nepotvrzeno

## Steganografický kanál v jednom rysu slova? — ne
- held-out zisk bigramu nad unigramem pro řadu hodnot jednoho rysu, skutečný − zamíchaný v odstavci: B last 0,006, last2 0,017, first 0,042, second 0,051, délka 0,017, počet e 0,005, počet i 0,000, gallows 0,020, ch 0,000, počet o 0,000; A podobně (max second 0,033)
- kalibrace: písmena italštiny **+0,581**; délky italských slov +0,082; poslední písmena +0,092 → žádný jednoduchý rys nenese proud písmen; zbytek u first/second je ozvěna hraničních pravidel
- **kanál po řádcích** (řada řádků v odstavci bez prvního, skutečný − zamíchané řádky): B / A první glyf řádku +0,065 / +0,131, první glyf jádra +0,022 / +0,003, poslední glyf +0,004 / −0,004, první slovo 0,000 / 0,000, délka řádku +0,215 / +0,386 (= rozvržení stránky kolem kreseb); kalibrace italská písmena ve stejně dlouhé řadě +0,528 → proud písmen po řádcích není
- **H-seznam (pytel termínů přeskládaný pro grafickou návaznost):** percentil skutečného pořadí vnitřku řádku mezi 200 permutacemi podle hraniční tabulky (jádra, bez předpon): B 0,786 (35 % řádků v top 5 %), A 0,683 (18 %), **gen_a slovo po slově 0,787 (31 %)**, Crescenzi 0,737 (25 %), Platearius 0,680 (18 %) (u jazyků kruhové — tabulka z vlastního pořadí) → B je stejně „vyladěný“ jako volba slovo po slovu; globální přeskládání pytle není potřeba, H-seznam tímto testem nerozhodnut

## PŘEDREGISTRACE (30. 9., před získáním dat): popisky u obrazově spárovaných rostlin
- Páry farmacie ↔ herbář získá obrazové vyhledávání (agent, `scripts/plants/`), validované na 9 silných publikovaných párech (retrieval rank pravé herbářové stránky).
- Testovací množina: nové páry z obrazů (top-1 s odstupem od top-2 nad prahem stanoveným na validaci), s popiskem u farmaceutické kresby; **vyřazeny** páry koldarod, odalydary, loralody, daseky, chokam (už použité).
- Statistika: průměrný percentil nejmenší normalizované editační vzdálenosti popisku ke slovům spárované herbářové stránky mezi všemi herbářovými stránkami (stejně jako dřív). Nula 0,5; test jednostranný, α = 0,05, permutační (náhodné přiřazení stránek).
- Kontrola: stejná statistika pro 2. nejlepší obrazový kandidát (má dávat ~0,5, pokud jde o obsah vázaný ke konkrétní rostlině).

## Hrubá síla přes mechanismy (`scripts/bruteforce.py`, síto 19 faktů jako omezení)
- **kolo 1** (768 běhů): 8 jazyků × jednotka (písmeno / dvojice / slabika / slovo) × homofony 1/4/16 × volba (náhodná / podle hranice, β = 2) × nuly 0/0,5 × přeházení v řádku; qo-/o- jako konvence písma, hraniční kontext se nuluje na začátku řádku. Max 16/19 (písmeno, k = 4, nuly 0,5), průměr podle jednotky: písmeno 11,8, dvojice 10,3, slabika 9,5, slovo 8,6. **Jazyk nerozhoduje** (max 15–16 u všech 8). Padá: hraniční vazba, vazba v řádku, ABA.
- **kolo 2** (144 běhů, zjemnění): italština/latina/MHG × písmeno/dvojice × k 4/8/16 × nuly 0,5/0,7 × β 2/6 × nuly čerstvé / občas kopie slova ob jedno. **Max 18/19** (5 běhů: písmeno, k = 4 nebo 8, nuly 0,5, β = 6), každý mine jediný fakt těsně u hranice (rozptyl délky 1,766; hraniční vazba 0,147; top-10 0,16–0,17); dvojice písmen max 12; nuly 0,7 max 14.
- → **smysluplná šifra „písmeno na slovo + 4 homofony vybrané podle hranice + 50 % nul“ projde síto stejně jako text bez obsahu (gen_a 18/19).** Síto je vůči jazyku slepé → jazyk takhle najít nejde; rozhoduje omezení citlivé na jazyk (HMM útok) — kontrola síly s nulami běží.
- **KOREKCE:** `letter_hmm.py` je na písmenkovou šifru s nulami slepý — simulace (italština, 4 homofony… zde náhodné sady) + 50 % nul: skutečný − zamíchaný italština +0,006, latina −0,008, MHG +0,005; se 70 % nul −0,014 / +0,023 / +0,013. Dřívější „(b1) silně oslabena“ platí jen **bez nul**. Rodina „písmeno na slovo + výplň“ s nulami zatím prošla vším (síto 18/19). Nový útok s nulovými stavy: `null_hmm.py` (běží).
- **`null_hmm.py` (útok s nulovými stavy, sdílená emise nul, p učené EM):** simulace 0 % nul: italština +0,279 (latina 0,237, okcitánština 0,227, staročeština 0,181, MHG 0,159, kastilština 0,083); **50 % nul: +0,010 / +0,005 / −0,012 / +0,017 / −0,014 / −0,030, EM odhadne p ≈ 0,10 místo 0,5** → slepý; Voynich B +0,029…+0,050 u všech jazyků (hraniční ozvěna), A −0,031…+0,050 → **mez: písmenková šifra s náhodnými sadami homofonů a ~50 % nul je z ~23k slov statisticky nezjistitelná** (nelze potvrdit ani vyloučit; síto ani HMM ji od textu bez obsahu neodliší)

## Obrazové párování farmacie ↔ herbář (`plant_matches.md`, `scripts/plants/`, agent)
- DINOv2 ViT-S/14, okna herbářové stránky, max kosinus: validace na 9 silných párech **medián ranku 8 ze 129** (náhoda ~65), ranky 1, 84, 8, 54, 1, 69, 1, 10, 1 → 4/9 na 1. místě, p ~ 1e-4; CLIP (46) a barva+tvar (59) na úrovni náhody; 3 selhání = chyby segmentace
- nové páry: 26 kandidátů, ale margin pravé páry od šumu neodděluje → nástroj zúží hledání na ~10 stránek, sám páry neurčí
- automatické přiřazení popisků ke kresbám 0/4 na ověřených → **PŘEDREGISTROVANÝ TEST NEPROVEDEN** (nová množina párů s důvěryhodným popiskem je prázdná); zůstávají jen 4 ručně přiřazené, už použité
- závislosti přidané agentem: torch + torchvision (CPU index), open-clip-torch, timm; 108 nových skenů v `data/scans/`

# 1. 10. 2026 (nové vlákno, samostatný blok)

## Velikost cribu (jednorázové měření, bez skriptu v projektu)
- kruhový text zodiaku: 966 slov na 12 stránkách (61–124 na stránku), 567 typů, 441 jednorázových; na stránku jen 19–39 slov ze 100 nejčastějších typů textu
- stránky s určenou rostlinou (f9v, f6v, f21r, f27r, f35v): 86–116 slov, 35–47 z častých typů
- ve vítězné šifře z `bruteforce.py` nese zprávu ~100 typů (4 homofony × ~23 písmen), zbytek jsou nuly → 12 názvů po ~6 písmenech = ~70 omezení proti ~100 volným buňkám klíče + volné umístění → crib na zodiaku je nejspíš podurčený (odhad, test síly neproveden — viz níž, proč už není potřeba)
- **popisky nejsou z „písmenkových“ slov:** z 894 jednoslovných popisků je mezi 100 nejčastějšími typy textu 13 % (náhodné slovo textu 45 %), mezi 500 nejčastějšími 24 % (69 %); 47 % popisků se v odstavcovém textu nevyskytuje vůbec, 56 % nejvýš jednou → při b1 by popisky byly samé nuly nebo jiný systém

## Častá slova se shlukují (`scripts/dispersion.py`) — nový fakt, který síto 19 faktů nehlídalo
Míra: počty téhož slova ve dvou sousedních blocích textu, (c1 − c2)² / (c1 + c2), průměr přes 20 nejčastějších typů. Hod mincí (slovo padá všude stejně často) dá 1.
- bloky 100 / 200 / 400 slov: **Voynich B 1,33 / 1,54 / 2,04, A 1,30 / 1,42 / 1,67**; B zamíchaný 0,93 / 0,97 / 0,97
- **šifra b1** (písmeno → slovo, 4 homofony podle hranice, 50 % nul; ta, co prošla sítem 18/19): 0,98 / 1,00 / 1,00; latina k = 8: 0,93 / 0,91 / 1,07; bez nul 0,88 / 0,92 / 0,93; jednotka slovo 0,97 / 0,91 / 0,99
- písmena italštiny (Crescenzi) 0,93 / 0,97 / 1,07 → frekvence písmen jsou v textu rovnoměrné, šifra po písmenech to zdědí
- generátor bez obsahu `gen_a` 1,02 / 1,19 / 1,16 → taky moc rovnoměrný
- slova italštiny (Crescenzi) 1,22 / 1,38 / 1,42 → Voynichova častá slova se shlukují víc než italská
- typy 21–100: Voynich B 1,35 / 1,44 / 1,54, b1 0,92 / 1,01 / 1,12, gen_a 1,18 / 1,19 / 1,18, Crescenzi 1,40 / 1,46 / 1,59
- uvnitř jedné sekce a jedné ruky (kontrola = zamíchání uvnitř skupiny, 20×): hvězdy B písař 3 (10 376 slov) 1,25 / 1,50 / 1,70 proti 0,98 ± 0,06; herbář A písař 1 (7 967) 1,34 / 1,53 / 1,70 proti 0,95–1,03 ± 0,06–0,09; lázně B písař 2 (6 240) 1,54 / 1,72 / 1,89 proti 0,94–1,00 ± 0,05–0,10 → **5–10 směrodatných odchylek, není to rozdíl mezi sekcemi ani písaři**
- → **šifra po písmenech s pevným klíčem (b1) tímhle neprojde**; zachránit by ji mohla jen kolísající obliba homofonů — viz další oddíl

## Co ty shluky dělá (`scripts/burst_structure.py`, `scripts/pages.py`)
- shlukují se skoro všechna častá slova, ne pár: hvězdy `or` 2,7, `chey` 2,3, `chckhy` 2,3, `qokeey` 2,3, `okedy` 2,1; lázně `qokain` 2,4, `qokeedy` 2,4, `qokedy` 2,2. Výjimka: **`chedy`** (nejčastější slovo B) je rovnoměrné (0,95 hvězdy, 0,92 lázně), stejně `ol`, `l`, `chor` v A
- půlky stránek (30 nejčastějších typů; zamíchané ~1,0 ± 0,05): táž stránka / další stránka / vzdálená: hvězdy 1,45 / 1,56 / 1,81, **herbář A 1,14 / 1,43 / 1,64**, lázně 1,49 / 1,84 / 2,09 → v herbáři je jednotkou stránka (uvnitř skoro hod mincí), navíc pomalá složka (sousední stránky si jsou bližší než vzdálené); dlouhé stránky hvězd a lázní se mění i uvnitř
- **kdo chodí s kým** (korelace odchylek počtů po stránkách, práh 3 sd zamíchané kontroly): hvězdy 11 „společníků“ proti 1 „rivalovi“ (zamíchané 0,1 / 0,2), herbář A 8 / 0 (0,9 / 0,3), lázně 2 / 0 (jen 19 stránek)
- společníci si jsou tvarem podobní: hvězdy `okedy+qokedy`, `chey+chckhy`, `qokeey+okeey`, `okain+qokain`, `ar+okar`, `kain+lkain`; průměrná editační vzdálenost 1,7 (všechny dvojice 3,7), **stejný konec 91 %** (všechny 26 %); nejsilnější rivalové jsou rodiny proti sobě: `okeedy/kain`, `qokain/okeedy`, `qokeedy/kain`
- → po stránkách se nemění obliba jednotlivých slov, ale **celých rodin koncovek** (`-edy`, `-eey`, `-ain`). Šifra s kolísající volbou homofonu by dávala rivaly (slova téhož písmene se vytlačují), ne společníky; na společníky by homofony musely být uspořádané do tvarových rodin a písař by musel držet rodinu po celou stránku

## Která část slova nese stránku (`scripts/part_dispersion.py`)
Slovo = předpona + jádro + koncovka (`core_matching`). Kolísání četnosti nejčastějších hodnot mezi sousedními bloky po 200 slovech, nad šum hodu mincí:
- koncovky: hvězdy `ain` 17 %, `edy` 21 %, `eey` 30 %, `ey` 28 %; herbář A `y` 26 %, `ain` 20 %, `ol` 17 %, `dy` 33 %; lázně `edy` 14 %, `ain` 26 %, `eedy` 36 %
- předpony: `o` 18–30 %, `qo` 7–24 %, `d` 25–43 %
- jádra: `k` 8–28 %, `ch` 3–19 %, `lk` 17–24 %
- → **žádná část slova není rozprostřená rovnoměrně**, takže neprojde ani varianta „písmeno nese jádro, koncovka je volná“
- pozor: odhad informace u veličin s tisíci hodnot (celé slovo, jádro) je nespolehlivý (u herbáře A vyšlo jádro + koncovka > celé slovo, což nejde) — brát jen části s málo hodnotami
- **kalibrace** (prvních 6000 slov, bloky 100 / 400 slov, kolik blok „ví“ o koncovce se 16 hodnotami a o začátku se 7 hodnotami, mbit nad zamíchanou kontrolu; u jazyků koncovka = poslední 2 písmena, začátek = první písmeno):

| text | koncovka /100 | začátek /100 | koncovka /400 | začátek /400 |
|---|---|---|---|---|
| Voynich hvězdy B/3 | 139 | 46 | 90 | 21 |
| Voynich herbář A/1 | 110 | 73 | 57 | 25 |
| Voynich lázně B/2 | 102 | 60 | 52 | 39 |
| generátor gen_a | 21 | −2 | 2 | 2 |
| šifra b1 | 1 | −5 | 9 | −2 |
| Crescenzi (it.) | 56 | 20 | 31 | 9 |
| Herbarium Egerton (lat.) | 78 | 27 | 22 | 1 |
| Macer (lat., verš) | 27 | 7 | 5 | 3 |
| Platearius (lat.) | 52 | 15 | 26 | 8 |
| Macer kastilsky | 36 | 9 | 15 | 6 |
| staročeský herbář | 30 | 11 | 7 | 7 |
| Vertutz de las herbas (okc.) | 62 | 24 | 20 | 8 |
| Ricettario Galante | 30 | 9 | 18 | 10 |

- → Voynichova koncovka i předpona závisí na místě v textu **1,5–4× víc než koncovky a začátky slov ve skutečných herbářích**; oba přeživší kandidáti (text bez obsahu `gen_a`, šifra b1) jsou ploší. V jazyce nese koncovka mluvnici, a ta se s tématem skoro nemění; ve Voynichu se mění „počasí“ koncovek stránku od stránky.

## Počasí sleduje arch, ne pořadí čtení (`scripts/sheet_test.py`)
Složka = stoh přeložených archů. Dva listy jednoho archu ležely písaři na stole spolu, ale ve svázané knize jsou daleko od sebe (první a poslední list složky) a je na nich jiná rostlina. Dvojice stránek uvnitř jedné sekce, jazyka a ruky; vzdálenost 1 = dva vzorky téhož rozdělení (menší = podobnější), u vzácného slovníku kosinus bez 30 nejčastějších typů (větší = podobnější).

| herbář A, písař 1 (95 stránek) | dvojic | koncovky | předpony | častá slova | vzácný slovník |
|---|---|---|---|---|---|
| tentýž list (líc/rub) | 51 | 1,66 | 1,42 | 1,28 | 0,134 |
| tentýž arch, jiný list | 94 | 1,65 | 1,54 | 1,36 | 0,130 |
| sousední list, jiný arch | 118 | 2,15 | 2,51 | 1,53 | 0,098 |
| jinde ve složce | 262 | 2,19 | 2,60 | 1,53 | 0,095 |
| jiná složka | 3940 | 2,31 | 2,49 | 1,70 | 0,090 |

- permutační test (archy ve složce náhodně přiřazené listům, 2000×), „tentýž arch“ proti „jiný arch téže složky“: herbář A koncovky p ≤ 0,0005, předpony ≤ 0,0005, častá slova 0,003, vzácný slovník ≤ 0,0005; hvězdy B/3 (22 stránek, 6 archů) 0,0005 / 0,034 / 0,037 / 0,009; lázně B/2 (19 stránek, 5 archů) 0,0065 / 0,0025 / 0,0185 / 0,005; herbář B a farmacie: málo dvojic, bez síly (p 0,3–1)
- hvězdy: tentýž list 2,35 / tentýž arch 2,69 / sousední list z jiného archu 3,93 / jinde 4,53 (koncovky); lázně 1,99 / 2,37 / 2,81 / 3,21
- strana rozloženého archu nerozhoduje: herbář A stejná strana 1,60 / 1,42 / 1,35 / 0,128, opačné strany 1,70 / 1,66 / 1,36 / 0,131 (n = 47 + 47, v šumu) → jednotka je arch, ne jeho strana
- → **stránky téhož archu si jsou podobné stejně jako líc a rub jednoho listu, sousední listy z jiného archu už ne.** Dřívější „uvnitř listu 1,49 vs přes hranu listu“ je tentýž jev; „stránka má obsahově specifický slovník jako skutečný herbář“ (poslední námitka proti (a) v tabulce hypotéz) tím padá jako doklad obsahu: ten slovník patří archu, tj. kusu pergamenu, který písař popsal najednou, a ne rostlině.
- alternativa, kterou to nevylučuje: text vznikal po arších jako po samostatných čtyřstránkových celcích a dnešní vazba (vložení archů do sebe) je druhotná. I pak ale platí, že dnešní pořadí čtení není pořadí vzniku.
- z paměti, neověřeno: že Currierovy jazyky a ruce jdou po arších, je známé (Currier, Fagin Davis 2020); že podobnost textu jde po arších, mám dojem z fór a z práce o topic modelech (Sterneck, Polish & Bowern 2021) — před tvrzením „nové“ dohledat. Nové je nejspíš až srovnání s listem sousedním ve čtení a kalibrace proti herbářům.

## Kolik knoflíků má počasí (`scripts/sheet_climate.py`)
Profil archu = odmocniny podílů 16 koncovek, 7 předpon a 12 nejčastějších jader; hlavní osy proti stejným slovům rozdaným archům náhodně (200×).
- celý rukopis (50 archů): 1. osa 35× nad šum, nese 52 % kolísání nad šum; jeden konec `-edy`, `-eedy`, jádra `k`, `lk`, `qo-`, druhý `-or`, `-ol`, `d-`, holý konec, `-y` = známý přechod A→B. Archy na ní tvoří plynulou řadu: herbář A (složky A–G) → farmacie a pozdní herbář A (O, Q, S) → herbář B → hvězdy (T) → lázně (M); žádná mezera mezi „A“ a „B“
- uvnitř herbáře A písaře 1 (24 archů): **dvě stejně silné osy** (7× a 9× nad šum, dohromady 61 %) + další 4 kolem 3× nad šum. Osa 1: `-eey`, `-ey`, jádro `che`, bez předpony ↔ `-y`, jádro `kch`, `d-`. Osa 2: jádro `ch`, `-ain`, `-n`, bez předpony ↔ `y-`, `o-`, `-am`, `-al`, `-ar`
- hvězdy (6 archů): 1. osa 17× nad šum, 61 %; lázně (5 archů): 9×, 54 %
- → počasí není jeden posuvník (čas nebo zácvik), ale několik nezávislých; hlavní z nich přes celý rukopis je A→B

## Pozdní herbářové archy patří k farmacii (jednorázově)
Herbář A písaře 1 ve složkách O a Q (f87, f90, f93, f96; 10 stránek) proti ranému herbáři A (složky A–G, 85 stránek) a farmacii A (16 stránek); dvojice z téhož archu vynechány.
- pozdní herbář × farmacie: koncovky 2,17, častá slova 1,52, vzácný slovník 0,117
- pozdní herbář × raný herbář: 2,59, 2,03, 0,060
- raný herbář × farmacie: 2,34, 1,68, 0,069
- → stránka s kresbou rostliny z pozdní složky má slovník farmacie, ne herbáře: **text jde za výrobní dávkou, ne za tím, co je na obrázku**

## Dvě vrstvy slova (stabilní kostra + proměnlivá výplň)? — ne (`scripts/climate_features.py`, `scripts/layers.py`)
- podíl vlastní nejistoty rysu, který vysvětlí stránka (herbář A, 95 stránek): počet `e` před koncovým `(d)y` 9,2 %, `e` za lavicí `ch` 8,7 %, `a`/`o` před koncovým `l`/`r` 6,4 %, `q` před `o` 5,1 %, gallows uvnitř lavice (`ckh` proti `k`) 4,7 %, poslední znak 4,6 %, předpona 4,5 %; nejméně **délka slova 1,3 % a přítomnost gallows 1,1 %**. Hvězdy a lázně stejné pořadí konců žebříčku (gallows 0,6 / 0,9 %, délka 0,6 / 0,5 %)
- → nejvíc se s archem mění drobné pravopisné volby (kolik `e`, `a` nebo `o`, `q` ano/ne), nejmíň hrubý tvar slova
- z toho hypotéza „stabilní kostra ze souhláskových znaků + výplň `e o a y q i` podle nálady archu“. **Neprošla:** kolísání četnosti znaku mezi bloky po 200 slovech nad zamíchaná slova: `o` 11–14 %, `k` 11–13 %, `a` 15–20 %, `ch` 15–22 %, `l` 18–26 %, `d` 18–35 %, `n` 25–33 %, `e` 21–60 %, `s` 38–49 % → nejstabilnější jsou `o` a `k`, ale rovnoměrný není žádný znak
- shlukování 20 nejčastějších hodnot (sousední bloky 200 slov; hod mincí = 1):

| text | celé slovo | kostra (bez e o a y q i) | jen výplň | vzor gallows + lavice |
|---|---|---|---|---|
| Voynich herbář A/1 | 1,53 | 1,51 | 1,81 | 1,68 |
| Voynich hvězdy B/3 | 1,50 | 1,68 | 1,39 | 1,59 |
| Voynich lázně B/2 | 1,72 | 1,69 | 1,57 | 1,45 |
| generátor gen_a | 1,12 | 1,10 | 1,11 | 1,04 |
| šifra b1 | 1,00 | 1,03 | 1,03 | 0,86 |

- kalibrace (10 000 slov; celé slovo / jen souhlásky / jen samohlásky): Crescenzi 1,45 / 1,42 / 1,25; Platearius 1,70 / 1,51 / 1,33; Herbarium Egerton 1,43 / 1,37 / 1,35
- → **žádná vrstva slova se nechová jako rovnoměrný proud**; míra shlukování častých slov sama o sobě je jako ve skutečném textu (1,4–1,7). Co je jiné než v jazyce: mění se *přípony* (viz kalibrace koncovek výše) a jednotkou je arch.

## Síto rozšířeno na 21 faktů (`facts.py`, sdílené míry v `burst.py`, dělení slova v `word_parts.py`)
- `frequent words in bursts` (20 nejčastějších slov, sousední bloky 200): rozsah 1,25–2,0; půlky B 1,62 / 1,35; italština 1,16
- `ending climate (mbit)` (kolik blok 100 slov ví o koncovce nad zamíchanou kontrolu): rozsah 70–200; půlky B 175 / 125; italština 7
- B 21/21 na obou půlkách, italština 2/21
- `gen_a`: 18/21 (padá podíl jednorázových slov 0,52, shluky ~1,1, počasí koncovek ~20); šifra b1 by padala na obou nových

## Generátor s pamětí archu (`scripts/gen_c.py`) — opisování samo nestačí
`gen_a` + každé slovo s pravděpodobností `copy` opsané z náhodného místa téhož „archu“ (1100 slov) a s pravděpodobností `mutate` obměněné (koncovka nebo předpona jiného slova z archu, nebo dopsání od náhodného znaku podle pravidel písma).
- mřížka copy 0,2 / 0,4 / 0,6 × mutate 0,3 / 0,6 × místní slovník ano/ne: **nejvýš 18/21**; shluky 1,03–1,19 (třeba ≥ 1,25), počasí koncovek 9–67 mbit (třeba ≥ 70), podíl jednorázových slov 0,46–0,54 (třeba ≥ 0,58); při copy ≥ 0,4 navíc padá `ch` s předponou (obměna předpon je moc volná)
- → náhodné opisování z celého archu se ředí novými slovy a stav archu neudrží. Voynichův arch má opravdu **jiné nastavení** (parametr), ne jen ozvěnu vlastního začátku. Timm–Schinnerovo vysvětlení „místní podobnost = opisování“ by muselo opisovat mnohem víc a zblízka, a to už dřív vyloučilo opakování ob slovo (ABA 49×).

## Typologie koncovek (nápad RemoteFox, `scripts/ending_typology.py`)
Vzorky po 10 000 slovech z 33 jazykových skupin `data/period` (až 3 na jazyk); koncovka = poslední 1–2 písmena (u Voynichu glyfy), kmen = slovo bez posledního písmene.
- kalibrace: 54 z 82 vzorků má jako nejbližšího souseda vzorek téhož jazyka; dva vzorky jednoho jazyka jsou od sebe 0,6 (medián, v násobcích rozptylu mezi jazyky), různé jazyky 3,2 → míra jazyk zčásti pozná
- Voynich: nejbližší ligurština (texty s odpadlými koncovými samohláskami) 4,4–5,0, italské lékařské texty 4,4–6,2, italština 4,8–6,1 → **dál než typické dva různé jazyky od sebe; mimo rozsah všech 33 skupin**

| | konců na 90 % slov | bitů v posledních 2 znacích | konců na kmen | nejistota konce při známém kmeni | typů se sourozencem |
|---|---|---|---|---|---|
| Voynich A | 23 | 4,54 | 2,92 | 0,91 | 0,41 |
| Voynich B hvězdy | 16 | 3,98 | 2,57 | 0,67 | 0,40 |
| Voynich B ostatní | 14 | 3,80 | 2,23 | 0,50 | 0,34 |
| rozsah jazyků | 44–201 | 5,18–7,42 | 1,35–2,43 | 0,14–0,58 | 0,13–0,30 |
| italština | 70 | 6,20 | 1,99 | 0,49 | 0,28 |
| furlanština | 120 | 6,83 | 2,43 | 0,58 | 0,27 |
| stará čeština | 156 | 7,19 | 1,86 | 0,34 | 0,23 |
| kastilština | 48 | 5,63 | 1,46 | 0,19 | 0,15 |
| střední angličtina | 77 | 6,30 | 1,59 | 0,28 | 0,14 |

- → kombinace **málo různých konců × skoro každý kmen bere skoro každý konec** nemá žádný jazyk: čeština má konců hodně, ale kmen z nich bere pár; Voynich má konců 3–10× míň a kmen jich bere nejvíc ze všech. To je šablona, kde se konec přidává k čemukoli, ne skloňování. Jazyk se takhle určit nedá (a po včerejšku ani nemá: slovo ≠ slovo jazyka), ale je to další číslo mimo rozsah jazyků.
- sada je silně románsko-germánská; chybí turkické, arménština, lidová řečtina, slovanské z Dalmácie, albánština, berberština, maltština, koptština, syrština, ge'ez, maďarština, gruzínština, baskičtina → agent je stahuje (`MANIFEST_mediterranean.md`), pak zopakovat tuhle typologii, zisk slova (`lm_scan.py`) a kalibraci počasí koncovek

## OPRAVA po skenu všech textů (`scripts/burst_scan.py`, `data/burst_scan.tsv`) — RemoteFox: „používej všechny vždycky“
Všech 412 dobových textů ≥ 12 000 slov, prvních 8 000 slov, stejná definice pro jazyky i Voynich (koncovka = poslední 2 znaky, 15 nejčastějších + ostatní; začátek = první znak, 6 + ostatní).

| | shluky | počasí koncovek | počasí začátků | konců na 90 % | konců na kmen |
|---|---|---|---|---|---|
| Voynich herbář A/1 | 1,53 | 143 | 82 | 24 | 3,03 |
| Voynich hvězdy B/3 | 1,46 | 106 | 64 | 15 | 2,47 |
| Voynich lázně B/2 | 1,72 | 91 | 75 | 11 | 1,95 |
| 412 textů: 5 % / medián / 95 % / maximum | 1,04 / 1,31 / 1,79 / 2,78 | 28 / 60 / 126 / 280 | 3 / 17 / 48 / 205 | 38 / 54 / 155 / 206 (minimum 32) | 1,24 / 1,54 / 1,95 / 2,29 |

- **řekla jsem „koncovky se ve Voynichu mění s místem 1,5–4× víc než ve skutečných herbářích“ — to platilo jen pro 8 vybraných textů.** Na celé sadě dosáhne nejnižší Voynichovy skupiny 72 z 412 textů u počasí koncovek, 99 u shluků, 12 u počasí začátků, 9 u obou počasí zároveň. Voynich je v horní části rozdělení (koncovky kolem 80.–97. percentilu, začátky nad 95.), **ne mimo ně**.
- kdo je nahoře: `castilian_propietatibus_rerum` (encyklopedie; 280 / 205), `castilian_libro_cruces` a `castilian_judizios_estrellas` (astrologie), `enhg_landregister_sorau` (pozemková kniha = seznamy), `arabic_razi_mansuri`, `hebrew_ralbag_torah`, Gordoniův *Lilium medicinae* → texty ostře členěné na hesla, tabulky a seznamy. Voynich se v tomhle chová jako **heslovitý nebo seznamový text**, ne jako souvislá próza (medián 60 / 17).
- **co mimo rozsah zůstává:** konců na 90 % slov 11–24 (nejméně ze všech textů 32, kastilské naučné spisy) a u A a hvězd konců na kmen 3,03 a 2,47 (maximum textů 2,29, furlanština); lázně 1,95 jsou v rozsahu (95. percentil)
- shluky častých slov (1,46–1,72) má 99 textů → samo shlukování je běžná vlastnost skutečných textů; proti šifře b1 a `gen_a` to platí dál (oba ~1,0–1,2), ale není to nic nejazykového
- důsledek pro síto: fakt `ending climate` s rozsahem 70–200 odliší Voynich od `gen_a`, b1 a od průměrné prózy, ne od jazyků obecně
- po dotažení nových skupin (`MANIFEST_mediterranean.md`) pustit znovu `burst_scan.py`, `lm_scan.py`, `ending_typology.py`

## Lámání šifer (RemoteFox: „chce to zkusit crackovat ty šifry“)
### 3. 10. 20:48 · Čtení „část slova = písmeno“ (rozvláčná šifra s více tvary na písmeno, mezery jsou výplň)
Slovo = předpona + jádro + koncovka, každá neprázdná část je jeden znak šifry → slovo nese 2–3 písmena. `chunks.py` dřív vyloučil jen variantu s jednou pevnou skupinou na písmeno a mezerami = hranicemi slov.
- řádově sedí: B 1220 typů částí, 5,5 bitu na část (písmena jazyků 3,85–4,66 při 22–41 typech); 2,4 části na slovo
- vazba sousedních částí (40 nejčastějších + ostatní, nad zamíchané): B 1,37 / 0,60 / 0,30 bitu na vzdálenost 1 / 2 / 3, A 1,12 / 0,42 / 0,17; písmena ve 40 jazykových skupinách (včetně nově stažených: baskičtina, berberština, koptština, staroslověnština, syrština) 0,28–0,93 / 0,09–0,33 / 0,03–0,13 → surově je vazba silnější než u písmen kteréhokoli jazyka, což by šifra s více tvary neuměla (ta vazbu jen ředí)
- většinu ale dělá samo střídání předpona → jádro → koncovka. **S pevným typem dvojice:** B 0,36 / 0,05 / 0,035, A 0,29 / 0,04 / 0,035 → vzdálenost 1 na dolním okraji jazyků (hebrejština 0,28, arabština 0,36), vzdálenost 2 pod všemi (nejméně 0,087) = obraz „písmena zředěná mnoha tvary“ → **nerovností se to vyloučit nedá**
- proti: uvnitř slova je vazba 2–4× silnější než přes mezeru (B jádro → koncovka 0,60, předpona → jádro 0,26; koncovka → předpona dalšího slova 0,15, koncovka → jádro 0,16); u písmen s mezerami jako výplní by byla všude stejná
- útok: `scripts/parts_hmm.py` (skrytá písmena jazyka s pevnými přechody, učí se jen „která část zapisuje které písmeno“; kontroly: jazyk pozpátku, `gen_a`; kalibrace: italština zašifrovaná inventářem částí B, i s 30 % nul) — výsledky níž
- **1. běh `parts_hmm.py` (bez znalosti typu části) — NEPLATNÝ, past:** kalibrační šifra z italštiny dala italštinu poslední (+0,40; MHG +0,51, stará čeština +0,49, kastilština +0,46), dopředu ≈ pozpátku; Voynich B +0,53…+0,73, A +0,49…+0,64, `gen_a` +0,59…+0,68. Model vydělává na rytmu předpona → jádro → koncovka, který sedne na rytmus souhlásek a samohlásek každého jazyka. Stejná past u čtení po glyfech (Voynich i `gen_a` +0,42…+0,65 u všech jazyků, simulace jen +0,07…+0,11). Čtení po slovech tuhle past nemá: simulace italština první (+0,159, latina +0,152), s 30 % nul −0,02…−0,05 (slepé, jako včera), Voynich B +0,004…+0,041, A a `gen_a` záporné.
- oprava: typ části dostane model zadarmo, učí se P(tvar | písmeno, typ části)
- **2. běh `parts_hmm.py` (typ části daný modelu zadarmo):** kalibrační šifra z italštiny +0,035…+0,044 u všech 6 jazyků (italština +0,040, vyčnívá jen rozdílem dopředu − pozpátku +0,024 proti +0,009…+0,011); s 30 % nul −0,004…+0,002 (slepé). Voynich B +0,149…+0,194, A +0,126…+0,156, `gen_a` +0,138…+0,170; dopředu − pozpátku u Voynichu −0,023…+0,026 (šum) → **vazby mezi částmi slova jsou stejné jako u textu bez obsahu se stejnými pravidly stavby slova; stopa písmen žádná.** Síla metody při ~1200 tvarech na 21 písmen je malá, takže to čtení nevylučuje; říká, že nic nad stavbu slova tam vidět není.

### 3. 10. 20:48 · Co šifra po písmenech nemůže skrýt: součet tvarů jednoho písmene je rovnoměrný (`scripts/stable_classes.py`) — METODA NEKALIBROVANÁ
- myšlenka: ať má písmeno jakkoli mnoho tvarů a ať obliba mezi nimi po arších jakkoli kolísá, součet jejich počtů v bloku sleduje stálou četnost písmene → mezi počty symbolů musí být tolik „tichých směrů“, kolik je písmen
- 1. běh (40 nejčastějších symbolů + ostatní): neplatný, sloučení zbytku do „ostatní“ skupiny roztrhá; vzorky jazyků slepené z více děl nemají rovnoměrná ani písmena
- 2. běh (jen vyčerpávající sady: koncovka a předpona každého slova; jednotlivé texty): kalibrační šifra s 21 písmeny dala podle přísného kritéria (pořadí proti pořadí) 5 tichých směrů ze 49, podle volného (uvnitř pásma šumu) 34 → **počet skupin se takhle spolehlivě určit nedá**
- co drží bez ohledu na kritérium: nejtišší směry Voynichových koncovek kolísají 1,2–2,0× nad zamíchanou kontrolu (předpon 1,5–1,9×), u šifry s kolísajícími tvary 0,5–1,1×, u `gen_a` 1,0–1,2×; písmena 449 jednotlivých textů: medián 72 % tichých směrů (přísně), nikdy ≤ 10 %; poslední písmena slov týchž textů: medián 0 %
- → Voynichovy koncovky a předpony se chovají jako konce a začátky slov skutečných textů, ne jako součty tvarů písmen

## Úklid dokumentů (RemoteFox: „menší set dokumentů“)
- kořen: `README.md` (mapa), `KARTA.md` (krátký výstup pro člověka); `docs/FACTS.md` (všechna měření), `docs/HYPOTHESES.md`, `docs/JAZYKY.md` (generuje `scripts/corpus_table.py`), `docs/log.md`; rešerše v `docs/reserse/`, starší lidské texty v `docs/vystupy/`, překonané v `docs/archiv/`
- nové jazykové skupiny (agent, `data/period/MANIFEST_mediterranean.md`): 53 textů, 17 skupin — kumánština, stará turečtina, arménština, lidová řečtina, Dioskoridés, chorvatština, staroslověnština, albánština, stará maďarština, maltština a berberština (moderní náhrady), koptština, syrština, ge'ez, gruzínština, baskičtina, sicilština; celkem 51 skupin, 618 textů, 34,7 mil. slov
- `scripts/sieve_scan.py`: celé síto 21 faktů na každý text (RemoteFox: „chová se nějaký jazyk takhle?“) — výsledky níž

## Skeny přes rozšířený korpus (450 textů ≥ 12 000 slov, 48 skupin se vzorkem)
- `burst_scan.py`: shluky 5 % / medián / 95 % / maximum 1,05 / 1,31 / 1,80 / 2,78 (Voynich 1,46–1,72; dosáhne 113 textů); počasí koncovek 29 / 62 / 126 / 280 (Voynich 91–143; 80 textů); počasí začátků 3 / 17 / 48 / 205 (Voynich 64–82; 12 textů); konců na 90 % slov nejméně 30 (lidová řečtina, Machairas), medián 56 (Voynich 11–24 → **pořád mimo**); konců na kmen nejvýš 2,39 (staroslověnský žaltář), 95 % 2,00 (Voynich A 3,03, hvězdy 2,47 mimo; lázně 1,95 uvnitř)
- nové skupiny, počasí koncovek / konců na 90 % / konců na kmen: turečtina 96 / 72 / 1,57; arménština 50 / 101 / 1,49; lidová řečtina 106 / 34 / 1,52; chorvatština 78 / 83 / 2,32; staroslověnština 58 / 96 / 2,25; albánština 38 / 63 / 1,55; maďarština 69 / 58 / 1,57; berberština 72 / 64 / 1,30; koptština 74 / 111 / 1,36; syrština 84 / 89 / 1,81; ge'ez 77 / 814 / 2,00; gruzínština 136 / 57 / 1,26; baskičtina 75 / 52 / 1,35; sicilština 58 / 44 / 1,82; maltština (moderní věty) 36 / 112 / 1,51
- `ending_typology.py`: 83 ze 120 vzorků najde svůj jazyk; Voynich nejblíž ligurština 3,4–4,4, sicilština 3,2–4,3, italština 3,8–5,5 (dva vzorky jednoho jazyka 0,4, různé jazyky 2,7) → mimo všech 48 skupin
- vazba sousedních písmen ve 44 skupinách beze změny rozsahu (0,28–0,93)
- `lm_scan.py` a `sieve_scan.py` (celé síto na každý text) ještě běží

## Je mezera něco jiného? (RemoteFox) — `scripts/space_info.py`
- smazat mezery a vracet je jen podle 2 glyfů vlevo a 2 vpravo (učeno na sudých blocích řádků, zkoušeno na lichých)
- Voynich: mezer 20–23 % spár; přesnost 94,1 % (herbář A), 96,1 % (hvězdy), 96,5 % (lázně) proti 77–80 % u „vždy žádná mezera“; okolí odstraní 68 / 78 / 80 % nejistoty mezery; `gen_a` 78 %
- 450 textů: 5 % 42 %, medián 58 %, 95 % 65 %, maximum 83 % (kastilské astronomické tabulky); nad 70 %: šachová a astrologická pojednání, pozemková kniha, kuchařka
- → mezera je ve Voynichu určená okolními znaky víc než ve všech textech kromě jednoho; „slovo“ je z velké části vedlejší produkt pravidel písma (kde smí který znak stát). Zbylých 4–6 % mezer z okolí určit nejde.

## Je gallows oddělovač? (RemoteFox: „to H je tam podezřele často“) — `scripts/gallows_split.py`
- mezery zahozené, glyfy řádku řezané před každým gallows (podíl gallows 12 % glyfů): B 14 287 kusů, 6 521 typů, 85 % jednorázových, 7,3 glyfu, zisk tříd 0,223, **zisk kusu 0,000**; A 0,001; s gallows vypuštěným 0,000; řez před `ch` / `d` 0,000
- kalibrace: 450 textů se smazanými mezerami, řez před písmenem se stejným podílem: zisk kusu 5 % 0,018, medián 0,094, 95 % 0,349; u nuly jen žalmy v ge'ez a několik veršovaných textů (0,001–0,008)
- → kusy mezi gallows na sebe nenavazují o nic víc než slova mezi mezerami; gallows se v tom neliší od jiného stejně častého znaku
- poznámka k „reverznímu p“ (EVA `y`, tvar 9): v latinských rukopisech je znak tvaru 9 zkratka — na začátku slova *con-/com-*, na konci *-us*; ve Voynichu stojí `y` na konci slova v 87 % a jako předsazený znak na začátku řádku. Z paměti, neověřeno v literatuře; že Voynichovy znaky vycházejí z latinských zkratek, je známý postřeh.

