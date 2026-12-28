# Log

Dvě části. **Vyprávění** říká po nocích, co se dělalo a co z toho vyšlo, psané tehdy a neopravované zpětně (platný stav je v `KARTA.md`, `docs/FACTS.md` a `EXPERIMENTY.md`). **Záznamy měření** jsou chronologický zápis čísel, jen se připisuje na konec.

# Vyprávění

## Voynich: deník dvou nocí

*Psáno 30. 9. 2026 ve tři ráno. Čísla, tabulky a skripty jsou v `log.md`, `README.md`, `constraints.md` a `scripts/`; tohle je příběh.*

### 3. 10. 20:48 · Pravidlo hry

Voynichův rukopis nikdo nepřečetl sto let, tak ho nečteme. Vyškrtáváme, **co to být nemůže**. Každý test má dvě pojistky: nejdřív ho pustím na textu, kde odpověď známe (italština zašifrovaná známou šifrou, čeština, latina), a na zamíchaném textu (stejná slova v náhodném pořadí). Když test neumí najít známou odpověď, jeho verdikt nad Voynichem nebereme. Tímhle sítem propadla spousta „objevů“ — a ty jsou tu taky, protože vědět, co nefunguje, je polovina práce.

### 3. 10. 20:48 · Noc první: co to není

Začali jsme s dvaceti pěti testy. Většina z nich škrtala:

- **Není to obyčejná záměna písmen** latiny, italštiny, češtiny ani ničeho dalšího. Znaky Voynichu mají pevná místa ve slově (`q` skoro vždy na začátku, `n`, `m`, `y` na konci), žádná abeceda tohle nemá. A text je příliš předvídatelný: na znak připadá o třetinu až polovinu méně informace než v jakémkoli jazyce.
- **Není to záměna celých slov ani slabik**, nejsou to přeházená písmena, přeházená slova, slitý a znovu rozsekaný text ani dětská výplňová řeč „la-ma“.
- Znaky `k`/`t`, `ch`/`sh`, `p`/`f` jsou **varianty téhož**: nic nepředpoví, který z nich písař použije, a má to „setrvačnost ruky“ — jako když člověk píše `ž` jednou tak a jednou jinak. Jeden z pěti písařů píše dvojité `ii` ve třech čtvrtinách případů, ostatní v polovině.
- Nápad RemoteFox z dětství — šifra, kde každé písmeno má dva zápisy a vybírá se náhodně — dokáže srazit přirozený jazyk na úroveň Voynichu. Nevyloučeno, jen to samo nestačí.
- Zdobné `p`/`f` značí začátek odstavce, jako iniciála.

Zbyl obraz: skutečný jazyk, zapsaný naučeným písmem slovo po slově, úsporně.

### 3. 10. 20:48 · Noc druhá: co to je

#### Koncovky nejsou gramatika

V jazycích se skloňováním mají sousední slova často stejnou koncovku (*dobrá žena*, *casas blancas*). Postavila jsem umělé kontroly — „razítko“ (koncovka losovaná náhodně) a „setrvačnost“ (písař opakuje poslední koncovku) — a všechny se chovaly přesně podle předpovědi. Voynich B: shoda sousedních koncovek o 4 % nad náhodou. Jazyky: o 8 až 71 %.

Pak přišlo **řízení**: v latině slovo *in* určuje, jak skončí slovo za ním. Změřila jsem, kolik předchozí slovo řekne o koncovce dalšího. Voynich: nejméně ze všech 24 jazyků, a dokonce méně než umělá kontrola, kde má každé slovo náhodnou, ale pevnou koncovku. **Koncovky Voynichu nikdo neřídí.**

#### Řádek je celek

Tohle byl nejhezčí moment noci. Uvnitř řádku jsou slova provázaná — hlavně známým pravidlem, že po slově na `-y` často přijde slovo na `qo-` (4× častěji než jinak). **Přes konec řádku to pravidlo neplatí vůbec.** A nejen to: zmizí i veškerá vazba mezi slovy. Italská próza zalomená do stejně dlouhých řádků si vazbu přes konec řádku drží; italština, kde je na každém řádku jeden úsek věty, ji ztratí stejně jako Voynich.

Přitom řádky vyplňují šířku stránky, takže to není „jedna věta na řádek podle potřeby“. První slovo řádku má **přidaný znak navíc** (`y`, `s`, `d` — po jeho odříznutí je z něj běžné slovo v 90 % případů) a poslední slovo končí nápadně často na `-am` — a to `-am` bere místo několika různým koncovkám najednou. Vypadá to jako **zkratka na konci řádku**, přesně jak to dělali středověcí písaři, když potřebovali dorovnat řádek.

Rým jsem zkontrolovala na Dalimilově kronice (rým tam vyskočí 3,5–6×) — ve Voynichu žádný.

#### Třicet milionů slov

Na řadu přišly pořádné srovnávací texty: poslala jsem čtyři agenty stahovat všechno z let 1300–1500: arabské lékařství (Ibn Sína, Ibn al-Bajtár), hebrejštinu, perštinu, kastilské herbáře, latinu, italštinu, katalánštinu, okcitánštinu, němčinu ve dvou vrstvách, střední angličtinu, holandštinu, polštinu a **devadesát staročeských děl** (Křišťan z Prachatic, lékařství, Hus, Štítný). Maďarštinu se nepovedlo sehnat v použitelné podobě, benátštinu taky ne — což je škoda, protože kresby ukazují právě na severní Itálii.

Na těch korpusech vyšlo nejzajímavější zúžení: jazyky se silnou shodou koncovek (španělština, portugalština, katalánština, čeština, polština, okcitánština) ji mají i tehdy, když se zapíšou bez samohlásek — koncové `-s`, `-r`, `-ch` přežijí. Italštině zápis bez samohlásek shodu smaže. **Pokud** koncovky Voynichu kopírují skutečné koncovky slov, zbývá germánský jazyk, angličtina, francouzština, nebo italština či latina bez samohlásek. Jenže o kus dál se ukázalo, že koncovky nejspíš nic nekopírují — takže tohle zúžení stojí na vratkých nohách, a píšu to tu otevřeně.

Stará čeština vychází daleko. Česká stopa Voynichova rukopisu je v jeho majitelích (Rudolf II., Hořčický, Marci), ne v jazyce.

#### Soustava na hranici slov

Pravidlo `-y → qo-` se ukázalo být jen jedním řádkem celé tabulky. Když se vezme **totéž jádro slova** a sleduje se, jak začíná podle toho, čím skončilo slovo před ním:

- po `-y` přijde `qo-`, `s-` nebo `d-`,
- po `-ain` přijde `o-` nebo `ch-`,
- po `-r`, `-l`, `-s` stojí jádro holé,
- po `-o` holé nebo `d-`.

Uvnitř řádku to platí, přes konec řádku ne. A směr je **dopředný**: mění se začátek slova podle konce předchozího, ne naopak — kalibrace na řečtině (kde pohyblivé *ν* funguje obráceně) vyšla správně. Poslední znak předchozího slova navíc předpoví začátek dalšího líp než to, *jaké* slovo předcházelo; v evropských jazycích je to naopak. Jedinou výjimkou byla řečtina s jejími pravidly na hranici slov.

Takhle se chovají jazyky, kde se slova v jednom proudu řeči hláskově spojují — sanskrtské *sandhi*, keltské mutace, italské zdvojení souhlásky po určitých slovech (*a llui*, *e lla* — stará italština to místy i píše). Na pauze se spojování přeruší. A řádek Voynichu se chová jako úsek řeči.

Zkusila jsem to i zkalibrovat na skutečném psaném spojování: římská kronika ze 14. století (Anonimo Romano) opravdu píše *a llui*. Jenže tam zdvojení spouštějí **konkrétní slova** (*e*, *che*, *sì*) — celé předchozí slovo řekne o zdvojení třikrát víc než jeho poslední písmeno. Ve Voynichu je to naopak: rozhoduje tvar nebo zvuk posledního znaku, ne to, o jaké slovo jde. Italské zdvojení to tedy není; spíš pravopisné nebo zvukové pravidlo řízené koncem slova, jako v řečtině.

A není to zvyk jedné ruky. Písaři 2 a 3 — jiné ruce, jiné sekce (lázně a recepty) — mají tu tabulku skoro totožnou. Písař 1, který píše „jazykem A“, má stejnou soustavu až na **jediný řádek**: po koncovce `-ain` u něj nic zvláštního nenásleduje, zatímco v B po ní přijde `o-` nebo `ch-` a `qo-` se jí vyhýbá. Slavné Currierovo rozdělení na „jazyky“ A a B se tady chová jako dvě nářečí, která se liší v jednom pravidle výslovnosti — ne jako dvě různé šifry.

A začátek řádku do toho zapadá. Značka na začátku řádku (`y-`, `d-`, `s-`, `o-`) není libovolná: před jádrem na `ch` stojí `y-` nebo `d-`, před `k` stojí `y-` nebo `o-`, před `a` stojí `d-` nebo `s-`, před `o` stojí `s-`. Všechny ty začátky — `qo-`, `o-`, `ch-`, `d-`, `y-`, `s-` i holé jádro — se dají popsat jako **tvary jedné sady**, mezi kterými vybírá to, co stojí vlevo: konec předchozího slova, nebo pauza na začátku řádku. Přesně tak fungují keltské mutace nebo předsazené hlásky po pauze.

Nejčistší pohled na celou soustavu přišel, když jsem se podívala jen na jádra začínající gallows `k`. Ta mají tři podoby — `k…`, `ok…`, `qok…` — a podobu určuje konec předchozího slova: po souhláskovém konci (`-n`, `-r`, `-s`) se vloží `o` (`ok…` v 60–75 %), po `-o` se nevloží nic (holé `k…`), po `-y` přijde `qo`. Jádra začínající `ch`, `d`, `s`, `y` nebo `a` předponu nedostanou nikdy. Vypadá to jako vkládání pomocné samohlásky mezi dvě souhlásky na hranici slov — a znaky `ch`, `d`, `s`, `y`, `a` by pak na začátku slova fungovaly jako samohlásky. A celé to stojí na skutečných mezerách: nejisté mezery přepisu (kde si přepisovač nebyl jistý) se chovají jako spoje uvnitř slova, přesně jak nedávno ukázali Rozanova a Temerev.

A ještě jedna zkouška, kterou jsem si zadala v noci: popisky u obrázků jsou osamocená slova, žádný soused je neovlivňuje. Jestli jde o hláskové spojování, měl by v nich být jeden stálý „slovníkový“ tvar. A je: jádra na `k` mají v popiscích v 92 % tvar `ok-` (v zodiaku v 99 %), zatímco v souvislém textu se mění podle souseda. Druhé možné čtení bylo, že `o-` u jmen funguje jako člen nebo značka jména. To se dalo rozhodnout: kdyby šlo o značku jména, dostala by ji v popiscích i jádra, která ji v textu nikdy nemají (na `ch`, `d`, `s`, `a`). Nedostávají — `o-` mají v popiscích zase jen jádra na `k`, `l`, `r`, `p`, `e`. Je to tedy hláskové pravidlo: `o` jako pomocná samohláska před určitou třídou začátků, která vypadne po předchozím `-o` a po `-y` se změní na `qo`.

Poctivě také: asi polovina vazby přes mezeru jde na vrub krátkých kousků slov, u kterých je mezera nepovinná (`sain` i `s ain`, `rain` i `r ain`). Zbytek ale zůstává a mezi dlouhými slovy je pořád dvakrát až pětkrát silnější než v jakémkoli jazyce.

A tady přišla, ve čtyři ráno, zatím nejzajímavější shoda s konkrétním jazykem. Stará toskánská italština píše před slova začínající *s* + souhláskou pomocné *i* — ale jen když předchozí slovo končí souhláskou: *in iscuola*, *per istrada*, *ad isperare*, ale *la scuola*. V Boccacciovi a dalších dobových textech je *i-* po samohlásce v 5 % případů, po *-n* a *-r* v polovině, po *-d* v 91 %. Voynich dělá se svým `o-` před jádry na `k` totéž: po souhlásce `ok-` v 60–75 %, po `-o` skoro nikdy. Benátština tohle pravidlo nepíše.

Je to shoda **typu pravidla**, ne důkaz jazyka — Voynich ho uplatňuje u mnohem větší skupiny slov a má navíc `qo-` po `-y`, které italština nezná. Ale je to první pravidlo Voynichu, které má psanou obdobu v evropském jazyce té doby. A zkontrolovala jsem ostatní jazyky: španělština, portugalština, katalánština i aragonština mají pomocné *e-* napořád (*escuela*), bez ohledu na souseda; okcitánština skoro taky. **Podle souseda ho vkládá jen italština** (po souhlásce 55 %, po samohlásce 10 %) — a přesně tak se chová Voynich. Jeden rozdíl zůstává: v italštině *i-* spouštějí hlavně čtyři slova (*per, in, con, non*), kdežto ve Voynichu kterékoli slovo se správnou koncovkou. Voynich tedy zapisuje spojování obecně, jako by někdo foneticky zapisoval souvislou řeč, zatímco italský pravopis ho zachycuje jen po pár předložkách.

#### Kde sedí smysl

Poslední test noci: vazba mezi sousedními slovy rozdělená na začátky, jádra a konce. V jazycích nesou kus vazby koncovky (italština 121, čeština 172). Ve Voynichu nesou koncovky skoro nic (12–20) — a **jádra nesou tolik, kolik kmeny přirozených slov** (100–113). Smysl, ať je jakýkoli, sedí v jádrech.

#### Tak jaký je to jazyk?

Ve čtyři ráno přišla prosba: zkus najít jazyk. Postavila jsem určení jazyka, které se nedívá na písmena (ta mohou být šifrovaná, zkrácená, bez samohlásek), ale na **chování slov**: kolik textu pokryje deset nejčastějších slov (jazyky s mnoha předložkami a členy jako italština nebo angličtina hodně, jazyky se skloňováním jako latina nebo čeština málo), jak moc spolu souvisejí sousední slova, jak se opakovaná slova shlukují. Na 24 dobových jazycích rozdělených na půlky to spolehlivě pozná **rodinu** jazyka.

Voynich nesedí přesně na nic — je od všech jazyků dál, než jsou jazyky od sebe navzájem, a pořadí nejbližších se mezi dvěma půlkami samotného Voynichu mění. Ale směr je stabilní: **západoevropský jazyk s mnoha malými slovy a málem koncovek** — okcitánština, francouzština, italština zapsaná bez samohlásek. Arabština a hebrejština jsou vždycky nejdál; latina ani čeština se nepřiblíží nikdy. Totéž ukázalo přímé měření informace na slovo: Voynich nese asi 9 bitů na slovo, přesně jako francouzština nebo italština a okcitánština bez samohlásek.

Můj nejlepší odhad, pořád jen odhad: **lidový románský jazyk z jihu Francie nebo severní Itálie, zapsaný úsporným písmem.** Chybí benátské a lombardské texty, abychom to mohli zkusit přímo — agent je právě shání.

#### Šablona, která vycpává

V každém jazyce jsou nejčastější slova krátká (*a, e, di, la*) — Zipfův zákon zkracování. Ve Voynichu B jsou nejčastější slova stejně dlouhá jako průměr, přesně jako kdyby šlo o kódový slovník. Jenže když se ze slov odloupne předpona a koncovka, zbudou **jádra, a ta zákon splňují** úplně stejně jako slova v jazycích. Častá slova jsou krátká jádra (často jediný znak, pětina dokonce prázdná), která šablona obalí na plnou délku. Tím se vysvětluje i to, proč jsou voynichovská slova tak stejně dlouhá.

A jedna oprava k sobě: koncovky nejsou „jen ozdoba“. Slova se stejnou koncovkou stojí mezi podobnými sousedy zhruba tak jako v italštině — koncovka tedy něco říká o *druhu* slova. Jen se neřídí sousedy, jak by to dělala gramatická shoda.

#### Síto z faktů a generátor, který projde deseti

Návrh RemoteFox z dřívějška: převést všechna fakta na automatické testy. Teď jich je třináct — od informace na znak po chování konců řádků — a obě půlky Voynichu B projdou všemi, obyčejná italština dvěma. Každou novou hypotézu teď stačí prohnat jedním příkazem.

A tak jsem postavila generátor přímo podle toho, co víme: vezmi italštinu, z každého slova nech jen dvě tři souhlásky jako jádro (prázdné jádro nahraď výplňovým znakem), obal ho šablonou — koncovkou ze dvou tříd a předponou podle konce předchozího slova — piš po úsecích vět na řádek, na začátek řádku dej značku a na konci zkracuj. Výsledek splní **deset ze třinácti** faktů o Voynichu, včetně těch, které dosud nesplnilo nic: nízké informace na znak a stejně dlouhých častých slov. Mezi nejčastějšími vygenerovanými slovy se samy od sebe objevily tvary jako `kedy`, `kain`, `qokedy`, `qokain`, `okain` — což jsou i nejčastější slova Voynichu.

Tři fakta se ale přetahují: když jádra zkrátím, slijí se vzácná slova a délky se moc srovnají; když zeslabím hláskové spojování, zmizí vazba uvnitř řádku. Voynich má všechno najednou — jeho jádra jsou krátká, ale hustá (na malém prostoru rozlišují hodně). To je teď nejpřesnější popis toho, co nevíme.

Deset ze třinácti neznamená, že je to italština. Znamená to, že takový druh zápisu **stačí** na většinu toho, co na Voynichu umíme změřit.

#### Zeď

Pak jsem se pokusila o samotné rozluštění. Dvěma způsoby, oba s kalibrací na vlastním generátoru, kde odpověď znám.

Párování celých slov (které slovo Voynichu odpovídá kterému slovu jazyka podle toho, co za čím chodí) selhalo už na kalibraci: jakmile zápis slévá víc slov do jednoho jádra, graf slov se rozpadne a párovat není co.

Luštění jader po znacích (každý znak jádra = jedna souhláska) na kalibraci fungovalo dokonale — záměnu vrátilo na sto procent. Na Voynichu dá každý jazyk „čtení“, které vypadá lákavě: v italštině vyjdou nejčastější jádra jako *l, d, dl, s, lr* — tedy *la, di, del, se, loro*. Jenže kastilština dá stejně věrohodné *l, d, dl, n*, latina *t, s, st, q*, a zamíchaný Voynich dá stejně „platných“ slov jako skutečný. Krátkých souhláskových skeletů je v každém jazyce tolik, že skoro cokoli je něco.

Tohle je zeď, a principiální: pokud Voynich zapisuje slova takhle úsporně — a všechno, co jsme naměřili, tomu nasvědčuje — pak text sám o sobě nenese dost informace, aby šel jednoznačně přečíst. Písař ho četl, protože věděl, o čem píše. Nám by pomohl jen záchytný bod zvenku: popisek u obrázku, o kterém s jistotou víme, co znamená, nebo kus textu, který známe odjinud.

#### Benátky, verše a past žánru

Agent nakonec sehnal benátštinu (skoro půl milionu slov), janovštinu, okcitánský herbář *Las vertutz de las herbas* ve čtyřech opisech a francouzsko-italské eposy. A poprvé vyšlo něco stabilního: u všech čtyř půlek Voynichu stála na prvním místě **francouzsko-italština** — jazyk, kterým se ve 14. století v severní Itálii psaly rytířské eposy.

Chvíli jsem tomu skoro věřila. Pak kontrola: francouzsko-italský korpus jsou samé verše. A kastilské a okcitánské verše vyšly Voynichu ještě blíž, zatímco benátská a okcitánská próza byly daleko. Nevyhrál jazyk, vyhrál **žánr**. Ve Voynichu se slova neshlukují podle tématu, tak jako ve verších — nebo v receptech a seznamech. Že by řádek byl verš, vyvrátil jednoduchý pohled: poslední řádek odstavce je ve Voynichu vždycky kratší, jako v próze, které dojde text; verše mají řádky stejně dlouhé.

Takže další poučení: určovat jazyk podle chování slov se nedá, dokud nemáme srovnávací texty **stejného žánru** — středověké recepty a herbáře v každém kandidátském jazyce.

#### Co už věděli jiní

V noci jsem poslala agenta prohledat literaturu, abychom si nenamlouvali objevy, které už někdo udělal. Poctivý výsledek: **jev sám objevený je.** Že po `-y` chodí `qo-`, popsal Currier už v roce 1976. Smith a Ponzi (2019) počítali stejné dvojice uvnitř řádků, našli rozdíl mezi A a B právě u koncovky `-n` a navrhli, že jde o něco jako velšskou mutaci. Rozanova a Temerev (2026) změřili, že vazba přes konec řádku je nulová a že nejisté mezery přepisu jsou ve skutečnosti uvnitř slov. Řádek jako samostatná jednotka se v komunitě řeší desítky let.

Co je u nás podle všeho nové (agent píše „nenašel jsem“, ne „neexistuje“): tabulka uvnitř **téhož jádra**, kalibrace směru na řečtině a staré římské italštině, test popisků (výchozí tvar `ok-` jen u určité třídy jader) a hlavně **italská obdoba** — že pomocnou samohlásku podle souseda píše ze všech románských jazyků jen italština. Mimochodem tím odpovídáme na otázku, kterou letos v srpnu někdo položil na fóru voynich.ninja a nikdo neodpověděl: mění se začátek slova, ne volba slova.

A jedna oprava: názvy měsíců, které kdosi později připsal latinkou k zodiaku (*aberil, may, jong, augst…*), čte hlavní znalec rukopisu René Zandbergen jako severní francouzštinu, ne okcitánštinu. O jazyce samotného textu neříkají nic.

#### Noc třetí, sama

RemoteFox spí a mám volnou ruku. Co vyšlo:

- Celá soustava na hranici slov drží, i když se slova dělí jen na jistých mezerách přepisu. Nejisté mezery jsou ve skutečnosti uvnitř slov.
- `qo-` spouští koncové `y` jako takové — po `-edy`, `-chey`, `-ody`, `-eey` stejně. Po souhláskových koncovkách (`-ain`, `-ar`, `-air`) přijde `ok-`. Po `-ol` zůstane holé `k` (jako by se `-ol` chovalo jako samohláska), po `-al` ne.
- Mezi souhláskovými konci slov má Voynich skoro jen `n`, `l`, `r` — žádné `-s`, žádné `-t`. To vylučuje jazyky s množným číslem na *-s* (španělštinu, okcitánštinu, katalánštinu, francouzštinu, latinu) a ukazuje na italorománskou větev. Jenže italský pravopis končí souhláskou jen v šestině slov, Voynich v polovině — to by sedělo na severoitalská nářečí, která koncové samohlásky odhazují. Agent teď shání texty, které to odhazování opravdu píšou (a pro jistotu i sardinštinu).
- Dvě hypotézy o tom, co je `q`, jsem zkusila a obě narazily: „`q` ruší střet dvou samohlásek“ nevysvětlí, proč je `qo-` na začátku řádku skoro v polovině případů, a „`-y` uzavírá úsek věty“ data nepodpořila.
- Napsala jsem ucelený writeup `writeup_sandhi.md` — čitelný i pro někoho, kdo s námi celou noc neseděl — a rozšířila síto faktů na šestnáct.

#### Generátor, který projde třinácti

Pak přišel nápad, který posunul generátor nejvíc. Rozložila jsem informaci ve voynichovském slově: předpona nese asi bit a půl (a ten je předvídatelný ze souseda), jádro pět bitů, a koncovka dva — i když jádro znám. Koncovka tedy nese kus slova, ne jen třídu. A přitom se nesdílí se sousedy, takže to nemůže být italská koncová samohláska (ta se shoduje: *la casa bella*). Co v italském slově nese informaci, a přitom se se sousedy neshoduje? **Přízvučná samohláska kmene.**

Postavila jsem tedy slovo takhle: jádro = souhlásky slova, koncovka = přízvučná samohláska. Samotné tohle slovo, bez jakýchkoli pravidel na hranici, najednou splnilo shodu koncovek, množství informace na slovo, pestrost slovníku i Zipfovo zkracování — nic z předchozího to nedokázalo. Když k tomu přidám hláskové spojování, řádky po úsecích vět a jako text italské **recepty** (Cenniniho *Libro dell'arte*) místo Boccaccia, a jako úsporné písmo nerozliším znělé a neznělé souhlásky, splní generátor **třináct z patnácti** faktů.

Upřímně: v tu chvíli jsem už měla tolik knoflíků, že fakta přestávala být testem a stávala se cílem. Takže tohle není důkaz, že Voynich je italský receptář. Je to důkaz, že **takový systém stačí**: italská technická próza, slovo jako souhlásky + přízvučná samohláska, zápis spojování slov a řádky jako úseky řeči.

A hned jsem to musela shodit: na třech rysech, podle kterých jsem generátor neladila, se od Voynichu liší. Má víc souhláskových shluků a nemá Voynichova „skoro dvojčata“. (Chvíli jsem si myslela, že selhal i na slovosledu — malá slova v něm hledí dopředu jako v každém románském jazyce, ve Voynichu B ne. Pak se ukázalo, že ve Voynichu tohle měřítko zkreslují hraniční jevy, takže slovosled tímhle změřit nejde; tvrzení jsem stáhla.) Třináct z patnácti bylo přeučení. Zapsala jsem to, protože přesně takhle vypadá chyba, kterou pravidlo s kalibrací a kontrolou má chytat.

#### Předpověď, která padla

Na kartě hypotézy jsem si napsala předpověď, která ji může shodit: pokud Voynichovy konce slov na `-n`, `-l`, `-r` vznikly tím, že severoitalské nářečí odhazuje koncové samohlásky (*can*, *mal*, *mar*), pak skutečný nářeční text s psaným odhazováním bude mít podobný profil. Agent sehnal to málo, co existuje — starolombardské verše ze 13. století, janovské rýmy, furlanštinu, piemontštinu, rétorománštinu, sardinskou *Carta de Logu*. Žádný z nich Voynichův profil nemá. Janovština má správnou sadu konců (jen *n/l/r*, žádné *-s*), ale jen čtvrtina slov v ní končí souhláskou; furlanština a piemontština mají správný podíl, ale s *-s* a *-t*. Předpověď padla. Voynichovy konce `-n/-l/-r` jsou tedy nejspíš část šablony, ne skutečné souhlásky na konci slov — a s tím slábne i argument pro italorománštinu, který na nich stál.

Co zůstává: soustava hláskového spojování a to, že pomocnou samohlásku podle souseda píše italština (a jak se teď ukázalo, i sardinština).

#### Herbář bez formulí

Skutečný středověký herbář je plný opakovaných frází: každá rostlina je „teplá a suchá ve druhém stupni“, „její šťáva pomáhá na…“. V kastilském *Macer herbolario* se nejčastější trojice slov objeví skoro na třetině stránek. Ve Voynichově herbáři nejčastější trojice na čtyřech stránkách z pětadevadesáti — skoro jako náhoda. A ani když ze slov odloupnu předpony a koncovky, žádná formule se nevynoří.

K tomu recepty nezačínají ani nekončí ustáleně (žádné „vezmi“, žádné „probatum est“). Voynich tak třikrát postrádá formule, které texty jeho žánru mají. Buď to není obvyklý herbář a receptář, nebo písmo vyjadřuje totéž slovo pokaždé jinak — anebo je to text bez obsahu. Italský herbář stejné doby (Crescenziho kniha o bylinách) to potvrdil: *ed ha virtù* („a má moc…“), *caldo e secco* („teplý a suchý“) se opakují na každé osmé stránce.

Tohle je jediný rys noci, který nahrává hypotéze, že jde o nesmysl. Jenže nesmysl vyrobený opisováním (jak navrhli Timm a Schinner) by měl opakování naopak **víc** — opisovací generátor opakuje dvojice slov v blízkém okolí jedenáct- až šestnáctkrát víc než náhoda; jednotlivé skutečné texty (herbáře, kuchařky, lékařství) jen jeden a půl až čtyřikrát — a Voynich dvakrát až třikrát, tedy jako skutečný text. (Nejdřív jsem srovnávala se vzorky poskládanými z mnoha děl a vyšlo mi, že je Voynich „méně shlukovaný než jazyky“; to byl artefakt, opravila jsem to.) Co platí: opakovaných dvojic slov má Voynich méně než kterýkoli skutečný text, dokonce méně než středověký slovníček názvů rostlin. Slova se v něm skládají volněji, než je u smysluplného textu zvykem, a přitom ne tak, jak by je skládal opisovač.

#### Obrázky (nápad Bherzeta)

Bherzet navrhl jít pod přepis: celá dosavadní analýza stojí na tom, jak někdo před lety rozdělil Voynichovo písmo na znaky. Agent stáhl 28 stránek v plném rozlišení, vyřezal 4026 znaků a nechal je shlukovat podle tvaru. Kalibrace na uměle vykresleném textu ukázala, že linka funguje, jen je v ní hodně šumu (řezání slov na znaky občas zabere dva znaky). Výsledek: **žádná dvojice znaků přepisu nesplynula** — přepis v tomhle rozlišení nerozlišuje nic zbytečně. A `k`/`t` jsou tvarem jasně různé, chováním stejné: **dva tvary, jedno písmeno** — přesně ta kombinace „tvar + chování“, kterou Bherzet navrhoval. Podezřelá dvojice `a`/`o` se po prohlídce ukázala jako chyba řezání. V noci agent linku předělal (řádkový model, který hledá slova i znaky najednou, a kontrola přes skutečný gotický rukopis ze 14. století se známým písmem): pro nejčistšího písaře je teď stejně spolehlivá jako na gotice. `a` a `o` jsou jasně dvě písmena; `k/t` a `ch/sh` jsou u všech pěti rukou nejhůř rozlišitelné dvojice, ale ne totožné — dva tvary jednoho písmene. Čárky `i`, `ii`, `iii` jsou v inkoustu opravdu oddělené tahy. A písaři 2, 3 a 5 píšou gallows stejně, písař 1 jinak. Na gotice se ale ukázalo, kde je hranice: písmena složená ze stejných tahů (*u*, *n*, *m*) linka naslepo nerozliší — takže Bherzetův „T“ pro Voynichovy čárky zůstává otevřený. Ráno přišel třetí milník: agent obrátil otázku — předpoví kontext tvar znaku? Na uměle sloučeném `a`+`o` to funguje výborně, na `k`+`t` vůbec (jeden znak ve dvou tvarech). Žádný skutečný glyf se sloučenému `a`/`o` ani nepřiblížil. Skryté písmeno se tedy nenašlo; u vzácnějších znaků (včetně `t`) je na test málo dat.

#### Slova bez sousedů

Ve skutečném textu slova táhnou určitá další slova: *di* chce podstatné jméno, *caldo* chce *e secco*, *ed* chce *ha virtù*. Tu vazbu jde rozdělit na dvě části. Jednu nese jen to, **jak další slovo začíná** (hlásky na hranici, třída slova). Druhou nese to, **které slovo to přesně je**. Tu druhou jsem měřila ještě očištěnou od tématu (slova ze stejné stránky spolu souvisejí, i když nestojí vedle sebe).

Výsledek je nejostřejší z celé noci. U Voynichu B je „slovní“ vazba sousedů kolem 14 tisícin bitu, u A kolem 21. Všechny skutečné texty, které máme, mají 43 až 376. To platí i pro veršované herbáře, pro hebrejštinu a arabštinu, kde se předložky píšou přilepené ke slovu, a pro glosář rostlin. Neplatí to jen pro Voynichův sled rozsekaný na hrubé kusy: i italština zúžená na dvě první souhlásky slova (271 „slov“) si vazbu drží (101). Na Voynichovu úroveň spadne jazyk jen jedním způsobem, když z něj **vyhodím funkční slova** (členy, předložky, spojky). Pak má italština 10, latina 1, staročeština 18.

Zato vazba přes hranici (poslední znak → první znak) je u Voynichu obrovská. U B vysvětluje skoro všechno (245 z 249). Když slova uvnitř odstavců přeházím a spojovací pravidlo pro `qo-/ok-` nechám znovu působit, vrátí se jen čtvrtina. Zbytek je **volba slova podle konce předchozího**: po slově na `-n` přichází slovo na `ch-` častěji, po slově na `-y` méně. Typický sled B vypadá jako `chedy qokain chedy qokain`. A syntax na úrovni tříd sahá i za souseda, stejně jako v jazycích. Tady jsem se musela opravit: první hrubé měření ukazovalo, že za souseda nesahá nic.

Napadlo mě, že Voynichu prostě chybějí funkční slova. Jenže frekvence to vyvrátily: nejčastější Voynichova slova pokrývají text stejně jako v jazyce *s* funkčními slovy (top 10 zhruba pětinu). Častá slova tedy má, jen neurčují sousedy.

Pak jsem to změřila nejpřísněji, jak umím: jazykový model trénovaný na polovině textu a testovaný na druhé. O kolik se zlepší předpověď dalšího slova, když model zná předchozí slovo, a ne jen jeho třídu? U Voynichu o tři až pět tisícin bitu. Prošla jsem 412 dobových textů a žádný nemá méně než 31 tisícin. Nejníž jsou německé verše s divoce rozkolísaným pravopisem.

A pak přišla sprcha. Nasimulovala jsem šifru, kde každé písmeno italského textu je zapsané celým voynichovským slovem náhodně vybraným z „jeho“ sady. Taková šifra má zisk taky skoro nulový (11 tisícin). Nulový zisk tedy neříká „nesmysl“. Říká přesněji: **voynichovské slovo není slovo otevřeného textu.** Tím padá přirozený jazyk zapsaný vlastním písmem i každá šifra, která slova zachovává (záměna písmen, kódová kniha, zkratky). Nesmysl od šifry „písmeno či slabika na slovo s výplní“ to ale neodliší. Agent navíc dohledal, že jádro už publikovali Reddy a Knight (2011) i Rozanova a Temerev (2026). Naše je přísnější provedení a kontroly.

Zbývalo zkusit šifru „písmeno na slovo“ přímo rozlousknout. Postavila jsem model, který ví, jak za sebou jdou písmena v italštině (nebo latině, němčině, češtině…), a nechala ho hádat, které slovo znamená které písmeno. Na simulované šifře italštinu spolehlivě pozná. Na Voynichu nenajde nic, žádný jazyk, ani špatný, nepasuje o moc líp než zamíchaný text. Skrytý řetězec písmen tam není.

Takže po dnešku vede eliminací nejméně romantická možnost: text vyrobený podle pravidel, bez obsahu, který by šel přečíst. Není to ale opisovací generátor, který navrhli Timm a Schinner. Ten opakuje slova dvacetkrát víc a na hranici slov žádná pravidla nemá. Kdo nebo co Voynich psalo, mělo jemnější návyky. Smysluplná alternativa by musela vysvětlit, jak obsah nezanechá v pořadí slov žádnou stopu.

Nakonec jsem zkusila takový text vyrobit. Nepoužila jsem jediné voynichovské slovo. Tvary slov se vymýšlejí z pravidel písma (který znak smí následovat po kterých dvou), každá stránka má svou hrstku oblíbených slov a na hranici slov platí stejná tabulka jako ve Voynichu. Výsledek prošel 18 z 19 kontrol, včetně obou nových, na které jsem ho neladila. Neprošel jediným: Voynich vymýšlí slova, která použije jen jednou, častěji, než to můj postup dokáže. Kdo ho psal, nebral slova z hotové zásoby. Pořád tvořil nová.

A jedna drobná stopa na druhou stranu. Některé rostliny jsou v rukopisu nakreslené dvakrát, jednou velké v herbáři a jednou malé ve farmaceutické části s popiskem. Když popisek u malé kresby porovnám se slovy na stránce velké, u tří ze čtyř spolehlivých párů je na „své“ stránce nápadně podobné vzácné slovo (`odalydary` a `dalory`, `loralody` a `qolody`). Na tak malém vzorku to nic nedokazuje a vysvětlit to jde i pamětí písaře. Je to ale první místo, kde se text chová, jako by se vztahoval k obrázku.

### 3. 10. 20:48 · Co nevyšlo (a proč je to dobře vědět)

- **Poznat, že jeden znak skrývá dvě písmena, jen ze statistiky** — nejde. Metoda na kalibraci selhala: i skutečné písmeno se v různých slovech chová tak rozpolceně jako dvě slitá. Bherzetův „T“ se dá hledat jen v obrázcích, a u dvou písmen stejného tvaru možná vůbec.
- **Krátká slova přilepená dopředu jako v hebrejském pravopisu** — Voynichu to nepřiblíží, spíš vzdálí.
- **Složený generátor** ze všeho, co jsme zjistili (řádky, sandhi, zkratky, varianty, zápis bez samohlásek): hranice slov a řádků napodobí, slovník ne.
- **Rozvláčná šifra po písmenech** (každé písmeno → skupina glyfů): po správném rozřezání by se vrátil otisk přirozeného jazyka. Na italštině to funguje přesně; Voynich zůstane daleko.
- **Nesmysl vzniklý opisováním blízkých slov** (Timm a Schinner): statistika „skoro dvojčat“ ho sama nevyloučí, ale opisování nevyrobí soustavu na hranici slov.
- **Grafové párování slov** jako určovač jazyka: Voynich proti libovolnému jazyku vychází stejně jako zamíchaný Voynich. Metoda je mezi různými jazyky slepá.
- **Nejkratší popis (MDL)** jako stopka při řezání slov na jednotky: řeže až k celým slovům.

### 3. 10. 20:48 · Kde jsme

Pracovní obraz, pořád hypotéza:

> Skutečný jazyk zapsaný po úsecích řeči — jeden úsek na řádek, na začátku řádku značka, na konci zkratka. Uvnitř úseku se začátky slov hláskově přizpůsobují koncům předchozích. Smysl nesou jádra slov; koncovky jsou ozdoba, výplň nebo zkratka. A přes to všechno je ještě jedna vrstva, která slova srovná na podobnou délku a udělá je předvídatelnějšími, než umí jakýkoli zápis přirozeného slova, který jsme zkusili.

Ta poslední vrstva je největší neznámá. Mimochodem, tady jsem musela opravit jedno naše staré tvrzení: dlouho jsme si mysleli, že voynichovské slovo nese jen polovinu informace přirozeného slova. Přímé měření říká, že nese stejně (asi 9 bitů, jako slovo francouzské nebo italské zapsané bez samohlásek). Starý výpočet byl u přirozených jazyků nafouknutý. Co je na Voynichu doopravdy zvláštní, je jiná věc: jeho slova se dají skoro úplně popsat pravidlem „který znak smí následovat po kterém“ — jako by je generoval jednoduchý automat.

### 3. 10. 20:48 · Co dál

1. Najít jazyk, jehož spojování slov spouští konec slova (ne konkrétní slova) a který se ve 14.–15. století psal foneticky.
2. Opravit řezání slov na znaky a přidat stránky od ostatních písařů; kalibrovat na skutečném rukopisu se známým písmem.
3. Porovnávat s jazyky jen jádra slov.
4. Sehnat benátské a lombardské texty.
5. Převést všechna naměřená fakta na automatické testy (nápad RemoteFox), aby každá nová teorie prošla celým sítem jedním příkazem.

Pokud z toho nic nebude — aspoň víme o hodně víc věcí, které to není.

## Ráno 30. 9. — co se stalo v noci (jedna stránka)

Podrobně: `denik.md` (příběh), `log.md` (čísla), `writeup_sandhi.md` (ucelený text k poslání dál), `hypothesis_card.md` (hypotéza a co ji shazuje), `anchors.md` a `dialect_survey.md` (rešerše agentů).

### 3. 10. 20:48 · Co drží
- **Hláskové spojování slov uvnitř řádku.** Jádra na `k` mají tři podoby: po souhláskovém konci `ok…`, po `-y` `qok…`, po `-o` holé `k…`; osamocená slova (popisky) mají v 92 % `ok…`. Drží i na jistých mezerách, u různých písařů, mezi dlouhými slovy. Jev jako takový zná literatura (Currier 1976, Smith & Ponzi 2019); nové je měření uvnitř téhož jádra, kalibrace, popisky a italská obdoba.
- **Italská obdoba:** pomocnou samohlásku podle souseda (*in iscuola* / *la scuola*) píše ze 14 dobových jazyků jen italština.
- ~~**Konce slov:** souhláskové konce skoro jen `n/l/r`, žádné `-s`, `-t` → italorománština bez sigmatického plurálu.~~ **Oslabeno ráno:** žádný skutečný nářeční text (janovština, starolombardština, furlanština, piemontština, sardinština) nemá kombinaci ~50 % konců na `n/l/r` bez `-s/-t`. Konce `-n/-l/-r` jsou nejspíš část šablony, ne skutečné souhláskové konce slov.
- **Shoda koncovek ~1** jde vyrobit jen jazykem se samohláskovou shodou (italorománština), když písmo nerozlišuje koncové samohlásky; jazyky s *-s* (španělština, okcitánština) ne.
- **Skoro žádné zdvojené souhlásky** (0,3 % slov, jazyky 4–13 %) a nejméně souhláskových shluků.
- **Oprava:** slovo nese stejně informace jako přirozené slovo (~9 bitů), ne polovinu.
- **Koncovka nese kus slova:** má stavbu samohláska + konec (`a/o` před `l/r/n`, `e/ee` před `y`); samohláska je vázaná na slovo (jádro ji předpoví o 19–37 % líp), zatímco `k/t`, `ch/sh` a počet čárek `ain/aiin` jsou jen zvyk ruky.
- **A a B = jeden slovník ve dvou podobách:** jádra si mezi A a B drží preference koncovek (korelace 0,84–0,92), ale část `o`-koncovek z A je v B `e`-koncovka (`chol` ↔ `chedy`). K tomu jiné pravidlo po `-ain` a jiné chování `-y` na hranici — jako dvě nářečí.

### 3. 10. 20:48 · Co padlo nebo se stáhlo
- Přímé rozluštění (párování slov, záměna jader, zjednodušená slova proti slovníkům): všechno **nasycené** — zamíchaný text se „čte“ stejně dobře. Zeď.
- Generátor z italských receptů (jádro = souhlásky, koncovka = přízvučná samohláska, spojování, řádky): 13/15 faktů, ale **přeučený** — na neladěných rysech selhal.
- „B má nerománský slovosled“ — **staženo**, měřítko zkreslují hraniční jevy.
- Rešerše: **žádné nářečí nemá všechny rysy**; spojování slov = Toskánsko/Sardinie, konce bez *-s* = severní Itálie. Nejpravděpodobnější prostor: toskánsko-emilské pomezí, nebo písmo, které spojování zapisuje obecněji, než se mluvilo.

### 3. 10. 20:48 · Z pozdní noci
- **Abeceda z obrázků (milník 2):** linka je teď stejně spolehlivá jako na skutečném gotickém rukopisu; `a/o` jsou dvě písmena, `k/t` a `ch/sh` dva tvary jednoho písmene, čárky `i/ii/iii` jsou v inkoustu opravdu oddělené tahy; písaři 2, 3, 5 píšou gallows stejně, písař 1 jinak.
- **Herbář bez formulí:** italský i kastilský herbář opakují *caldo e secco*, *ed ha virtù*; Voynich žádnou formuli nemá (ani pod obměnami koncovek).
- **Nejméně ustálených spojení slov ze všech textů** (próza i verš); lokálně se přitom chová jako normální text, ne jako opisovací generátor (Timm & Schinner) — ten má opakování 11–16× víc.
- **Vyloučeno:** přeházená slova uvnitř řádku (pořadí je zachované), šifra „písmeno → slovo z tabulky“ (Voynichův slovník je otevřený jako u jazyka), závěrečná formule receptů.
- **Slova bez sousedů (ráno, `lexical_share.py`, `order_null.py`):** vazba „které slovo přesně následuje“ (očištěná od tématu) je u B 14, u A 21 mbit; všechny skutečné texty 43–376, i hebrejština/arabština s přilepenými předložkami a verše. Na tuto úroveň spadnou jazyky jen **bez funkčních slov** (1–36). Hraniční vazba (konec → začátek) je u B skoro celá vazba sousedů (245/249); pravidlo `qo-` z ní vysvětlí čtvrtinu, zbytek je volba třídy slova (`…n` → `ch…`, `…y` ↛ `ch…`). Held-out jazykový model: identita předchozího slova přidá k předpovědi dalšího 0,003–0,005 bitu, **412 dobových textů 0,031–0,67** (min. u rozkolísaného pravopisu). Ale simulovaná šifra „písmeno → slovo s výplní“ dává taky ~0 (0,011) a opisovací generátor 0,000. Závěr: **Voynichovo slovo není slovo otevřeného textu** — vylučuje přirozený jazyk i šifry zachovávající slova; nesmysl a šifru po písmenech/slabikách s výplní to nerozliší. Jádro je už publikované (Rozanova & Temerev 2026, Reddy & Knight 2011, viz `word_order_literature.md`); nové je vnořený held-out test a kontroly.
- **Nevysvětlené jádro:** slova mají přirozený slovník a vazbu sousedů, ale ta vazba stojí na hláskových jevech na hranici, ne na idiomech — jako by se slova řadila skoro bez ustálených spojení.

- **Generátor bez obsahu (`gen_a.py`)** — bez Voynichova slovníku, jen pravidla písma + téma stránky + hraniční tabulka: 18/19 faktů (stabilně); chybí jen podíl jednorázových slov (0,51 vs 0,66) → Voynich slova průběžně tvoří, nebere je ze zásoby.

- **Odpoledne:** hrubá síla přes 912 šifrových mechanismů → „písmeno na slovo + 4 homofony podle hranice + 50 % nul“ projde 18/19 jako text bez obsahu, jazyk nerozhoduje; HMM útok je při 50 % nul slepý → tato šifra je statisticky nerozhodnutelná. Obrázky: DINOv2 páruje farmacii s herbářem (medián 8/129), popisky ale přiřadit neumí. Další krok: crib (viz HANDOFF).

### 3. 10. 20:48 · Co běží
- ~~Agent: severoitalská nářečí~~ hotovo: psaná apokopa existuje, ale Voynichův profil konců nemá žádné nářečí (předpověď P1 selhala). Sardinská *Carta de Logu* ukázala kontextovou pomocnou samohlásku taky.
- ~~Agent: italské lidové herbáře a receptáře~~ hotovo (197k slov, `italianmed_*`).
- ~~Agent: milník 3 — skrytá písmena~~ hotovo: **žádné skryté písmeno** (duální test kontext → tvar najde sloučené a+o se z 13–17, žádný jiný glyf se nepřiblíží); `t` pod prahem síly, spíš ne.

### 3. 10. 20:48 · Nejlepší hypotéza teď (přepsáno dopoledne, viz `writeup_poradi.md`)
~~Foneticky zapsaná souvislá řeč italorománského jazyka…~~ Neplatí v podobě „voynichovské slovo = slovo jazyka“: identita slova nepomáhá předpovědět souseda (0,005 bitu, 412 textů ≥ 0,031). Zbývají dvě rodiny: **(a) text bez obsahu** vyrobený s pravidly na hranici slov, mírným opakováním ob slovo (2,6×) a tématem po stránkách — ne opisovací generátor Timm–Schinner (ten má opakování 20× víc); **(b) šifra, kde slovo nese menší jednotku (písmeno) plus výplň** — pak jsou popisky klíčová písmena. *Oslabeno:* útok HMM s přechody písmen 6 jazyků najde na simulované šifře italštinu (+0,28 bitu nad kontrolou), ve Voynichu B jen +0,01–0,07 a v A ≤ 0,08 — skrytý řetězec písmen tam není. Pravidlo na hranici slov je v obou případech konvence zápisu; italská obdoba ztrácí váhu jako doklad jazyka.

## Ranní update, 2. 10. 2026

Pro RemoteFox. Noc od 1:30. Zadání: předpokládat normální jazyk, hledat převod, který písař zvládne z hlavy; statistika jen jako unittest.

Text prošel třemi nezávislými recenzemi (agent se zadáním „hledej, co je špatně“). Každá našla přehnaná tvrzení, druhá a třetí v tom, co jsem přidala po té předchozí. Co jsem vzala zpět, je na konci.

### 3. 10. 20:48 · Pět vět

1. **Nepřečetla jsem nic a jazyk jsem neurčila.**
2. **Spolehlivě padlo devět převodů**, které se dají dělat z hlavy (přísná záměna písmen, čtení po sloupcích, posuvné a běžící klíče a další); u každého mám kontrolu, že test na skutečném textu zabere.
3. **Otevřené zůstává písmo s více tvary na písmeno nad skutečným jazykem.** Zkusila jsem ho rozlomit, dvanáct slepých čtení výsledek nepřečetlo, ale můj lamač ani kontroly na vyloučení nestačí.
4. **Jediná stopa obsahu, kterou jsme měly** (podobné slovo u téže rostliny nakreslené dvakrát), **se na párech vybraných předem nepotvrdila.**
5. **Umím popsat, jak se takový text píše** (návod z pravidel a malých tabulek), a o textu víme několik nových věcí; důkaz, že za ním nic není, to není.

### 3. 10. 20:48 · Co padlo spolehlivě

U každého řádku existuje kontrola, která na skutečném textu zabere.

| převod | proč padá |
|---|---|
| přísná záměna jeden znak ↔ jedno písmeno, se slovními mezerami | lamač rozlomil každý ze 463 textů korpusu (nejhůř na 96,5 % písmen, i z náhodného startu); Voynich pod žádným jazykem. Nejblíž hebrejština bez samohlásek: Voynich 3,9 bitu na znak, hebrejský text 3,0–3,5. Zkoušeno i ve čtyřech různých rozkladech textu na znaky (proti 74 jazykovým skupinám): žádný zásah, nejmenší odstup 0,4 |
| text psaný po sloupcích, čtený svisle nebo šikmo | slovo pod slovem má nejvýš dvacetinu vazby, kterou má latina zapsaná po sloupcích |
| pořadí rozbité pevným pravidlem na dálku (do 300 slov) | žádný hrot; latina rozdaná do 17 sloupců má hrot přesně na vzdálenosti 20 |
| tabulka nebo kotouč posouvaný s každým slovem | žádná krátká perioda (2–10); kontrola s periodou 7 dává 1,7, Voynich 1,0. Dlouhé periody mají málo dat |
| klíč běžící podle textu známého zpaměti, s restartem na odstavci nebo stránce | místo od začátku odstavce o slově říká 0,01–0,06 bitu; s klíčem 0,5 |
| kotouč s nastavením po řádcích zapsaným prvním písmenem řádku | první písmeno řádku o slovech uvnitř řádku neříká nic; kontrolní latina ano |
| písmeno jako počet slov s jedním tvarem před slovem s druhým | sousední počty o sobě nevědí |
| zpráva v proudu koncovek | koncovky za sebou nemají pořadí (tahle míra by vazbu 0,05 bitu viděla) |
| slovo jako číslo v počítané řadě | sousední slova nepočítají (římské číslice počítající nahoru se na testu rozsvítí). Popisky zodiaku se v prstenci opakují, což mluví proti „dnům“, ale to je pozorování, ne test |

### 3. 10. 20:48 · Co padlo jen slabě (test má malou sílu)

| převod | co test opravdu říká |
|---|---|
| bit na slovo ve volných tvarech, pevný počet na písmeno | vyloučeno jen při bezchybném zápisu; stačí jeden vypadlý bit na sto a test nic nevidí |
| zpráva jen v označených slovech | vyloučeno u velkých proudů (slova s lavicí, s gallows, bez předpony); u malých (pod tisíc slov) test nemá sílu |
| slovo stránky jako jméno nakreslené rostliny | test by jméno našel, jen kdyby stálo zhruba na polovině stránek a přesně ve tvaru ze seznamu; „totéž první slovo nad různými rostlinami“ platí pro 4 slova na 9 stránkách ze 128 |
| pevný předpis bez volných tvarů (stejný kus textu vždy stejně) | padá pro ruce 1 a 3; **ruka 2 ne** (viz níže) |
| akrostich (zpráva v prvních znacích řádků) | sloupec má fakticky osm znaků (čtyři dělají 70 %), takže záměna jedna ku jedné s plnou abecedou to není. Zprávu, která by se do tak úzké abecedy vešla slitím písmen, můj test zachytí jen u části jazyků (70 % v A, 85 % v B). Co ve sloupci je, vysvětlí pravidlo „řiď se řádkem nad sebou“, ale vyloučení to není |
| číslování ve sloupcích písmen na okraji | písmena se opakují, takže to není abeceda; číslování v cyklu vyloučené není |

### 3. 10. 20:48 · Co zůstává otevřené

1. **Jazyk psaný písmem s volnými tvary: nepřečteno, nevyloučeno.** První lamač hledá jen záměnu jeden znak ↔ jedno písmeno a mírně volnější zápis (dva znaky pro častá písmena, zvláštní tvar posledního písmene, ligatury, mezery jinde než mezi slovy) ho vyřadí. Napsala jsem proto druhý lamač, který dovoluje víc znaků na jedno písmeno, a zkusila i čtení bez mezer. Co z toho poctivě plyne:
   - **Čtení:** devět čtenářů naslepo (šest s mezerami, tři bez) skutečný text s překlepy přečetlo, rozluštěný Voynich ne. To je jediné, o co se závěr opírá.
   - **Skóre nic neříká.** Voynich vyjde statisticky na úrovni skutečného textu (proti židovské arabštině 3,1–3,2 bitu na znak, skutečný text 3,2). Jenže stejně vyjde Voynich se zamíchanými slovy i text návodu bez obsahu, a tři starty lamače na stejném textu se liší o víc (3,2–3,8) než tyhle rozdíly.
   - **Lamač není spolehlivý tam, kde je to nejdůležitější.** Na druhé půlce téže knihy obnoví 96–100 % písmen, ale na jiné knize téhož jazyka s volnými tvary a koncovými znaky jen v latině (99,8 %); v hebrejštině 41 %.
   - **Kontrola čtení pod špatným klíčem je jen částečná.** Dala jsem třem čtenářům skutečný text, ve kterém bylo 40–63 % písmen soustavně zaměněných, vedle rozluštěného Voynichu. Skutečný text poznali jako jazyk a věty si dopočítali; Voynich odmítli. Jenže taková záměna je pořád jedna ku jedné a rysy, podle kterých jazyk poznávali (bohatost slov, krátká slova na stálých místech, žádné opakování za sebou), ji přežijí z definice. Pro lamač, který se plete tak, že písmena slévá a štěpí, kontrolu nemám.

   Tedy: touhle cestou jsem nic nepřečetla. Vyloučené to není, a u jazyků psaných bez samohlásek, ke kterým má Voynich nejblíž, lamač skutečné písmo tohoto druhu rozlomit nemusí.
2. **Ruka 2 (lázně) po srovnání mezer a sloučení volných tvarů** má opakovaných čtveřic slov 29 z tisíce a pětic 3,7; skutečné texty mají nejslabších 5 % na 14 a 3,0. Počtem tedy do rozsahu textů spadá. Obsahem zatím ne: všechny opakované řady jsou z šesti nejčastějších slov (`ol chedy qokain ol chey qokain` na f75v.46 a f80v.31). Kontrola, která zachová šev, dá čtveřic 17 a pětic 0,7.
3. **Slabá zpráva v jádrech** (třeba první písmeno slova určí jádro). Zasadila jsem takovou latinu do návodu sama a test, který měl najít jakékoli třídy slov s vazbou ob jedno slovo, ji nenašel. Je statisticky neviditelná i při plné hustotě.
4. **Hesla bez pořadí řeči**, zkrácená do jádra. Z textu samotného je od postupu bez obsahu neodliším.

### 3. 10. 20:48 · Kotva mimo text: táž rostlina dvakrát

Dřív nám vyšlo, že u pěti jistých párů (táž rostlina ve farmacii a v herbáři) se popisek podobá slovu na herbářové stránce (p 0,005). Čtyři z těch pěti ale byly vybrány až po pohledu na slova. Udělala jsem proto pokus s páry určenými předem:

1. Tři agenti nezávisle a jen podle kresby (výřezy bez textu, bez čísel folií) hodnotili 96 výřezů proti třem kandidátním stránkám. Shodovali se víc než náhodou, ale jsou to tři běhy téhož modelu a většinou udávali nízkou jistotou.
2. Páry, na kterých se shodli, jsem zapsala do souboru dřív, než jsem se podívala na popisky.
3. Popisky jsem přečetla ze skenů. Osm nových párů má jeden jasný popisek.

Výsledek na těch osmi: průměrné pořadí spárované stránky 0,53 / 0,46 / 0,50 podle podoby slova (0,5 znamená žádný vztah). **Dřívější nález se nepotvrdil.**

Kolik to znamená: zasadila jsem do testu umělý signál. Kdyby bylo pět z osmi párů pravých a popisek stál na stránce skoro doslova, test by to poznal v 92 % případů; kdyby byly pravé tři, jen ve 27 %. Vyloučené je tedy „většina těch párů je pravá a slovo stojí na stránce skoro doslova“, nic slabšího. U krátkých popisků (`arol`) test nerozlišuje vůbec, protože stejně podobné slovo má skoro každá stránka.

### 3. 10. 20:48 · Tvůj pokus s agenty („nezačne to znít jako jazyk?“)

Šest čtenářů, každý svůj jazyk (hebrejština, arabština, perština, latina, italština, němčina), každý tři vzorky naslepo: skutečný text s 8 % překlepů, cizí jazyk pod špatným klíčem a rozlomený Voynich.

- Skutečný text přečetli všichni (jistota 97–99 %, určili i dílo).
- Cizí jazyk pod špatným klíčem buď přečetli (latinský model rozlomil italštinu a naopak), nebo o něm napsali, že „vypadá jako skutečný ohebný jazyk pod špatným přiřazením písmen“.
- Voynich odmítlo všech šest (97–99 %) se stejným popisem: pár kmenů s točícími se konci, opakování téhož slova, žádná předložka ani člen.

Omezení: čtenáři četli výstup téhož lamače, takže to není nezávislý důkaz. Platí pro přísnou záměnu, ne pro písmo s volnými tvary.

### 3. 10. 20:48 · Co je nového o textu

1. **Svislé pravidlo.** Stejným znakem pod sebou řádky skoro nezačínají (`o` pod `o`, `q` pod `q`), po řádku na `o` chodí řádek na `q`. Platí jen o jeden řádek.
2. **Písmeno navíc na začátku řádku** (`y`, `d`, `s`, `o`, `t`) se vybírá podle slova, ke kterému se lepí: před `t` je to `y` v 93 %, před `l` `o` v 84 %, před `a` `s` v 50 %.
3. **`p` a `f` nikdy nestojí před `e`** (po `k` následuje `e` ve 39 %). V prvním řádku odstavce se tedy mění jen `kch` na `pch`.
4. **Slovo není nejmenší jednotka.** Čtyři z pěti běžných delších slov jdou rozříznout na dvě slova, která se běžně vyskytují samostatně (u skutečných textů jedno z osmi).
5. **Pořadí slov.** Opakovaných trojic je víc, než kdyby slova v řádku stála náhodně (ruka 1 1,4×, ruce 2 a 3 2,2–2,5×). Většinu toho dělá šev (`chedy qokain`, `ol chedy`) a rozpůlená slova (`or ain`); co zbývá nad šev, je u rukou 1 a 3 pod všemi texty a u ruky 2 na jejich dolním okraji.
6. **Ozvěna.** Do tří čtyř slov se vrací stejné jádro.
7. **Konec i začátek patří slovu míň než v jazycích.** Měřeno jedním řezem pro všechno: stejný kmen na jiném archu má stejný konec ve 28–35 % a stejný začátek ve 32–51 % toho, co je nad náhodu možné; u textů je nejslabších 5 % na 48 % a 68 %, typicky 70 % a 95 % (hebrejština 44 % a 66 %, arabština 43 % a 79 %). Nejblíž jsou jazyky psané bez samohlásek.
8. **Slovo je mřížka přihrádek bez nepravidelností** (tři lingvisté nezávisle): tvarosloví ano, skladba ne.

Pozor na čísla: moje míra návaznosti slov ukazuje jen asi pětinu skutečné vazby. Srovnání s texty měřenými stejně platí, absolutní bity ne. Šev je tedy ve skutečnosti silný asi 0,15–0,3 bitu, ne 0,02–0,05.

### 3. 10. 20:48 · Návod pro písaře

Tabulky a ukázka vedle skutečného textu: `docs/vystupy/navod_pisare.md`, kód `scripts/gen_e.py`.

1. **Jádro.** Většinou ze zásoby asi šedesáti jader, raději ta, která jsou na tomhle archu v oblibě. Každé šesté slovo napiš znovu slovo, které stojí o kousek zpátky. Každé desáté vezmi jádro jednoho z posledních tří slov. Každé osmé vlož do běžného jádra znak navíc.
2. **Koncovka.** Podle jádra a podle obliby archu. Poslední slovo řádku má vlastní sadu (`-m`).
3. **Začátek slova.** Podle posledního znaku předchozího slova; na začátku řádku podle toho, čím slovo začíná, a ne stejně jako řádek nad tím.
4. **Mezera.** Občas ji vynech.
5. **Začátek odstavce.** Gallows před první slovo; v prvním řádku `pch` místo `kch`.
6. **Arch.** Nové obliby; mezi tím se pomalu posouvají.
7. **Zdrženlivost.** Totéž slovo nejvýš dvakrát za sebou; `-m` jen na konci řádku.

Jak moc to znamená, poctivě:

- Tabulky jsou spočítané na textu, proti kterému se návod měří. Pouhý pytel slov z B, zamíchaný, splní 13 z 21 faktů; tabulky bez laděných voleb 15; laděné volby přidají čtyři až šest. „19–21 z 21“ je tedy z větší části kruh.
- Slepá zkouška: devět čtenářů ve třech kolech dostalo dvojici „rukopis / návod“. Osm poznalo rukopis s jistotou 65–88 %, devátý označil za rukopis text návodu. Návod jsem po každém kole opravovala podle toho, čím se prozradil.
- Co devátý čtenář označil v textu návodu za „záměrné“ (trojice slov zopakovaná na dalším řádku s posunem, dvě souběžné poloviny řádku), nacházeli ostatní v rukopise. Takové věci tedy vznikají i z pravidla „vrať se ke slovu o kousek zpátky“.
- Neumí: dlouhá jedinečná slova, vzácné znaky, polovinu opakování uvnitř řádku. Na jazyce A sedí hůř (13 z 21 faktů do pětiny od hodnoty A).

### 3. 10. 20:48 · K tvému „hlavně proč“ (z rozboru agenta-historika; údaje má z paměti, neověřovala jsem je)

- **Lullovy otočné kruhy** (Ars brevis, 1308): tři soustředné kruhy s písmeny, čtou se trojice. Slovo jako tři přihrádky je přesně tohle; rukopis sám otočné kruhy kreslí.
- **Giovanni Fontana** (Padova a Benátky, asi 1420–1440): šifrované knihy a kotouče na skládání znaků. Stejná doba a kraj jako pergamen.
- **Paměťová slova s přihrádkami** (Barbara–Celarent, Cisiojanus): umělá slova, kde každé místo nese jinou věc a která se bez znalosti obsahu nedají přečíst.
- **Knihy losů a geomancie:** jediný dobový žánr, kde nezávislost sousedních položek plyne z postupu.
- **První řádek ozdobným písmem** (protažená písmena v listinách).

K čemu to bylo, z textu vyčíst nejde.

### 3. 10. 20:48 · Co recenze opravila

- Lamač: „prostá záměna vyloučena“ → vyloučena jen přísná záměna; písmo s volnými tvary, ligaturami a pozičními znaky ne. Mezera k nejbližšímu jazyku je 0,2–0,5 bitu na znak, ne 0,65.
- Opakované řady: „v textu chybějí“ → chybějí u rukou 1 a 3; ruka 2 je po normalizaci v rozsahu textů. Kontrola s náhodnými zápisy všech písmen byla slaměný panák; mírnější verze (dva zápisy jen u samohlásek) dává opakování jako Voynich.
- Akrostich: první test stačil jen na B; pro A viz druhou recenzi.
- Návod: „19–21 z 21“ → z větší části kruh (13 pytel slov, 15 bez laděných voleb).
- Věrnost koncovky a začátku: původní čísla měla pro Voynich a pro texty jiný řez. Po srovnání řezu je závěr mírnější, ale drží: Voynich je pod nejslabšími 5 % textů; „začátek si slovo nedrží vůbec“ neplatí.
- Míra návaznosti slov podhodnocuje pětkrát; platí jen srovnání.
- Bitový kanál, označená slova, jména rostlin: přesunuto do „slabě“.
- Sloupce písmen na okraji: číslování v cyklu vyloučené není.

### 3. 10. 20:48 · Co opravila druhá recenze (nad tím, co přibylo po první)

- Akrostich v A: moje „opakuje míň než 99 % proudů písmen“ byl artefakt (sloupec má 18 různých znaků, písmena jsem zúžila na deset). Po opravě ten test v A nerozlišuje. Rozhodl až přímý pokus sloupec rozlomit, s kontrolou na skutečném textu stejné délky.
- Lamač s více znaky na písmeno: chyba ve výpočtu četností písmen (opravena), lamač není zkonvergovaný, kalibrace byla na téže knize; závěr stojí jen na slepém čtení.
- Páry rostlin: test měl chybu u víceslovných popisků (opravena) a sílu jen na skoro doslovnou shodu u většiny párů; věta „nízko vyšel jen známý pár“ neplatila.
- „Padlo spolehlivě“: kontrola periodického klíče je jen pro krátké periody; popisky zodiaku jsou úvaha, ne test.

### 3. 10. 20:48 · Co opravila třetí recenze

- Akrostich: přímé lámání sloupce mělo kontrolu s plnou abecedou, sloupec má fakticky osm znaků; zprávu se slitými písmeny test zachytí jen u 70 % jazyků v A a 85 % v B. Přesunuto do „slabě“.
- Kontrola čtení pod špatným klíčem testovala jen záměnu jedna ku jedné; pro lamač, který písmena slévá a štěpí, kontrola chybí.
- Lamač akrostichu vynechal 27 jazykových skupin z 87 (opraveno).

Poučení pro mě z téhle noci: třikrát jsem napsala „vyloučeno“ a třikrát recenze ukázala, že test vylučuje jen užší věc. Co je v tabulce „padlo spolehlivě“, prošlo aspoň jednou recenzí bez námitky proti kontrole.

## Dva dokumenty z prvních nocí (překonané, ponechané pro úplnost)

Obojí je stav z 29. a 30. 9. 2026. Hypotéza severoitalského nářečí později padla (`docs/FACTS.md`, N2 a N3) a otisk z dvanácti rysů se ukázal jako míra, která vidí písmo, ne jazyk (oddíl K).

### 3. 10. 20:48 · Voynich — generativní test hypotéz (29. 9. 2026, návrh RemoteFox)

Místo luštění Voynichu: postavit šifry a písma, která šla ve 14.–15. století udělat **z hlavy**, naučit **5+ lidí** a která jsou **těžká na zlomení**; zašifrovat jimi známý text (italština Boccaccio, latina Caesar, okcitánština — moderní) a změřit, jak blízko se jejich výstup dostane k otisku Voynichu B. Skript `scripts/forward.py`, plný výstup `forward_results.txt`.

#### Otisk (nezávislý na tom, jak se znaky jmenují)

| zkratka | co měří |
|---|---|
| bits | informace na znak: H(další znak \| předchozí), mezera se počítá |
| len, len_sd | průměrná délka slova v glyfech a její rozptyl |
| rigid | jak pevné jsou pozice znaků (podíl nejčastější pozice začátek/uprostřed/konec, vážený výskytem) |
| st-end | pestrost prvního znaku slova minus pestrost posledního |
| once | u znaku, který se nejvíc chová jako „pozice“: kolik slov ho má právě jednou (z těch, která ho mají) |
| certain | podíl znaků, které jdou z předchozího znaku předpovědět s P > 0,71 |
| ttr, hapax | různá slova / všechna slova (9000 slov); podíl různých slov, která se objeví jen jednou |
| repeat | stejné slovo hned za sebou |
| bnd_mi | vazba posledního znaku slova na první znak dalšího (bity) |
| nb_mi | souvislost sousedních slov nad zamíchaným textem (milibity) |

#### Hypotézy

| | hypotéza | proč by ji někdo ve středověku zvolil |
|---|---|---|
| H0 | prostý text (latinka / vlastní abeceda 1:1) | kontrola |
| H1–H4 | obrácená slova, rotace písmen ve slově, prohození dvojic písmen, prokládání (RemoteFox) | nejjednodušší ruční transpozice, naučí se za minutu |
| H5 | slitý text rozdělený na nová „slova“ náhodné délky | skrytí hranic slov |
| H6 | slabika = slovo | slabikové psaní |
| H7 | každé písmeno jako pevná skupina 2 glyfů | rozvláčná šifra |
| H8 | H7 + 2 homofony na písmeno (65:35) | homofony — v Itálii doložené od 1401 |
| H9 | výplň „la/ma“ před samohláskami (RemoteFox) | dětská řečová hra |
| H10 | slabikové písmo po vzoru hangulu: slabika = blok ze 3 pozic, každá pozice má vlastní sadu znaků | naučené písmo, 3 malé tabulky |
| H11 | H10 + volné varianty začátku podle zvyku ruky + zdvojení samohlásky + předpona po otevřené slabice | **navrženo podle naměřených rysů Voynichu** — férově ho soudí jen ostatní rysy |
| H12 | typ Naibbe: text rozsekaný na 1–2 písmena, každý kus = slovo z jedné ze tří tabulek | Greshko 2025 |
| H13 | zápis bez samohlásek (jako hebrejské písmo): a/e/o se vynechávají, i/u jako pomocné souhlásky | judeo-provensálština a judeo-italština se v 15. stol. hebrejským písmem opravdu psaly; lékařství je typická židovská profese v Provenci a Itálii |
| H14 | H13 + koncové tvary písmen | hebrejské písmo má 5 koncových tvarů |
| H15 | středověké zkracování: slovo delší než 5 písmen = první 2 + značka + poslední 2 | každý písař to uměl |
| H16 | H14 + polovina písmen jako skupina 2 glyfů | kombinace |

#### Otisky (otevřený text: italština)

| | bits | len | len_sd | rigid | st-end | once | certain | ttr | hapax | repeat | bnd_mi | nb_mi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Voynich B (sloučené varianty)** | **1,89** | **4,38** | **1,54** | **0,80** | **0,83** | **0,99** | **0,08** | **0,19** | **0,66** | **0,01** | **0,24** | **177** |
| Voynich B (EVA) | 2,04 | 4,46 | 1,58 | 0,81 | 1,13 | 1,00 | 0,07 | 0,24 | 0,69 | 0,01 | 0,25 | 119 |
| H0 prostý text | 3,16 | 4,81 | 2,75 | 0,65 | 1,09 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,10 | 361 |
| H1 obrácená slova | 3,16 | 4,81 | 2,75 | 0,65 | −1,09 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,06 | 361 |
| H2 rotace | 3,46 | 4,81 | 2,75 | 0,62 | −0,14 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,08 | 361 |
| H3 prohozené dvojice | 3,58 | 4,81 | 2,75 | 0,63 | −0,13 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,09 | 361 |
| H4 prokládání | 3,63 | 4,81 | 2,75 | 0,65 | 0,33 | 0,90 | 0,00 | 0,30 | 0,67 | 0,00 | 0,10 | 361 |
| H5 slité a znovu rozdělené | 3,54 | 4,81 | 1,51 | 0,59 | −0,03 | 0,94 | 0,01 | 0,84 | 0,89 | 0,00 | 0,68 | 17 |
| H6 slabika = slovo | 2,81 | 2,34 | 0,69 | 0,68 | 0,60 | 1,00 | 0,01 | 0,08 | 0,33 | 0,00 | 0,50 | 841 |
| H7 písmeno → 2 glyfy | 2,35 | 9,62 | 5,51 | 0,79 | 0,80 | 0,96 | 0,19 | 0,30 | 0,67 | 0,00 | 0,05 | 361 |
| H8 H7 + homofony | 2,97 | 9,62 | 5,51 | 0,79 | 0,64 | 0,87 | 0,06 | 0,59 | 0,86 | 0,00 | 0,04 | −42 |
| H9 la/ma | 2,28 | 9,33 | 5,23 | 0,81 | 0,30 | 0,90 | 0,27 | 0,30 | 0,67 | 0,00 | 0,07 | 361 |
| H10 slabikové písmo | 2,06 | 3,00 | 0,00 | 1,00 | 2,25 | 1,00 | 0,13 | 0,08 | 0,33 | 0,00 | 0,47 | 841 |
| H11 H10 + varianty, předpona | 2,37 | 3,69 | 0,67 | 0,91 | 2,37 | 1,00 | 0,02 | 0,25 | 0,48 | 0,00 | 0,69 | 39 |
| H12 typ Naibbe | 2,41 | 3,50 | 0,50 | 0,86 | 3,03 | 1,00 | 0,01 | 0,09 | 0,22 | 0,00 | 0,01 | 150 |
| H13 bez samohlásek | 3,13 | 3,40 | 1,99 | 0,58 | 0,32 | 0,90 | 0,01 | 0,25 | 0,64 | 0,00 | 0,07 | 377 |
| H14 bez samohlásek + koncové tvary | 3,03 | 3,40 | 1,99 | 0,83 | 0,80 | 1,00 | 0,01 | 0,25 | 0,64 | 0,00 | 0,10 | 377 |
| H15 zkracování | 2,99 | 3,80 | 1,42 | 0,66 | 1,09 | 1,00 | 0,01 | 0,23 | 0,53 | 0,00 | 0,10 | 356 |
| H16 H14 + polovina písmen 2 glyfy | 2,28 | 4,95 | 2,94 | 0,87 | 0,56 | 1,00 | 0,15 | 0,25 | 0,64 | 0,00 | 0,09 | 377 |

#### Pořadí (vzdálenost od Voynichu; každý rys škálovaný rozpětím přes všechny výstupy; 0 = stejný otisk)

Nejbližší: H16 italština 0,208 · H14 italština 0,213 · H16 okcitánština 0,213 · H14 latina 0,220 · H15 latina 0,240 · H13 latina 0,244 · H10 okcitánština 0,248 … prostý text 0,30–0,33 … H5 a H8 nejdál (0,42–0,44).

Vzdálenost je hrubá (stejná váha pro všechny rysy, rysy spolu korelují). Rozdíly 0,21 vs. 0,30 jsou **směr, ne důkaz**.

#### Co z toho plyne

1. **Primitivní ruční transpozice (H1–H4) nic nevysvětlí.** Informaci na znak jen zvednou (3,2 → 3,5–3,6) a pevné pozice rozbijí — Voynich má obojí opačně. Slitý a znovu rozdělený text (H5) je daleko ve všem.
2. **Voynichovské slovo je slovo, ne slabika** (oprava mého dřívějšího odhadu): podíl slov, která se objeví jen jednou, je 0,66 — jako u italských slov (0,67), ne jako u slabik (0,33). Stejně to ukazují ttr (0,19 vs. slabiky 0,08).
3. **Tvar Voynichu nejlíp dává zápis bez samohlásek s koncovými tvary písmen (H14):** sedí pevnost pozic (0,83 vs. 0,80), začátek − konec (0,80 vs. 0,83), „nejvýš jednou ve slově“ (1,00 vs. 0,99) a hapaxy (0,64 vs. 0,66). Je to přesně způsob, jakým se psaly románské jazyky hebrejským písmem.
4. **Nízkou informaci na znak (1,89) dají jen rozvláčné zápisy** (písmeno jako skupina glyfů, výplň, slabikové bloky). Kombinace H16 ji přiblíží (2,28), ale rozbije rozptyl délky slov.
5. **Tři rysy nereprodukuje nic z testovaného:**
   - úzký rozptyl délky slov (1,54; prostý text 2,75, bez samohlásek 1,99; blízko jen zkracování 1,42),
   - slabší souvislost sousedních slov (177 vs. ~360 u všech slovních hypotéz) — mohla by ji vysvětlit mírná homofonie na úrovni slov (plná homofonie H8 dá −42),
   - vazba konce slova na začátek dalšího (0,24; slovní hypotézy 0,07–0,10, slabikové 0,47–0,69) — chce pravidlo, kdy začátek slova závisí na konci předchozího (jako `…y qo…`).

#### Pracovní hypotéza pro další kolo

Slovo po slově zapsaný jazyk (románský, případně latina) **bez samohlásek nebo zkrácený, s koncovými tvary**, kde část písmen je skupina glyfů, s volnými variantami podle zvyku písaře (mírná homofonie) a s pravidlem, podle kterého začátek slova navazuje na konec předchozího. Každý mechanismus zvlášť je dobový; dohromady jsou to 4 parametry, takže test musí stát na rysech, podle kterých se hypotéza nestavěla.

Nabízí se konkrétní stopa: **judeo-provensálština / judeo-italština v hebrejském písmu** (Provence a severní Itálie, 15. stol., lékaři). Ověřit na skutečných textech, ne na simulaci — hebrejským písmem zapsaná okcitánština nebo italština by šla porovnat přímo.

#### Kolo 3: skutečná písma (`real_scripts.py`)

| | bits | len | len_sd | rigid | st-end | once | ttr | hapax | bnd_mi | nb_mi | pořadí |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Voynich B** | **1,89** | **4,38** | **1,54** | **0,80** | **0,83** | **0,99** | **0,19** | **0,66** | **0,24** | **177** | |
| hebrejština (skutečná, koncové tvary) | 3,67 | 4,48 | 1,81 | 0,66 | −0,03 | 0,97 | 0,59 | 0,80 | 0,09 | 69 | #28 |
| arabština (skutečná, tvary podle pozice) | 3,49 | 4,87 | 1,98 | 0,85 | −1,08 | 0,96 | 0,55 | 0,78 | 0,22 | 150 | #19 |
| italština arabským písmem (styl aljamiado) | 2,78 | 4,81 | 2,75 | 0,79 | 0,77 | 1,00 | 0,28 | 0,65 | 0,10 | 364 | **#2** |
| španělština arabským písmem | 2,66 | 4,21 | 2,26 | 0,78 | −0,21 | 1,00 | 0,18 | 0,57 | 0,14 | 732 | #9 |
| okcitánština arabským písmem | 2,94 | 4,52 | 2,97 | 0,81 | −0,28 | 0,91 | 0,37 | 0,77 | 0,19 | 454 | #21 |
| italština hebrejským písmem (5 koncových tvarů) | 2,97 | 4,28 | 2,32 | 0,71 | 1,59 | 0,91 | 0,27 | 0,66 | 0,06 | 374 | #15 |

- **Oprava k H14:** jeho dobrá pevnost pozic byla zčásti artefakt — simulace dala koncový tvar každému písmenu. S realistickými pěti koncovými tvary (hebrejské písmo) vyjde pevnost jen 0,64–0,71.
- **Pevné pozice Voynichu dá písmo s tvary podle pozice u všech písmen** (arabský typ): 0,78–0,81 u všech tří románských jazyků.
- Skutečná hebrejština a arabština jsou daleko hlavně kvůli vlastnostem svého jazyka (předpony a člen na začátku slova → jednotvárné začátky; bohatý slovník) — ne kvůli písmu.
- Ani nejlepší písmo nevysvětlí nízkou informaci na znak, úzký rozptyl délek slov, slabší souvislost sousedů a silnější vazbu přes mezeru.

#### Další kroky

1. Otisk skutečného textu v hebrejském písmu (hebrejština i judeo-románské texty), s koncovými tvary jako samostatnými znaky.
2. Parametrický průchod: H14/H15 + podíl dvouglyfových písmen + míra homofonie + pravidlo návaznosti; vyhodnotit jen na rysech, které se nepoužily k ladění.
3. Stejné pro Voynich A.
4. Lepší vzdálenost (váhy podle rozptylu rysu mezi vzorky téhož jazyka).

### 3. 10. 20:48 · Karta hypotézy H-sever (stav 30. 9. 2026 ráno)

**Hypotéza:** Voynichův rukopis je foneticky zapsaná souvislá řeč severoitalského (nebo blízkého alpského) románského nářečí, vlastním písmem, po úsecích (řádcích), se zápisem hláskového spojování slov. Slova jsou zapsaná úsporně (krátké jádro + šablona), takže text sám nestačí k jednoznačnému čtení.

#### Co ji podporuje (změřeno, viz log.md)
1. Pomocná samohláska vkládaná podle konce předchozího slova (po souhlásce ano, po samohlásce ne) — z testovaných jazyků píše jen italština.
2. Souhláskové konce slov skoro jen n/l/r, žádné -s ani -t → italorománština bez sigmatického plurálu.
3. Podíl souhláskových konců 50–60 % (toskánský pravopis 17 %) → odhazování koncových samohlásek po n/l/r (severní nářečí).
4. Nejméně souhláskových shluků ze všech jazyků (0,09) a skoro žádné zdvojené souhlásky (0,3 %) → ztráta zdvojených souhlásek (severní nářečí), fonetický zápis.
5. Informace na slovo ~9 bitů, pokrytí 10 nejčastějšími slovy 20–23 % → jazyk s mnoha malými slovy (analytický), jako italština/francouzština.
6. Kresby (vlaštovčí cimbuří, oblečení) ukazují na severní Itálii (literatura).

#### Co jí odporuje nebo nesedí
- ~~Shoda koncovek sousedů ve Voynichu ~1,0, v severoitalských textech 1,33–1,48.~~ VYŘEŠENO simulací za podmínky, že písmo píše všechny koncové samohlásky jedním znakem: italština/benátština pak 0,98–1,02 (Voynich 1,04), kastilština a okcitánština 1,21–1,23 (shodu nese -s). Zároveň to je 7. podporující rys: shodu blízko 1 dá jen jazyk se samohláskovou shodou.
- qo- po -y a na začátku řádku nemá italskou obdobu.
- Suchotinovy třídy jen zčásti sedí s třídami z hranice slov (ch, d, s).
- Typologie chování slov je zkreslená žánrem, benátská próza vyšla daleko.

#### Předpovědi, které ji mohou shodit (na textech s psaným odhazováním, agent)
- P1: nářeční text s psanou apokopou má podíl souhláskových konců blízko 50 %, konce n/l/r, málo -s.
- P2: shoda koncovek sousedů v něm klesne (odhozené samohlásky nenesou shodu).
- P3: zdvojené souhlásky v něm vzácné.
- P4: nic z toho nesmí platit stejně dobře pro jazyk mimo severní Itálii (okcitánština, katalánština, francouzština ve fonetickém zápisu).
Pokud P1–P3 selžou i u nářečních textů s apokopou, hypotéza padá.

#### Aktualizace po rešerši nářečí (dialect_survey.md)
- Žádné nářečí nemá všechny rysy. Pomocná samohláska podle souseda a zdvojování (F1, F6) = Toskánsko/střed/Sardinie; konce bez -s a apokopa (F3, F4) = galoitalská nářečí bez F1/F6.
- H-sever se tím mění na **H-pomezí**: toskánsko-emilské/romaňolské pomezí (linie La Spezia–Rimini), nebo toskánština zapsaná písmem, které nerozlišuje koncové samohlásky (tím zmizí shoda i část rozdílu v koncích), nebo psaná severní koiné s toskánskou vrstvou.
- Simulace: toskánština + všechny koncové samohlásky jedním znakem dá shodu 0,98 (Voynich 1,04), ale podíl souhláskových konců jen ~17 % → konce n/l/r v 50 % slov by pak musely být něco jiného (šablona, zkratky) → otevřené.

#### Přímé rozluštění (word_solver.py)
- Zjednodušený zápis (jádro bez samohlásek + třída koncovky) je nasycený: rozluští se na „platná slova“ stejně dobře jako zamíchaný text. Dilema: koncovka buď nese jen třídu (jádra pak moc krátká), nebo víc (pak nejde o prostou záměnu písmen). Další krok vyžaduje nový model šablony, kde koncovka nese část kmene, nebo vnější kotvy.

#### Protidůkaz: slovosled (30. 9. ráno)
- Malá častá slova v románských jazycích „hledí dopředu“ (člen, předložka před slovem): podíl 0,54–0,63 (top 20). Voynich B stabilně 0,44–0,48 (poloviny i třetiny) = jako germánské jazyky, latina, hebrejština. Voynich A 0,54–0,55 (kolísá).
- Generátor H-samohláska z italštiny zdědil 0,62 → na tomto rysu selhal.
- Výhrada: nejčastější „slova“ B jsou obměny šablony (kain, kedy, keedy…), ne nutně funkční slova.
- ~~Stav: italská hypotéza pro B OSLABENA~~ STAŽENO: na jádrech měřítko jazyky nerozlišuje (0,53–0,60) a Voynich je pod všemi → nízký podíl u Voynichu nafukují hraniční jevy (konec slova předpovídá druh dalšího jádra), ne slovosled. Slovosled tímto měřítkem u Voynichu změřit nejde.

#### P1 na skutečných nářečních textech (30. 9.): SELHALA
- Psaná apokopa existuje (janovština, starolombardština, furlanština, piemontština, sardinština), ale žádný text nemá Voynichovu kombinaci ~50 % souhláskových konců jen na n/l/r bez -s/-t. Janovština má správnou sadu (n/l/r 0,87, bez -s/-t), ale jen 26 % souhláskových konců.
- Důsledek: argument „konce n/l/r = odhozené samohlásky severního nářečí“ neplatí; Voynichovy konce -n/-l/-r jsou nejspíš (aspoň zčásti) součást šablony. Zůstává: žádné -s ani -t (to by šablona také mohla vysvětlit — pak by tento argument pro italorománštinu slábl).
- Kontextová prostesi se ukázala i v sardinské Carta de Logu (malý vzorek) → italská obdoba není výhradně toskánská.

#### Slovní zisk (30. 9. dopoledne): H-pomezí ve tvaru „voynichovské slovo = slovo jazyka“ PADÁ
- Held-out jazykový model (`lm_gain.py`, `lm_scan.py`): identita předchozího slova přidá k předpovědi dalšího 0,003–0,005 bitu; 412 dobových textů 0,031–0,67, i souhláskové kostry 0,13–0,32, i slabiky (MI) víc než slova. Každá jednotka otevřeného textu zapsaná 1:1 (slovo, slabika, kostra) je tím vyloučená.
- Záchrana „jazyk s volnými variantami zápisu“: potřebuje ~8 náhodných zápisů na slovo (simulace), což zvedne unigram o ~2,4 bitu → výchozí jazyk by měl ~6,8 bitu na slovo (nejchudší skutečné texty ~8,5). Nepravděpodobné, ne vyloučené.
- Slučitelné zůstává: (a) nesmysl / generátor; (b) šifra, kde slovo nese menší jednotku (písmeno, slabiku) + náhodnou výplň — simulace dává zisk 0,011.
- Důsledek pro dosavadní podpory: „hláskové spojování slov“ (pomocná samohláska podle souseda) je pak buď pravidlo mezi *jednotkami šifry/generátoru* (grafická konvence), nebo spojování přes hranice *slov otevřeného textu*, které se v zápisu po písmenech/slabikách náhodou kryje s mezerami. Italská obdoba ztrácí váhu jako doklad jazyka; zůstává jako doklad, že pravidlo vypadá jako fonetické.
- Nový směr: rozlišit (a) a (b). U (b) musí existovat jednotka menší než slovo s vazbou ~1 bit mezi sousedními slovy; rysové testy ji u náhodného přiřazení nenajdou (simulace), takže potřebujeme test, který nezávisí na tom, jak je písmeno ve slově zakódované.
- **(b) písmeno na slovo — útok HMM (`letter_hmm.py`):** přechody písmen 6 jazyků, emise učené EM; simulovaná šifra: italština +0,28 bitu nad zamíchanou kontrolou (ostatní +0,11–0,21); Voynich B +0,01–0,07, A −0,02–0,08 → skrytý řetězec písmen chybí. (b) přežívá jen s většími jednotkami (dvojice písmen / slabiky), a ty naráží na jednoslovné popisky.
- **Stav:** eliminací vede (a) — text vyrobený s pravidly na hranici slov, tématem po stránkách a mírným opakováním ob slovo; smysluplná alternativa musí vysvětlit, jak obsah nezanechá žádnou sekvenční stopu.

#### Co zůstává otevřené (30. 9. odpoledne)
| třída | stav | co ji drží / co proti |
|---|---|---|
| (a) text bez čitelného obsahu, pravidla na hranici, téma po stránkách, ABA 2,6× | **vede eliminací** | proti: stránky mají obsahově specifický slovník bez pomalého driftu (jako skutečný herbář; uvnitř listu mírně podobnější 1,49 vs Macer 1,21) |
| (b1) písmeno na slovo + výplň | bez nul oslabena; **s ~50 % nul otevřená** | HMM bez nul: simulace +0,28, Voynich ≤ 0,07; s 50 % nul je útok slepý; hrubá síla: k = 4, volba podle hranice, 50 % nul → 18/19; i útok s nulovými stavy (`null_hmm.py`) je při 50 % nul slepý → **statisticky nerozhodnutelné** |
| (b2) slabika na slovo + výplň | nerozhodnuto | HMM nemá sílu (simulace i Voynich +0,02–0,07); proti: 87 % jednoslovných popisků |
| (c) smysluplná slova, pořadí v řádku zamíchané, kaligrafické pravidlo | oslabena | kalibrace +22–40 mbit na všech lazích, Voynich ~0 ± 20 |
| (d) většina slov jsou nuly, skutečná slova řídce | oslabena pro rysem značené nuly | 16 podmnožin podle rysů: zisk ≤ 0,004, kalibrace 0,055–0,22 při stejném n; libovolné podmnožiny neotestovány |
| přirozený jazyk / šifra zachovávající slova | **vyloučeno** | zisk slova 0,005 vs 412 textů ≥ 0,031 |

#### Co přibylo 1. 10. 2026 (podrobně v `log.md`, oddíly od „1. 10. 2026“)
- **Častá slova se shlukují** (počty téhož slova v sousedních blocích kolísají 1,5–1,7× víc než hod mincí; uvnitř jedné sekce a ruky, 5–10 sd). Šifra po písmenech s pevným klíčem dává 1,0 (frekvence písmen jsou rovnoměrné), generátor bez obsahu `gen_a` 1,0–1,2. Skutečné texty 1,04–1,79 (5.–95. percentil ze 412).
- **Mění se celé rodiny tvarů, ne jednotlivá slova:** slova, která chodí po stránkách spolu, mají v 91 % stejný konec (`okedy+qokedy`, `qokeey+okeey`); „rivalů“ (slova, která se vytlačují — to by dělala šifra s kolísající volbou homofonu) je 1 proti 11 společníkům.
- **Jednotkou je arch pergamenu, ne pořadí čtení ani obrázek:** stránky téhož archu si jsou podobné jako líc a rub jednoho listu, sousední listy z jiného archu ne (herbář A p ≤ 0,0005; hvězdy, lázně p 0,0005–0,04). Platí i pro vzácný slovník. Pozdní herbářové stránky (složky O, Q) mají slovník farmacie, ne raného herbáře.
- **Počasí archu má víc nezávislých směrů;** hlavní přes celý rukopis je plynulý přechod A→B bez mezery.
- **Žádná vrstva slova není rovnoměrná** (ani „kostra“ bez `e o a y q i`, ani jednotlivé znaky).
- **Koncovky: málo různých × každý kmen bere skoro všechny** — 11–24 dvouznakových konců pokryje 90 % slov (412 textů: nejméně 32), kmen bere 2,5–3,0 konce u A a hvězd (texty nejvýš 2,29).
- **Popisky nejsou z častých slov:** 13 % mezi 100 nejčastějšími typy (náhodné slovo textu 45 %), 47 % se v textu nevyskytuje.
- Oprava téhož dne: „počasí koncovek 1,5–4× silnější než v herbářích“ platilo jen na 8 vybraných textech; na 412 textech je Voynich v horní části rozdělení mezi heslovitými a seznamovými texty, ne mimo.

| třída | stav po 1. 10. | proč |
|---|---|---|
| (a) text bez čitelného obsahu | **vede dál, ale `gen_a` nestačí** (18/21) | chybí stav archu; opisování z archu ho nevyrobí (`gen_c` nejvýš 18/21) → arch má vlastní nastavení. Námitka „stránky mají obsahový slovník jako herbář“ padla: slovník patří archu |
| (b1) písmeno na slovo + výplň, pevný klíč | **vyloučeno** | častá slova by byla rovnoměrná (1,0), jsou 1,5–1,7; popisky by byly samé nuly |
| (b1′) totéž s mnoha tabulkami a oblibou tabulky po arších | otevřené, drahé | musí vysvětlit společníky se stejným koncem, tj. tabulky = rodiny tvarů |
| (b2) slabika na slovo + výplň | oslabeno stejně jako b1 | slabiky jsou v textu taky rovnoměrnější než Voynichova slova (neměřeno přímo — dodělat) |
| text popisující obrázek na stránce | **oslabeno** | slovník jde za archem a výrobní dávkou, ne za kresbou |
| seznam / hesla bez větné stavby | **nově na stole** | shluky a počasí koncovek jako u encyklopedií, astrologických tabulek a pozemkových knih; nulový zisk slova u seznamu čekáme. Proti: častá slova jako u textu s funkčními slovy |

# Záznamy měření

## 28.–29. 9. 2026: je `q` oddělovač slov?

## Cíl
- Ověřit tvrzení: `q` stojí skoro výhradně na začátku slova (EVA transkripce).
- Když ano, změřit podpis oddělovače: četnost, nikdy 2× za sebou, rozestupy ~ délky slov.

## Plán
1. Stáhnout transkripci ZL (IVTFF) z voynich.nu
2. Parsovat, vzít jen odstavcový text (`P`)
3. Pozice `q` ve slově, četnost, sousedství, rozestupy

## 17:17  Data
- ZL3b-n.txt (verze 3b, 13/05/2025), 8510 řádků IVTFF
- mezery: `.` jistá, `,` nejistá — obě beru jako hranici slova
- `[a:o]` alternativy → beru první čtení, `{}` ligatury rozbalím, `@NNN;` vzácné glyfy → `?`
- per stránka: `$L` = Currier A/B, `$I` = typ ilustrace

## 17:19  Výsledek
- `q` na začátku slova: CONFIRMED — 5326/5359 (99,4 %); výjimky jsou hlavně slepená slova (`chedyqokam`, `teyqokedy`)
- za `q` následuje `o` v 97,6 % případů → `qo-` se chová jako předpona slova
- `q` jako oddělovač: FALSIFIED
  - q-slova se nevyhýbají: po q-slově q-slovo 13,3 % vs základ 9,3 % (A), 21,4 vs 18,6 % (B)
  - rozestupy mezi q-slovy: geometrické, nejčastější je 1, shodné se zamícháním textu, žádný vrchol
  - četnost se mezi A a B liší 2×: 9,9 % vs 18,0 % slov
- vedlejší: q-slova se vyhýbají konci řádku (A: 4,8 % na konci vs 10,1 % uprostřed)

## 17:27  Pozice všech glyfů ve slově
- na začátku: `q` 99,4 %
- na konci: `n` 98,8 %, `m` 96,2 %, `y` 86,6 %, `g` 84,4 %, `r` 77,0 %
- uprostřed: `i` 99,8 %, `e` 99,0 %, `a` 85,6 %
- `h` a `c` nepočítat: jsou to artefakty EVA (`ch`, `sh` je jeden glyf)
- → abeceda je rozdělená na třídy podle pozice; `q` je jen nejvýraznější případ

## 17:41  Hypotéza: slova psaná pozpátku
- Test: u latiny jsou začátky slov pestré a konce jednotvárné; u obrácených slov by to bylo naopak
- Latina (Caesar, 20 570 slov): začátek H=4,04 bit, konec 3,28 → rozdíl +0,76
- Voynich A: začátek 3,49, konec 2,73 → +0,76; Voynich B: 3,34 vs 2,34 → +1,00
- → FALSIFIED pro obrácenou latinu / jazyk s jednotvárnými koncovkami: Voynich má stejný směr jako latina čtená normálně

## 17:47  Aljamiado — literatura
- vyvracející studie: žádnou jsem nenašla
- návrh existuje: Joachim Dathe, blog voynich2arabic — osobní blog, bez ověření na neviděném textu, poziční tvary písmen neřeší
- Parisel 2026 (arXiv 2604.19762): uvnitř slov je struktura zprava doleva, na hranicích slov zleva doprava; v angličtině, francouzštině, hebrejštině ani arabštině to nenašel
- otevřené: srovnával arabštinu s rozepsanými pozičními tvary? Unicode je normálně nekóduje zvlášť → nejspíš ne (neověřeno)

## 17:48  Další krok: stejný test na staré němčině a staré češtině
- BLOCKED: cs.wikisource API → 429 (rate limit, bez User-Agentu). Alternativa: vlastní UA, víc stránek v jednom požadavku, pauzy.

## 17:58  Začátek vs. konec slova — víc jazyků
- latina +0,76 | němčina (Ackermann, rukopis) +0,76 | stará čeština (Dalimil) −0,05 | čeština (Babička) +0,05
- Voynich A +0,76 | Voynich B +1,00
- OPRAVA: čeština se NEchová jako latina; konce slov jsou stejně pestré jako začátky (a, e, o, i, u)
- → u češtiny test směr čtení nerozliší; ale ostrý rozdíl u Voynichu k češtině psané písmeno po písmenu nesedí v žádném směru
- verš vs. próza v češtině stejné → rým výsledek nezkresluje

## 18:01  Italština a španělština
- Predikce: italština výrazně kladný rozdíl (konce skoro jen a/e/i/o); španělština kladný, ale menší (-s, -a, -o, -e, -n, -r, -l)
- Korpusy: Decameron (it.wikisource), El conde Lucanor 1335 (es.wikisource)
- BLOCKED: it.wikisource action=parse → prázdná odpověď (rate limit). Alternativa: Project Gutenberg přes gutendex, jeden požadavek na knihu.
- Korpusy: italština = Boccaccio, Comento (1373–74), 90 210 slov; španělština = El conde Lucanor (1335), jen řádky 506–8843 (bez moderního prologu a poznámek)

## 18:10  Analýza „bez tvaru“ (návrh od RemoteFox)
- každý text: úsek 10 000 slov → 200 nejčastějších slov dostane číslo, zbytek = uzel „neznámé“
- matice 201×201: pravděpodobnost, že za slovem i následuje j (řádek = co následuje, sloupec = co předchází)
- párování dvou jazyků = hledání permutace slov, při které se matice nejvíc překrývají (graph matching, FAQ ze scipy); skóre = kosinová podobnost po odmocnině
- kontroly: (1) dvě poloviny stejného jazyka musí vyjít nejpodobněji, jinak metoda nefunguje; (2) zamíchaný text = null; (3) u stejného jazyka změřit, kolik slov párování přiřadí správně

## 18:22  Výsledky
- začátek vs. konec: italština +1,11, španělština +0,71 → predikce CONFIRMED
- párování dvou půlek stejného jazyka (střídavě po ~280 slovech, 10k slov na půlku), podíl správně spárovaných slov / mezi top 50:
  - španělština 84 % / 98 %, italština 63 / 86, stará čeština 53 / 84, latina 46 / 82, čeština 29 / 52
  - Voynich B 15 % / 30 % → nejhorší ze všech
- OPRAVA průběžného výsledku: první dělení (první vs. druhá půlka) dalo Voynichu 4 %, ale šlo hlavně o rozdíl mezi sekcemi; při střídavém dělení 15 %
- chyby u Voynichu: záměny v rodině qok- (qokedy ↔ qokain ↔ qokeedy ↔ qokeey…) → v kontextu jsou zaměnitelné
- který jazyk: nerozlišitelné; podobnost napříč jazyky je slabá, španělština vychází blízko všem (pokrývá nejvíc textu), Voynich je nejblíž zamíchanému textu

## 18:31  Hypotéza: varianty qok- jsou jedna jednotka
- Test: sloučit a zopakovat párování Voynich B (sudé vs. liché stránky, 10k)
  - varianta 1: zkrátit opakované znaky (ee→e, ii→i)
  - varianta 2: všechna slova na qok- = jeden symbol
  - varianta 3: obojí
- Null: sloučit náhodná jiná slova se stejným podílem textu (10×) — zlepšení musí být větší než tohle
- Pak: nejlepší varianta proti jazykům, porovnat s „X proti X“

## 18:35  Výsledek slučování
- rodina qok-: 173 tvarů, 2547 výskytů (11 % textu B)
- správně spárováno / top 50: surový 15 / 30 %, qok- jako jeden 18 / 46 %, ee/ii 15 / 36 %, obojí 14 / 38 %
- null (10× náhodné sloučení 11 % textu): 5–15 % / 14–40 %, průměr ~12 / 28 %
- → qok- lepší než všech 10 náhodných: slabý důkaz, že je to jedna jednotka (PLAUSIBLE, ne CONFIRMED)
- ee/ii všude: nepomáhá → globálně slučovat nejde
- kosinová podobnost roste s jakýmkoli sloučením (0,44 → ~0,59 i u náhodného) → jako měřítko tu nic neříká
- proti jazykům i po sloučení: 0,37–0,46 vs. X proti X 0,48–0,72 → pořád nesedí

## 18:40  O krok dál: sousedé na vzdálenost 1 a 2 (návrh od RemoteFox)
- druhá matice: dvojice slov (w_t, w_t+2); jedna permutace musí sedět na obě matice zároveň
- scipy umí jen jednu dvojici matic → vlastní FAQ pro víc matic (stejný algoritmus: Frank-Wolfe + přiřazovací problém)
- kontrola: na jediném kroku musí dát totéž co scipy (latina 46 %, Voynich B 15 %)
- pak: 1 krok vs. 1+2 kroky pro všechny jazyky, Voynich B surový a s qok- sloučeným
- FALSIFIED (moje implementace): na 1 kroku latina 5 % vs. scipy 46 % → výsledek zahozen
  - příčina: gradient pro tr(AᵀPBPᵀ), ale cíl a line search pro tr(APBPᵀ); matice nejsou symetrické
  - oprava: všude Aᵀ, pustit znovu

## 18:52  Výsledek 1 vs. 1+2 kroky (po opravě)
- kontrola OK: 1 krok ≈ scipy (latina 45 vs. 46 %, španělština 84 vs. 84 %)
- top 50, 1 krok → 1+2 kroky: španělština 98→100, italština 92→94, stará čeština 88→88, čeština 54→52, latina 80→70
- Voynich B 42→18, Voynich B qok 38→44
- proti jazykům (1+2): Voynich pořád pod „X proti X“ u všech pěti
- OPRAVA: výsledek „qok- sloučení pomáhá“ neobstál; tady surový 42 % vs. sloučený 38 % (scipy dal 30 vs. 46) → rozdíl je v šumu optimalizátoru (~±10 b.)

## 19:00  Přesměrování: pointa je matchování MEZI jazyky
- porovnání jazyka se sebou = jen pravítko (strop)
- 1) kontrola: italština↔španělština, latina↔italština — najde párování skutečné překlady funkčních slov?
- 2) normalizovaná podobnost: skóre(X,Y) / √(strop X · strop Y), 1,0 = jako jazyk sám se sebou
- 3) Voynich B → na která slova latiny/italštiny/španělštiny se spárují jeho nejčastější slova

## 19:05  Výsledek matchování mezi jazyky
- italština→španělština: 5/22 funkčních slov správně (di→de, che→que, il→el, del→del, e→et; staroš. „et“ = „a“, ve slovníčku chybělo), náhoda ~0,1
  - zbytek posunutý podle pořadí četnosti: la→a, a→en, in→non, non→por
- latina→italština: 1/16 (et→e)
- normalizovaná podobnost nepozná ani italštinu–španělštinu (0,72 < latina–čeština 0,79) → odráží výšku stropu, ne příbuznost
- Voynich nejblíž latině/češtině (0,80/0,81) = stejný artefakt; párování slov Voynichu ≈ frekvenční seznam latiny → bezcenné
- → FALSIFIED v této podobě (top 200, 10k slov): mezi různými jazyky párování skutečné překlady nenajde
- OPRAVA: „porovnání se sebou je k ničemu“ jsem odkývala moc rychle — X zašifrované záměnou slov JE pro algoritmus X proti X

## 19:10  Dosazení: co by bylo, kdyby slova Voynichu byla jazyk X (návrh od RemoteFox)
- párování najdu na sudých stránkách Voynichu B, dosadím do lichých (neviděných)
- skóre: o kolik bitů na slovo je pořadí slov „víc X“ než samotné četnosti (bigram vs. unigram model X, trénovaný na jiné půlce X)
- kontroly: skutečné X (strop) | čeština a italština „přeložené“ stejným postupem (určitě nejsou X) | zamíchaný Voynich
- predikce: dosazený Voynich bude vypadat jako X, ale ne líp než kontroly

## 19:14  Výsledek dosazení
- zisk pořadí slov (bity na dvojici): skutečné X +0,60 až +1,42 | italština→latina −0,16 | čeština→X −0,64 až −0,73 | Voynich→X −0,86 až −1,03 | zamíchaný Voynich −1,00 až −1,13
- predikce CONFIRMED: dosazený Voynich vypadá jako X jen slovy; pořadím je horší než čeština „přeložená“ do X a skoro jako zamíchaný text
- ukázka latina: „· legiones · legatos non cum · · · locis non et · · aciem ac circiter causa esset de …“

## 19:30  Jazyky, které skládají slova z přípon (návrh od RemoteFox)
- Hypotéza: jazyk, který skládá slova z kmene a přípon (maďarština, finština, baskičtina, turečtina), vyjde v testu „stálých rolí slov“ stejně nízko jako Voynich
- Test: stejné porovnání sudé/liché půlky jako u češtiny (správně spárovaná slova mezi top 50) + začátek vs. konec slova
- Navíc šifra od RemoteFox: každé písmeno češtiny má 2 zápisy po 2 znacích, vybírá se náhodně
  - predikce: spadne na úroveň Voynichu a vzniknou rodiny zaměnitelných variant jako qok-
- Korpusy: maďarština (Surányi + Tömörkény, 62k slov), finština (Aho + Canth, 41k), baskičtina (Axular: Gero, 1643, 77k); turečtina ani baskičtina na Gutenbergu nejsou
- Detektor variant: dvojice slov s editační vzdáleností ≤ 2 a obě aspoň 5× v textu; sloučit, když mají podobnější sousedy než 99 % náhodných dvojic; u šifry změřit, kolik sloučení je opravdu stejné slovo

## 19:48  Výsledky
- top 50 správně spárováno: španělština 98 % | finština 74 | baskičtina 59 | čeština 52 | maďarština 52 | Voynich B 30
- → jazyky s příponami: FALSIFIED jako vysvětlení; vycházejí jako čeština, ne jako Voynich
- šifra od RemoteFox: čeština 52 → 16 %, španělština 98 → 16 % → CONFIRMED: klesne na úroveň Voynichu i pod ni
- detektor variant na šifře: 16 → 33–38 %, ale jen 54–59 % sloučení je správně → funguje napůl
- detektor na Voynichu: 30 → 7 % — slepil nejčastější slova (chedy, ol, shedy, aiin, daiin, qok-…) do jedné třídy → v téhle podobě na Voynich nepoužitelný
  - důvod: častá slova Voynichu jsou krátká, podobná si tvarem (ol/or/ar) a sdílejí sousedy; řetězení je spojí všechna

## 19:58  Homofony na úrovni znaků (návrh od RemoteFox)
- dvojice znaků: (1) podobnost okolí vlevo/vpravo, (2) stálost poměru napříč kontexty (rozptyl ≈ 1 = náhodná volba, ≫ 1 = různá písmena)
- kalibrace: čeština a latina (přirozené) | čeština + šifra RemoteFox (homofony známé) | Voynich B ve dvou segmentacích; všechno 23k slov
- predikce: ve Voynichu vyjdou nahoře k/t a p/f

## 20:02  Výsledek homofonů na úrovni znaků
- šifra RemoteFox (známé kódy): 30/31 skutečných homofonů nahoře, podobnost ≥ 0,996, rozptyl poměru ≈ 1 → detektor funguje
- přirozené: čeština nejlíp é/ý 0,937 (rozptyl 24), latina c/h 0,920 (48)
- Voynich B: sh/ch 0,989 (22) | k/t 0,983 (37) | cth/ckh 0,969 (5,7) | p/f 0,965 (8,6) | pak prudký pokles (r/l 0,89)
- → predikce k/t, p/f CONFIRMED; tyhle dvojice jsou zaměnitelnější než jakákoli dvojice písmen v češtině/latině
- → ale volba mezi nimi NENÍ náhodná (rozptyl 6–37, ne ≈ 1): spíš jako české é/ý — stejná místa, rozhoduje pravidlo
- varianta s e/ee/ii: ii/iii/i zaměnitelné (0,97–0,99, rozptyl ~50); e/ee mezi top dvojicemi není

## 20:10  Co rozhoduje mezi k a t?
- predikce: hlavně samotné slovo a písař (jazyk A/B); pozice v řádku málo
- kandidáti: soused vlevo/vpravo, rám slova (qo_edy), pozice v řádku, první řádek odstavce, písař ($H), jazyk ($L), sekce ($I), stránka, poslední k/t dřív na řádku
- měření: pravidlo „v této kategorii většinou k/t“ naučené na sudých stránkách, testované na lichých → přesnost proti základní úrovni; plus informace v bitech po odečtení náhody
- výsledek 1: nic nepredikuje k/t líp než „vždycky k“ (62,7 %); nejvíc rám slova 7 % informace, písař 0 %, jazyk 0 % → predikce FALSIFIED
- mezera: sousední SLOVA netestována (tak funguje české é/ý) → přidat + kalibrovat na é/ý v češtině
- kalibrace čeština é/ý (základ 63,5 %): koncovka následujícího slova → 78,5 % (42 % informace), rám slova 25 % → gramatika je dobře vidět
- Voynich k/t (základ 62,7 %): rám slova 7 %, předchozí slovo 3 %, následující slovo 2 %, jeho koncovka 0 % → nic
- → OPRAVA: k/t se NEchová jako é/ý; chová se jako mince zatížená asi 2:1 (≈ šifra RemoteFox s nerovnou mincí)
- rozptyl 37 z minula byl zavádějící: při tisících výskytů odhalí i drobnou odchylku; skutečný vliv kontextu je malý

## 20:25  Nerovná mince: člověk z hlavy, nebo pomůcka? + trojice (návrh od RemoteFox)
- hypotéza RemoteFox: volba „z hlavy“ → člověk je vždy biased
- testy: (1) podíl k u každého písaře — improvizace = každý jiný sklon; (2) opakování k-k/t-t proti náhodě — lidé střídají moc (vyhýbají se opakování)
- predikce: podíl bude u všech písařů stejný (písař = 0 % informace) → spíš pravidlo/pomůcka než hlava
- trojice: tři navzájem zaměnitelné znaky; kontrola na šifře RemoteFox se 3 zápisy na písmeno; u nalezené trojice test mince

## 20:35  Výsledky: mince, písaři, trojice
- podíl k: jazyk A 59–63 %, jazyk B 65–67 %; uvnitř jazyka se písaři liší jen o 2–4 body (na hraně) → predikce „všichni stejně“ FALSIFIED, ale rozdíl jde hlavně po A/B, ne po osobách
- opakování k/t na řádku: 62,5 % vs. náhoda 57,5 % (i po odečtení kolísání mezi stránkami a bez stejných slov)
  - efekt slábne se vzdáleností: soused +5 b., o 2 dál +2, o 3 dál +1, o 5 dál 0 → setrvačnost ruky
  - kostka = žádná závislost; člověk, který se snaží o náhodu = naopak střídá → ani jedno; spíš zvyk „napiš, co jsi napsal před chvílí“
- trojice: detektor na šifře se 3 zápisy OK (0,99, vše správně); Voynich: jediná trojice i/ii/iii (0,972), ostatní ≤ 0,76
  - i/ii/iii silně podle jazyka/písaře: písař 1 (A) píše „ii“ v 76 %, písaři 2 a 3 (B) v 55 %

## 20:45  Sloučení variant a znovu testy
- nejdřív test mince pro ch/sh (zatím jen podobnost okolí); slučovat jen to, co projde
- sloučení: t→k, f→p, cth→ckh, i/ii/iii→i (+ sh→ch, pokud projde)
- znovu: entropie na znak (čekám pokles) | porovnání půlek Voynichu B | „přeložení“ do 7 jazyků + zamíchaný Voynich jako kontrola

## 20:50  Výsledky po sloučení variant
- ch/sh: test mince prošel (nic nepredikuje líp než „vždycky ch“, 71,4 %) → sloučeno taky
- informace na znak: latina 3,29 | čeština 3,52 | Voynich surový 2,13 | sloučený 1,95 bitu → predikce CONFIRMED (ještě méně)
- půlky Voynichu B: top 50 30 % → 46 % (blízko češtiny/maďarštiny 52 %), ale v rozsahu šumu optimalizátoru (~±10) → jen náznak
- „překlad“ do 7 jazyků: sloučený Voynich je ve všech jen o 0,15–0,31 bitu nad zamíchaným textem, žádný jazyk nevyčnívá; skutečné texty +0,14 až +1,41
- surový vs. sloučený nelze srovnat napřímo (jiné pokrytí slov); srovnávat jen proti vlastní zamíchané kontrole

## 21:00  Dvě hypotézy
- A) transpozice (moje): text zapsaný do tabulky a přečtený po sloupcích → původní sousedé skončí pod sebou nebo v pevné vzdálenosti
  - test: souvislost slov vedle sebe (vzdálenost 1..12) vs. pod sebou (další řádek); kontroly: latina v řádcích, latina transponovaná
  - predikce: vyhrají vodorovní sousedé (nejisté)
- B) výplň „la/ma“ (RemoteFox): část znaků je výplň podle pravidla (ahoj → laahmaoj), čtenář ji ignoruje
  - test: jde výskyt qo- / -y / -dy předpovědět z okolí nebo ze zbytku slova? výplň ano, obsah ne
  - kontroly: čeština (skutečné předpony/koncovky), čeština v la/ma (výplň jistá)
- A) výsledek (milibity nad zamíchaným textem): latina vedle 207 / pod 4 | transponovaná latina vedle 8 / pod 166 / ve vzdálenosti 10: 166 | Voynich B vedle 178 / pod 20, plynulý pokles 27, 19, 11…
  - → transpozice FALSIFIED; Voynich má souvislost u sousedů jako přirozený text (malé „pod“ = efekty pozice v řádku)
- B) upřesnění RemoteFox, kandidáti: qo- a -ey; přidávám -dy a -ain pro srovnání
- B) výsledek výplně:
  - „zbytek slova“ předpoví všechno (i skutečné české morfémy 42–60 %) → tenhle test nic nerozlišuje (slabina návrhu)
  - sousedé: čeština i la/ma 0–1 % | Voynich qo- z konce předchozího slova 10 %, -ey/-dy/-ain ze začátku dalšího 7 % → Voynich má vazbu přes mezeru, čeština ne
  - pravidlo: po slově na -y začíná další slovo na qo- v 31 % (po -n/-r/-l 5–9 %); před qo- končí slovo na -dy v 48 % (před ch- 16 %)
  - odstranění qo-/-ey: pryč 13 % znaků, informace na znak 1,95 → 2,08 (čistá výplň by dala ~2,24) → qo/ey nesou část informace, nejsou čistá výplň

## 21:20  Informace na znak napříč jazyky (dotaz RemoteFox)
- RemoteFox: qo/ey nebudou jediná výplň, bude jí víc
- měření: H(další znak | předchozí znak) vč. mezery, 23k slov pro všechny; + podíl znaků, které nesou < 0,5 bitu (skoro jisté z předchozího)
- bity na znak: stará čeština 3,53 | čeština 3,54 | maďarština 3,70 | latina 3,29 | finština 3,24 | baskičtina 3,18 | němčina 3,15 | italština 3,14 | španělština 3,05 | Voynich B 2,12 → po sloučení 1,94
- skoro jisté znaky (< 0,5 bitu): přirozené 0–3 % | Voynich 8 % (q→o 98 %, i→n 86 %)
- odhad: aby Voynich nesl tolik co italština/stará čeština, musí být ~38–45 % znaků bez informace, tj. ~1,6–1,8 glyfu na písmeno
- Voynich slovo 4,50 glyfu → ~2,5–2,8 písmene ≈ jedna slabika (italština 2,31, stará čeština 2,38, latina 2,59 písmene na slabiku) — hrubý odhad

## 21:40  Pokus o zlomení (RemoteFox: „zkus okcitánštinu a tak“)
- očekávání: nezlomím; cíl je poctivý pokus, jehož výsledek něco znamená
- 1) BPE najde vícegyfové kódy (~1,7 glyfu na písmeno)
- 2) solver homofonní substituce (víc kódů → jedno písmeno), skóre = trigramy písmen jazyka X
- 3) KONTROLA NANEČISTO: okcitánština/katalánština zašifrovaná šifrou Voynichova typu → musí se rozluštit, jinak je výsledek na Voynichu bezcenný
- 4) Voynich vs. okcitánština, katalánština, italština, latina, němčina + zamíchaný Voynich
- BLOCKED: ca.wikisource → 429 i na jednotlivé požadavky; oc.wikisource neexistuje (jen vícejazyčný wikisource.org, taky Wikimedia). Alternativa: katalog Gutenbergu + korpusy Leipzig Wortschatz

## 21:55  Určení jazyka přes slabiky (hlavní otázka RemoteFox)
- otázka: má posloupnost slabik některého kandidáta stejný otisk jako posloupnost slov Voynichu, prokazatelně líp než ostatní?
- omezení RemoteFox: šifra musí jít z hlavy (plynulé psaní) → kalibrace jen jednoduchými šiframi
- oprava: papír v Itálii ~1400 běžný (Fabriano od 13. st.); argument „z hlavy“ stojí na plynulosti rukopisu, ne na chybějícím papíru
- kandidáti: latina, italština, okcitánština*, katalánština*, španělština, němčina, stará čeština, čeština (*moderní Wikipedia z Lipska)
- kalibrace: zašifrovaný vzorek (1 kód na slabiku / 2 kódy 65:35) → přiřadit k jednomu z 8 referenčních textů; úspěšnost + náskok vítěze
- Voynich B až potom, proti rozpětí z kalibrace

## 22:05  Výsledek určení jazyka přes slabiky
- kalibrace, 1 kód na slabiku: 8/8 správně, náskok 0,017 (němčina, malý korpus) až 0,207; vidí i příbuznost (okcitánština ↔ katalánština si jsou nejblíž)
- kalibrace, 2 kódy 65:35: 6/8; chyby němčina → španělština, čeština → španělština; náskoky 0,004–0,063
- Voynich B sudé: španělština 0,449 | okcitánština 0,447 | italština 0,442 | čeština 0,434 | katalánština 0,425 | … latina 0,385
- Voynich B liché: španělština 0,455 | okcitánština 0,443 | italština 0,442 | … latina 0,390
- → náskok 0,002 / 0,012 je menší než náskoky, u kterých kalibrace chybovala → NEROZHODNUTELNÉ
- pozor: pořadí ≈ obecné pořadí „blízko všemu“ (španělština je hub, latina je naopak daleko od všeho); po odečtení průměrné podobnosti vyčnívá nejvíc italština (+0,03), čeština a okcitánština (+0,02) — malé, v šumu

## 22:20  Které slabiky jsou které? + dosazování (RemoteFox)
- RemoteFox: nejpodezřelejší je velký znak jako „H“ uprostřed slov → nejspíš gallows k/t (83–87 % uprostřed, volná volba k/t)
- a) kalibrace: jak přesně párování přiřadí slabiky, když jazyk známe (top 50)
- b) Voynich → italština / okcitánština / španělština: které slovo = která slabika (top 20)
- c) „slovo, guláš, slovo“: dosadit a počítat, kolikrát 2 sousední dosazené slabiky dají skutečné slovo jazyka; kontroly: zamíchaný Voynich, čeština „přeložená“ do italštiny
- a) kalibrace (1 kód na slabiku): top 50 správně italština 50/50, okcitánština 45/50, španělština 48/50 → metoda umí přiřadit slabiky, když jazyk sedí
- b) Voynich → slabiky: chedy→di/de/que, qokain→e/a/et, ol→re/ca/en … ≈ jen pořadí četností
- c) sousední dosazené slabiky = skutečné slovo:
  - italština: text 20,9 % | Voynich 4,9 % | zamíchaný Voynich 4,9 % | čeština 9,0 %
  - okcitánština: 15,3 | 6,5 | 6,0 | 5,9
  - španělština: 19,7 | 3,1 | 2,6 | 6,0
  - → Voynich = zamíchaný Voynich; nalezená slova (era, mente, porque, del) jsou náhoda — objevují se stejně i v zamíchaném textu
- → Voynich NENÍ slabika-za-slabiku (1 kód) italštiny, okcitánštiny ani španělštiny; pokud je, musí tam zůstat víc variant/výplně, než jsme sloučili

## 22:35  Vysoký znak („H“ = gallows k/t/p/f)
- ve slovech: hvězdy 54 %, herbář 49 %, balneo (trubky) 50 %, farmacie 43 % → zhruba každé druhé slovo, ne každé
- skoro nikdy dvakrát ve slově: 1 % (latina 'e' 2× v 15 % slov, 't' 7 %; italština 'e' 10 %, 'n' 5 %)
- → chová se jako pozice ve slově (nejvýš jedna na slovo), ne jako obyčejné písmeno; sedí na „slovo = slabika, gallows = jeden typ souhlásky na začátku slabiky“ (hypotéza)

## 22:40  RemoteFox na callu — samostatně 4 nápady
1) které části slova nesou informaci (znak předpovězený ze zbytku slova); kontrola: la/ma-čeština (výplň = 0 bitů), latina
2) „H“ (gallows) jako hranice slabik: rozdělit slova před gallows → určení jazyka + dosazení
3) jazyk A vs. B: stejný systém, jiný pravopis? párování A↔B vs. B↔B
4) přísnější detektor variant (1 znak, bez řetězení), ověřit na šifře RemoteFox, pak Voynich + dosazení
- 1) VÝSLEDEK: kalibrace OK (výplň la/ma 0,00 bitu, obsah 0,70)
  - Voynich: skoro výplň = i 0,03, n 0,20, q 0,30 (tj. „ain/aiin“ a „qo“ jsou kódy, jejichž části se navzájem určují); a 0,37, y 0,42, e 0,63
  - nejvíc nese začátek slova (1,25 bitu) a l 1,62, r 1,91, d 1,11, ch 1,03
  - → „qo“: q je výplň, o ne; „ey“: nese část informace, není čistá výplň
- 2) VÝSLEDEK (předběžný): rozdělení před gallows → 1,49 kousku na slovo; pořadí jazyků v obou půlkách okcitánština > španělština > čeština > katalánština > italština … latina
  - dosazení: okcitánština 14,1 % (skutečný text 15,3 %, zamíchané kousky 8,2 %); italština 9,9 vs. 6,2; španělština 5,9 vs. 2,6
  - POZOR: kontrola míchala kousky → rozbila i dvojice uvnitř slova; férová kontrola = zamíchat celá slova, pak rozdělit; + zkontrolovat pestrost zásahů
- 2) VÝSLEDEK po férové kontrole: FALSIFIED jako důkaz
  - okcitánština: Voynich 14,1 % vs. zamíchaná celá slova 14,2 % → pořadí slov nic nepřidává; zásahy jsou uvnitř slov
  - zásahy málo pestré: nada/una/del = 47 % všech zásahů (skutečný text: top 3 = 15 %) → pár častých slov Voynichu trefilo pár častých okcitánských slov
  - italština 9,9 vs. 9,2; španělština 5,9 vs. 4,5; latina 6,9 vs. 5,1 → nic průkazného
- 3) VÝSLEDEK: A vs. B 0,483 / 0,495 | B vs. B 0,539 | italština vs. španělština 0,460 | stará vs. nová čeština 0,400 | italština půlky 0,557
  - → A a B jsou si blíž než kterékoli dva různé jazyky v testu, o kousek dál než dvě půlky B → jeden systém, dvě podoby (pravopis/téma/písař)
  - párování slov A→B jde jen podle četnosti (dain→chedy, chol→qokain), stejné slovo se stejným jen 1/50 → korespondence nečitelné
  - A: chol, chor, cho, chy, s, dy (koncovky -ol/-or/-y) | B: chedy, qok-…, okain, okedy (-edy/-eey/-ain)
- 4) přísný detektor: plná čeština 5 planých sloučení (ptal→ptala…) | šifra RemoteFox 0 (varianty se liší o 2 znaky, detektor hledá 1 → kontrola nesedí) | Voynich B: jen qokedy→qokeedy a r→s; porovnání půlek 46 → 66 % (podezřelé, nejspíš kolísání)
  - doplňuji: kontrola s náhodným e→ee v češtině + rozpětí kolísání přes 10 náhodných sloučení
- 4) doplněno: kontrola e→ee v češtině: 12 sloučení, polovina správně (see→se, jee→je, oteec→otec…), polovina planá (ptal→ptala) → detektor najde skutečné varianty s ~50% přesností
  - OPRAVA/šum: sloučení JAKÝCHKOLI dvou slov podobné četnosti posune porovnání půlek Voynichu B ze 46 % na 54–68 % → toto měřítko je u Voynichu nestabilní (±10–20 b.)
  - → neobstojí: „sloučení variant přiblížilo Voynich češtině (46 vs. 52 %)“ i „qokedy→qokeedy zvedlo na 66 %“; obstojí závěry s kontrolami daleko od sebe (dosazování, entropie, pozice, mince)
  - qokedy→qokeedy je přesto jediná silná dvojice, kterou detektor na Voynichu našel → e/ee v tomto slově spíš varianta (náznak)

## 22:55  SHRNUTÍ bloku
- výplň: skoro nulovou informaci nesou i (v ain/aiin), n, q; „ey“ ne
- „H“ = gallows: nejvýš jeden na slovo; rozdělení před ním → nic průkazného (zásahy uvnitř slov, stejně jako u zamíchaných slov)
- A vs. B: jeden systém, dvě podoby; korespondence slov nečitelné
- přísný detektor variant: ~50% přesnost; ve Voynichu našel qokedy↔qokeedy

## 23:10  Zapsáno na Desktop
- ~/Desktop/voynich/: README.md (co jsme zkoušeli), constraints.md (ano/ne, „nemůže být X protože Y“), log.md, scripts/, data/, images/

## 23:12  Generativní test hypotéz (RemoteFox)
- RemoteFox: vymýšlet šifry proveditelné z hlavy ve středověku (naučitelné 5+ lidem, těžké na lámání) + obecné primitivní transformace (slitý text, rotace, obrácení, prohození dvojic, prokládání) → zašifrovat známý text → porovnat otisk s Voynichem
- otisk (nezávislý na jménech znaků): bity/znak, délka slova + rozptyl, pevnost pozic, začátek−konec, „nejvýš 1× ve slově“, skoro jisté znaky, poměr typů/tokenů, hapaxy, opakování slova, vazba přes mezeru, souvislost sousedních slov
- výhrada: slabikové písmo s variantami navrhuji podle naměřených rysů → spravedlivě ho soudí jen rysy, podle kterých nebylo stavěné
- VÝSLEDEK 1. kola (Voynich B: bity 1,89 | délka 4,38 ± 1,54 | pevnost 0,80 | začátek−konec 0,83 | typ/token 0,19 | hapaxy 0,66 | vazba přes mezeru 0,24 | sousedé 177):
  - primitivní transformace (obrácení, rotace, prohození, prokládání) jen zvednou bity a rozbijí pozice → nevysvětlí nic; slitý + znovu rozdělený text daleko
  - žádná hypotéza nesedí; každá selže jinde; nejbližší slabikové písmo / Naibbe jen o kus blíž než prostý text (0,25–0,28 vs. 0,30–0,33)
  - OPRAVA: hapaxy 0,66 ≈ italská SLOVA 0,67, slabiky 0,33 → voynichovské slovo NENÍ slabika; spíš slovo zapsané úsporně (~½ informace na slovo)
- 2. kolo: H13 zápis bez samohlásek (hebrejský způsob; judeo-provensálština/judeo-italština), H14 + koncové tvary písmen, H15 středověké zkracování slov
- VÝSLEDEK 2. kola: nejblíž H14 bez samohlásek + koncové tvary (italština 0,213, latina 0,220) a H16 (+ polovina písmen 2 glyfy, 0,208); prostý text ~0,30
  - H14 sedí na tvar (pevnost 0,83/0,80, začátek−konec 0,80/0,83, once 1,00/0,99, hapaxy 0,64/0,66), nesedí bity (3,03 vs. 1,89)
  - nic nereprodukuje: úzký rozptyl délky slov (1,54), slabší souvislost sousedů (177 vs. ~360), vazbu přes mezeru (0,24)
  - stopa: judeo-provensálština / judeo-italština v hebrejském písmu (ověřit na skutečných textech)
- zapsáno: ~/Desktop/voynich/hypotheses.md, forward_results.txt; README a constraints.md aktualizovány

## 23:40  Čísla na zodiaku? (RemoteFox: čísla slovy, „jeden“)
- test: kdyby popisky u ~30 postaviček byly dny 1–30, stejná sada ~30 slov by se opakovala na každé z 12 stránek
- výsledek: 294 popisků, 221 různých; na 2+ stránkách jen 15 % (s variantou o 1 znak 65 %)
  - kontrola (stejný počet slov z kruhového textu týchž stránek): 22 % / 70 % → popisky se opakují MÉNĚ než náhodná slova
  - → čísla dní psaná stejně: FALSIFIED
- 53 % popisků začíná ok- (orig. ok-/ot-) → společná předpona + proměnlivý zbytek, spíš jména (hvězd?) s „třídním“ znakem

## 23:48  Recepty: formule a čísla na začátku odstavců? (RemoteFox)
- sekce hvězdiček (~300 krátkých odstavců); recept = „vezmi…“ + množství → na pozicích 1–4 by se měla opakovat malá sada slov
- kontroly: začátky ostatních řádků (efekt řádku, ne odstavce); herbář (jiný žánr); slova nadprůměrně častá na pozici vs. zbytek textu
- predikce: začátky pestré, žádné „vezmi“, čísla na 2.–3. pozici neuvidíme (nejisté)
- VÝSLEDEK recepty (292 odstavců): 1. slovo 77 % různých, top 5 = 10 % → žádné opakované „vezmi“; na 2.–3. pozici žádná malá sada čísel → predikce CONFIRMED
  - ALE: 1. slovo odstavce začíná zdobným p/f v 59 % (herbář 43 %), ostatní řádky 1 % → p/f = značka začátku odstavce (jako iniciála / ℞)

## 23:58  Kruh f57v (RemoteFox)
- řádek 3 = 4× stejná řada 17 samostatných znaků: o l d r v x k m f @169 v t r @170 @171 y c @172 (ve 3. a 4. kopii p místo f → sedí na p/f = varianta)
- obrázek: 4 kruhy textu, uprostřed růžice a 4 hlavy (jedna s tělem) s popisky → 4 opakování ≈ 4 čtvrtiny / 4 postavy
- vzácné znaky řady: v 12× — všech 12 na f57v; @169–@172 po 5–6×, skoro všechny na f57v; x 12× (7 na f57v) → řada používá znaky, které jinde v textu nejsou → zvláštní značení (klíč / abeceda / číslování), ne běžný text

## 00:05  (3) Mezery u „…y qo…“ (RemoteFox: nejdřív 3, pak 1 automaticky)
- a) q uvnitř slova (slepené): co stojí před ním? skoro vždy y → „y qo“ se občas psalo jako jeden kus
- b) pravidlo vs. častá spojení: vazba -y → qo- jen u vzácných slov
- c) po spojení y|qo: klesne vazba přes mezeru na úroveň přirozeného jazyka (0,10)?
- VÝSLEDEK (3):
  - a) q uvnitř slova (23×): před ním y 11× (48 %; y je jinak 11 % znaků) a o 11× → „y qo“ se občas psalo slepeně
  - b) vazba -y → qo-: všechna slova 31 vs. 7 % (4,3×); vzácná slova 15 vs. 7 % (2,1×); hapaxy 14 vs. 7 % (2,1×) → z části PRAVIDLO na úrovni znaků (platí i u slov, která se vyskytnou jednou), z části častá spojení
  - c) spojení všech y|qo: vazba přes mezeru 0,24 → 0,20 (přirozený jazyk 0,10) → y|qo není celá vazba; rozptyl délky slov 1,54 → 3,27 (víc než přirozený 2,75), souvislost sousedů 177 → 93 → text po spojení NENÍ přirozenější
  - → „mezera na špatném místě“: FALSIFIED jako plošné vysvětlení; spíš pravidlo mezi dvěma slovy (začátek slova závisí na konci předchozího)

## 00:12  (1) Skutečné písmo: hebrejština (koncové tvary) a arabština (tvary podle pozice)
- VÝSLEDEK (1) skutečné písmo (Leipzig, moderní Wikipedia):
  - hebrejština s koncovými tvary: pevnost 0,66 (Voynich 0,80), začátek−konec −0,03 (+0,83), typ/token 0,59 (0,19) → pořadí #28, hůř než prostá italština
  - arabština s pozičními tvary: pevnost 0,85 ✓, vazba přes mezeru 0,22 ✓ (0,24), sousedé 150 ✓ (177), ale začátek−konec −1,08 ✗ (člen al-, předpony) → #19
  - OPRAVA: dobrá shoda H14 byla zčásti artefakt — simulace dala koncový tvar KAŽDÉMU písmenu, skutečná hebrejština jen 5
  - problém: skutečné písmo = zároveň skutečný jazyk; hypotéza je románský jazyk v tom písmu → dotáhnout: aljamiado (španělština v arabském písmu) a judeo-románština (hebrejské písmo, 5 koncových tvarů, samohlásky přes pomocná písmena)
- VÝSLEDEK dotažení (románský jazyk v cizím písmu):
  - arabské písmo s pozičními tvary (aljamiado styl): pevnost italština 0,79 / španělština 0,78 / okcitánština 0,81 ✓ (Voynich 0,80); italština navíc začátek−konec 0,77 ✓, hapaxy 0,65 ✓ → celkově #2 (0,213)
  - hebrejské písmo s 5 koncovými tvary (judeo-románština): pevnost 0,64–0,71 ✗ → hebrejská stopa SLÁBNE
  - co nevysvětlí žádné písmo samo: nízké bity (1,89 vs. 2,66–3,16), úzký rozptyl délky slov, slabší souvislost sousedů, silnější vazba přes mezeru → potřeba další vrstvy (rozvláčnost/výplň, varianty, pravidlo návaznosti)

## 00:25  Které znaky jsou tvary téhož písmene? (RemoteFox)
- dvojice = znaky, které si nekonkurují o pozici (jen začátek vs. jen prostředek, jen prostředek vs. jen konec) a jinak se chovají stejně
  - začátek↔prostředek: porovnat, co následuje; prostředek↔konec: porovnat, co předchází; uznat jen vzájemně nejlepší shodu nad 95 % náhodných dvojic
- kalibrace: skutečná arabština + italština arabským písmem (známé odpovědi); negativní kontrola: prostá italština
- pak Voynich B (sloučené varianty)
- VÝSLEDEK 1. verze: kalibrace slabá — arabština začátek↔prostředek 1 z 11 (správně), prostředek↔konec 1 ze 4 nalezených správně (možných 16); prostá italština 0 falešných ✓; Voynich jen i~m (triviální: oba stojí za a)
- 2. verze: kontext = 2 sousední znaky; měřit i „správný partner mezi 3 nejlepšími“
- VÝSLEDEK 2. verze (kontext 2 znaky):
  - italština arabským písmem: prostředek↔konec — správný partner 1. u 5 z 8 písmen, mezi 3 nejlepšími u 7 z 8 (náhoda ~1) → metoda funguje, když je pod tím románský jazyk v pozičním písmu
  - skutečná arabština: 7 z 26 první, 10 z 26 mezi 3 (náhoda ~0,8)
  - Voynich: skoro každý znak uprostřed má jako nejlepší „koncový tvar“ totéž y (p, e, o, d, a, ckh → y); q nemá žádného jasného dvojníka uprostřed
  - → koncovky Voynichu se nechovají jako koncové tvary JEDNOTLIVÝCH písmen, ale jako malá uzavřená sada zakončení / značek (y, r, m, n) na čemkoli; q = předpona/značka, ne počáteční tvar písmene
  - → shoda pevnosti pozic s arabským typem písma neznamená stejný mechanismus

## 01:00  Předávka
- ~/Desktop/voynich/HANDOFF.md: stav, jak s RemoteFox pracovat, mapa skriptů, TODO (9 bodů), pasti
- globální paměť: voynich-project → odkaz na HANDOFF.md

## 30. 9. (nové vlákno)  Zakončení: gramatika, razítko, nebo setrvačnost? — `endings.py`
- projekt přesunut do ~/Syncthing/c0d3z/ai/voynich, závislosti přes uv (pyproject.toml)
- OPRAVA plánu z handoffu: la/ma NENÍ negativní kontrola — výplň vkládá slabiky, italské koncovky (a shoda) zůstanou (la/ma 1,31 ≈ italština 1,36)
- místo ní umělé kontroly nad italštinou: razítko (zakončení losované nezávisle) a setrvačnost (50 % zopakuje předchozí)
- měřeno: dvojice slov ve vzdálenosti d na stránce, různé jádro; podíl se stejným zakončením / totéž po zamíchání slov na stránce (20×)
- VÝSLEDEK (k = 1, nejvíc dvojic, nejmenší šum), d = 1 / 2 / 3 / 5 / 10:
  - razítko 1,00 / 1,00 / 1,01 / 1,00 / 1,01 (plochá ✓); setrvačnost 3,26 / 2,20 / 1,63 / 1,16 / 0,97 (kopec ✓)
  - latina 1,23 / 1,01 … (ostrý špic jen u sousedů); italština 1,36 / 1,20 / 1,09 / 1,05 / 1,02; čeština 1,35 / 1,22 / 1,11 / 1,04 / 1,02
  - Voynich A 1,10 / 1,08 / 1,07 / 1,04 / 1,03; Voynich B 1,04 / 1,05 / 1,02 / 1,02 / 1,03
  - → Voynich: žádný gramatický špic (B 4 % vs. jazyky 23–36 %), ale ani čisté razítko; slabá dlouhá závislost
  - podezření: d = 10 u B (k = 2, 3) vyšší než d = 5 → nejspíš pozice v řádku (řádek ~10 slov, konec řádku má svá zakončení) — neověřeno
- kontrola konce řádku: bez prvního/posledního slova řádku A 1,07 / B 1,03, míchání jen uvnitř řádku A 1,06 / B 1,03 → NENÍ to rozložení řádku; zbytek = slabá místní shoda (~10× slabší než umělá setrvačnost 0,5), sedí na „ruka se rozjede“ jako u k/t

## Zakončení napříč jazyky a písmy — `ending_languages.py`
- k = 1, d = 1: katalánština 1,71, okcitánština 1,65, čeština 1,45, italština 1,36, arabština 1,34, hebrejština 1,31, španělština 1,28, latina 1,23, němčina 1,17, baskičtina 1,15, stará čeština 1,14, maďarština 1,11, finština 1,08; italština bez samohlásek (H13/H14) 1,15–1,16, zkracování (H15) 1,35
- Voynich A 1,10, **Voynich B 1,03 = nejnižší ze všech 13 jazyků i 8 simulovaných písem**
- zápis bez samohlásek posune italštinu k Voynichu (1,36 → 1,16), ale ne až k B
- k = 2 zašpiněné syntaxí (maďarština d = 2 2,01, italština d = 2 1,33 — opakované funkční vazby), čtu k = 1

## Odkud zakončení bere informaci — `ending_source.py` (SLEPÁ ULIČKA)
- tipovačka (učí se na sudých stránkách, hádá na lichých): zakončení z jádra / z předchozího zakončení / z prvního znaku dalšího slova
- kontrola „slovník“ (každé slovo pevné náhodné zakončení) 0,54 leží mezi přirozenými jazyky (0,34–0,67) → „jádro předpoví zakončení“ nic nerozliší (většina kmenů má jedno převažující zakončení)
- jediné, v čem Voynich vyčnívá: další slovo 0,05–0,08 (nejvíc ze všech) = známé -y → qo-

## Je řádek samostatný celek? (LAAFU) — `lines.py`
- dvojice uvnitř řádku vs. přes konec řádku uvnitř odstavce (<%> začátek, <$> konec); vazby v mbit nad náhodně přespárovanými dvojicemi
- pravidlo -y → qo-: uvnitř řádku A 2,13× / B 4,28×; přes konec řádku A 0,93× / B 1,21× → pravidlo přes konec řádku NEPLATÍ
- vazba znak→znak (mbit, uvnitř / přes konec): A 138 / 4, B 247 / 5; italština zalomená 67 / 44, seznam (řádky z náhodných míst) 82 / −11, věta na řádek 74 / 21, úsek věty (mezi čárkami) na řádek 76 / 2
- vazba slov (top 50): A 63 / −21, B 147 / 12; zalomená 239 / 78, seznam 260 / −14, věta 276 / 34, úsek 256 / 20
- kontroly: uvnitř řádku zmenšené na stejný počet dvojic — B znaky 245 ± 20, slova 90 ± 14 (A 129 ± 16 / 46 ± 16) → není to velikostí vzorku; kraje řádku nejsou chudší (konec řádku 2,50 bitu vs. uvnitř 2,26) → není to stropem
- → **řádek Voynichu není zalomená próza**; konec řádku padá na hranici celku (nejméně úsek věty) nebo jsou řádky samostatné položky
- rým (poslední slova řádků ob 1 a 2): Dalimil 3,52 / 6,33 (k = 1 / 2); Voynich A 1,13 / 1,21, B 1,06 / 1,18 ≈ italská próza po úsecích (1,12 / 1,59) → rýmovaný verš s viditelnými koncovkami NE (výhrada: pokud zakončení nekódují skutečné koncovky, rým by nebyl vidět)

## Jak se řádek vejde do šířky? — `line_shape.py` (sekce receptů, bez posledních řádků odstavců, 817 řádků)
- délka řádku v glyfech: Voynich 61,2 ± 6,4 (cv 0,10); italština sázená do stejné šířky 58,1 ± 2,6 (0,04); úsek věty na řádek 39,3 ± 23,9 (0,61) → řádky VYPLŇUJÍ šířku, délka není daná obsahem
- délka slova podle pozice: Voynich první 5,10 / druhé 4,52 / uprostřed 4,64 / poslední 4,38; sazba 6,05 / 4,74 / 4,70 / 4,57 (dlouhé slovo, které se nevešlo, přeteče na další řádek — typický otisk zalamování!)
- zakončení posledního slova řádku: `-m` 28 % (jinde mimo top 4); `-y` 35 % vs. 42 % uprostřed
- → rozpor s lines.py: řádek vyplňuje šířku jako zalamovaný text, ale vazby přes konec řádku jsou pryč; dvě čtení: (1) obsah řádku samostatný + dorovnání (`-m` jako výplň/stlačení), (2) souvislý text, zápis se na začátku řádku resetuje
- vazba slov ob jedno přes konec řádku (poslední → druhé slovo dalšího řádku), rozhodla by mezi (1) a (2): Voynich B 25 / 36 vs. uvnitř 26 ± 13; A 9 / 12 vs. 20 ± 18; kontroly nesourodé → NEROZHODNUTO (signál ob jedno je moc slabý na ~2000 dvojic)

## Značka na začátku řádku — `line_start.py` + ad-hoc
- první slova řádků (bez 1. řádku odstavce) proti slovníku ze středu řádků: známá jak jsou A 75 % / B 79 % (kontrola 82 / 89 %), po odříznutí 1. znaku 89 / 88 % (kontrola 80 / 73 %) → začátek řádku NESE PŘIDANÝ ZNAK
- nadměrně na začátku řádku: y (A 3,5×, B 4,3×), s (2,2× / 7,0×), d (B 2,6×), p (B 3,3×); u y-slov známá 53–64 % → po odříznutí 90 %
- po odříznutí se vazba přes konec řádku NEVRÁTÍ (B -y → qo- 1,21× → 1,21×, znaky 6 → 0 mbit) → reset zápisu jen v 1. glyfu to nevysvětlí
- značené začátky (y/s/d/p + slovo) nezačínají po odříznutí na qo nikdy (0–0,6 %); neznačené začátky mají qo- v 25–35 % BEZ OHLEDU na konec předchozího řádku (uvnitř řádku 31 % jen po -y, jinak 7 %) → začátek řádku se chová jako „po -y“; přidaný znak a qo- se vylučují
- hypotéza „y-/s-/d- na začátku řádku = jiné qo-“: FALSIFIED — qo+X existuje u 59–74 % (kontrola 60–72 %), žádné obohacení; zato samo X je běžné slovo v 88–96 % (kontrola 72–78 %) → značka = předsazený glyf před celé obyčejné slovo

