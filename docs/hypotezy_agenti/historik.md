# Historian: by what procedure the text could have come into being (2 Oct 2026)

I read only `PROPERTIES.md`, `docs/FACTS.md` (sections L, P, rows E12–E17, F16–F20, G9–G11) and the beginning of `gramatika/recepty_ruka3.md`. I counted nothing. The historical data and years are from memory, I did not verify them on the web; this holds for every source. The tables in the examples are invented so that the procedure can be seen, not an estimate of the real table.

The example sentence: *Recipe radicem ireos et coque in aqua pluviali donec tertia pars consumatur.*

## 0. What follows from constraints 3 and 4 before anything is proposed

A continuous text has a binding between neighbouring units, whether the unit is a letter, a syllable or a word (measured: letters at least 0.22 bits, words at least 0.020). Every procedure that converts a unit of the text into a word of the manuscript always the same way carries this binding over. Voynich has 0.005. Four paths remain and no fifth:

1. **A key that changes and is not periodic over words** (it changes per line, per paragraph, or runs according to a text known by heart).
2. **The message is sparse:** most words are filler, only marked words carry the text (more than the tested 50% of nulls).
3. **The source itself has no order:** an enumeration of items whose order is not determined by the form of the word.
4. **The word of the manuscript is not a unit:** the unit is a string of signs and the gaps are placed freely. Then strings of signs repeat, but not series of "words". That is exactly what F18 says.

The proposals below are ordered by how well they provide one of those paths by a procedure that was really done in the 14th–15th century. Line phenomena (constraint 6) I take as a common scribal layer and I explain them separately in section A0.

## A0. The scribal layer, common to all proposals

These habits are attested and have nothing to do with a cipher:

- **The first line in ornamental script.** Documents of the papal and imperial chancery write the first line in extended script (litterae elongatae), the same letters in it have a different, tall form. `p`/`f` concentrated [in the first line of a paragraph](../archiv/EXPERIMENTY_do_2026-10-29.md#znaci-zdobne-p-f-zacatek-odstavce) and inside words look like an ornamental form of `k`/`t` for the first line, not like different letters. Test: in the first line of a paragraph replace `p→k`, `f→t` and measure whether the distribution of cores and endings of the first line merges with the other lines.
- **Abbreviation at the right edge.** Scribes abbreviate more at the end of a line (suspension with a tilde instead of `-m`, `-rum`). `-m`/`-g` [at the end of a line](../archiv/EXPERIMENTY_do_2026-10-29.md#am-a-g-na-konci-radku) corresponds to this. Against: it also stands at the end of short lines (recipes, class M), so it marks the end of a section, not a lack of space.
- **A mark at the start of a line.** In verse manuscripts and in lists the first letter of a line stands in a separate column. That is background, not an interpretation; an interpretation is offered by proposal 1.

## A. Procedures, ordered

### 1. A disc with a pointer that changes by lines

**What it grows from.** Lull's rotating circles (Ars brevis 1308, the fourth figure: three concentric circles with the letters BCDEFGHIK, read in triples). Giovanni Fontana, Padua and Venice, about 1420–1440: the encrypted *Bellicorum instrumentorum liber* and *Secretum de thesauro experimentorum ymaginationis hominum* with rotating discs and cylinders for composing signs; that is the same time and the same region as the parchment. Alberti, *De componendis cifris* (about 1466–67): a disc whose setting changes after several words and the new setting is **written into the ciphertext as one letter**. Alberti is 30–60 years younger than the parchment; the proposal claims that the same idea was in Padua already earlier in hand, not that someone described it.
Abbreviating a word to its beginning and end is older and common: the legal *notae iuris* and suspensions (Cappelli, *Lexicon abbreviaturarum*).

**Procedure.**
1. The scribe has one table of three columns (it can be carried in the head): the first consonant of a word → a class of core; the first vowel → the e-series; the last letter → a class of ending with three forms.
2. At the start of a line he chooses a setting, different from the line above, and writes it with one letter before the first word (`y d s o t` …). The setting shifts the column of cores by a given number of places.
3. Every word of the original he writes with one word: the shifted core, the e-series, one of the three forms of the ending. Of the three forms he takes the one that is [favoured on this sheet](../../PROPERTIES.md#page-sheet-forms-a-and-b) and that binds well to the beginning of the next word.
4. Words of two letters he writes only with an ending.
5. The beginning `o-`/`qo-` he adds according to the last sign of the previous word (after `-y` preferably `qo-`).

**The table (invented).**
Classes of cores in the order on the disc: ∅, K (`k`/`t`), CH (`ch`/`sh`), KCH, LK, LCH, D. The choice of `k`/`t` and `ch`/`sh` carries nothing.
First consonant: c q g → K; p b f v → CH; t d → KCH; r l → LK; s x → LCH; m n → D; vowel a h → ∅.
First vowel: a → nothing; e → `e`; i → `ee`; o → `eo`; u → `o`.
Last letter: vowel → {`y`, `dy`, `al`}; m n → {`aiin`, `ain`, `am`}; s x → {`s`, `r`, `ar`}; t r l c d → {`ol`, `or`, `l`}.
Setting: `y` = shift 0, `d` = shift 1, `s` = shift 2.

**Example.** Line 1, setting `d` (shift by 1: ∅→K, K→CH, CH→KCH, KCH→LK, LK→LCH, LCH→D, D→∅):

| word | class, vowel, ending | after the shift | result |
|---|---|---|---|
| Recipe | LK, e, vowel | LCH + e + dy | `d·lchedy` (with the letter of the setting) |
| radicem | LK, a, m | LCH + ain | `lshain` |
| ireos | ∅, ee, s | K + ee + s | `okees` |
| et | only an ending | ol | `ol` |
| coque | K, eo, vowel | CH + eo + dy | `cheody` |
| in | only an ending | aiin | `aiin` |

Line 2, setting `s` (shift by 2: ∅→CH, K→KCH, CH→LK, KCH→LCH, LK→D, LCH→∅, D→K):

| word | class, vowel, ending | after the shift | result |
|---|---|---|---|
| aqua | ∅, a, vowel | CH + al | `s·chal` |
| pluviali | CH, o, vowel | LK + o + dy | `lkody` |
| donec | KCH, eo, c | LCH + eo + l | `lcheol` |
| tertia | KCH, e, vowel | LCH + e + dy | `olchedy` |
| pars | CH, a, s | LK + ar | `lkar` |
| consumatur | K, eo, r | KCH + eo + l | `qokcheol` |

The whole: `dlchedy lshain okees ol cheody aiin` / `schal lkody lcheol olchedy lkar qokcheol`.

**What it explains.** 1 and 2 (a word is a series of compartments from a table; full tables, no irregular word). 6: [an extra letter before the first word of a line](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) is a record of the setting; it avoids a letter on top of itself, because the rule is "on a new line a different setting"; "everything resets at the end of a line". The binding "the extra letter is chosen according to the following word" (E14) is read here the other way round: the following word is given by the setting. 5: the ending is chosen by the scribe from three forms according to the favour on the sheet, therefore it is governed not by the neighbour but by the sheet. 7 and 8 partly (short words are endings; [labels](../archiv/SIFRA_2026-10-13.md#popisky) are ordinary words).
**How it satisfies 3 and 4.** The same word of the original comes out differently in every setting and the same form means different words in different settings, so the binding measured over the whole text is diluted. With seven settings a setting shares a seventh of the pairs of lines; [repeated quadruples of words](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovane-rady-tri-az-sesti-slov) would fall to roughly a seventh of the usual value (median of texts 87 → about 12 per 1,000), the free form of the ending lowers them further. Voynich has 0–5.6, the five percent boundary of texts is 13.8. In order of magnitude it comes out, narrowly.
**What it breaks.** Inside one line the conversion is fixed, so the binding of neighbouring words inside lines of the same setting must be as in a language. If it is not there, the proposal is dead. Clusters of frequent words (5, property 17) are explained by nothing other than content. E14 says that the extra letter can be determined from the first sign of the base from 0.63–0.80 bits; that fits only if the first word of a line is itself strongly determined by the setting, which is strange.
**Reading.** The reader reads the letter of the setting, shifts back and gets the skeleton of the word: the class of the first consonant, the first vowel, the class of the last letter. That is the reading of a strong abbreviation; it works for someone who knows the genre (recipe, herbal) and is ambiguous for anyone else. `lk-e-vowel` is `recipe`, but also `lege`, `rege`, `leni`.
**Deciding test.** Divide the lines [by the first glyph of the line](../archiv/EXPERIMENTY_do_2026-10-29.md#nesou-radky-se-stejnym-prvnim-pismenem-jina-slova) (classes `y`, `d`, `s`, `o`, `t`, `q`, `sh`, others). Omit the first word of the line. (a) Count the [gain from the previous word](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) separately in each class, with a check by shuffling the order of words inside a line; confirmation: in the classes the gain ≥ 0.020, refutation: it stays around 0.005. (b) Measure the mutual information between the class of the line and the cores of words at the 3rd and further place of the line, against shuffling the assignment of classes to lines within a page; confirmation: clearly above zero. (c) Count repeated quadruples of words only between lines of the same class and only between lines of different classes; confirmation: the first number several times larger.

### 2. A sparse message in filler

**What it grows from.** Nulls ("nihil importantes") are in Italian ciphers from the beginning of the 15th century: the Mantuan cipher of 1401 with homophones for vowels, the Venetian keys from the time of Doge Michele Steno (1411), the Tranchedino collection (Vienna, Cod. 2398, about 1450–1496); an overview in Meister, *Die Anfänge der modernen diplomatischen Geheimschrift* (1902). The manuals advise strewing nulls densely. The filler itself is what `gen_d` can already do: words from compartments with a favour by sheet.

**Procedure.**
1. The scribe writes filler: he composes words from compartments as they come to his hand, with the favour of endings of that day (the sheet).
2. When he has to write a letter of the message, he writes a word of a special form, which does not occur in the filler itself. A candidate: a word with a bench (`ckh`/`cth`), in the recipes almost uninflected and standing inside a line.
3. The letter is determined by the structure of that word: the beginning {`ch`, `sh`, nothing} × `e` yes/no × bench {`ckh`, `cth`} × end {`y`, `ey`} = 24 forms for 23 letters.

**The table (invented).** The order of letters a b c d e f g h i k l m n o p q r s t u x y z = 0–22. Number = 8 × beginning (0 `ch`, 1 `sh`, 2 nothing) + 4 × `e` + 2 × bench (0 `ckh`, 1 `cth`) + end (0 `y`, 1 `ey`).

**Example.** From the sentence only the first word, the rest the same:

| letter | number | decomposition | word |
|---|---|---|---|
| R | 16 | nothing, without e, ckh, y | `ckhy` |
| E | 4 | ch, e, ckh, y | `checkhy` |
| C | 2 | ch, without e, cth, y | `chcthy` |
| I | 8 | sh, without e, ckh, y | `shckhy` |
| P | 14 | sh, e, cth, y | `shecthy` |
| E | 4 | ch, e, ckh, y | `checkhy` |

In a line: `qokeedy chedy ckhy okain shedy qokal checkhy otedy …` For twelve words of the sentence (64 letters) several hundred words of the manuscript would fall.

**What it explains.** 1–8 everything that a generator without content explains, because nine tenths of the text is a generator. 3 and 4: the filler has no order; the carrier words are sparse and their binding is not seen by a measurement over all words. 8: labels are filler.
**What it breaks.** Here I use `ch`/`sh` and `ckh`/`cth` as carriers, although elsewhere they are free variants; the claim is that they are free only in the filler. The message is short: at 4% carrier words about 1,500 letters for the whole manuscript (I do not know the share of words with a bench, it has to be measured). An expensive manuscript for half a page of text is a weak motive; the reading "the manuscript is a wrapper" is stronger.
**Reading.** Unambiguous and fast for someone who knows which words count. Nobody else will find them.
**Deciding test.** For every mark that singles out 2–15% of words (the bench `ckh`/`cth`; words with `p`/`f` outside the first line of a paragraph; the word right after a line-final `-m`; the first word of a paragraph without a gallows; words with `eee`; words in `-g`), select the stream of marked words in reading order. Measure (a) the gain from the previous marked word against a shuffled stream, (b) the agreement of the shape of frequencies with the frequencies of letters of Latin and Italian after sorting (a test for the shape of a distribution, 20–24 classes), (c) the index of coincidence of pairs. Confirmation: some stream has a gain in the band of letters (≥ 0.2 bits) and 20–24 forms with a distribution like an alphabet. Refutation: all streams are like the shuffled ones.

### 3. A mnemonic record of an enumeration that the scribe knows

**What it grows from.** Cisiojanus (13th–15th century, also Czech): a calendar written in syllables, every syllable is a day, the "words" are fragments of names of saints and the order of words does not give a sentence. *Barbara, Celarent* (Petrus Hispanus, Summulae logicales, about 1240): artificial words where every place in a word carries a different thing (the vowels the kind of judgement, the first consonant the target of conversion, `s p m c` the operation). That is an attested medieval word of independent compartments that cannot be read without knowing what it summarizes. The Guidonian names of tones (`G sol re ut`) are the same.

**Procedure.** The same table as in proposal 1, without the disc. The scribe does not write a sentence, but items (names of herbs, stars, days, diseases, ingredients), each with one word: the first consonant → core, the first vowel → e-series, the last letter → class of ending, the form of the ending freely according to the sheet and the next word.

**Example** (the table from proposal 1, without a shift):

| word | decomposition | result |
|---|---|---|
| Recipe | LK, e, vowel | `olkedy` |
| radicem | LK, a, m | `lkaiin` |
| ireos | ∅, ee, s | `oees` |
| et | only an ending | `ol` |
| coque | K, eo, vowel | `qokeody` |
| in | only an ending | `aiin` |
| aqua | ∅, a, vowel | `al` |
| pluviali | CH, o, vowel | `shody` |
| donec | KCH, eo, c | `kcheol` |
| tertia | KCH, e, vowel | `otchedy` |
| pars | CH, a, s | `char` |
| consumatur | K, eo, r | `qokeol` |

**What it explains.** 1, 2, 5, 7, 8. It is `head_ciphers.py` ("the first two + the last" with a free ending), which has measured 16 of 21.
**How it satisfies 3 and 4.** Only when the source is not a sentence. Over a continuous text it gives a word gain of 0.11–0.78, that is measured, and the proposal thereby ends for sentences. Over an enumeration without order it gives 0.000.
**What it breaks.** The share of single-use words (0.34 against 0.66), coverage by the ten most frequent words, ABA, clusters of frequent words. The line phenomena it leaves to the scribal layer.
**Reading.** It cannot be read backwards. It is an aid for someone who knows the enumeration, just like Cisiojanus.
**Deciding test.** Take real medieval enumerations with an order unrelated to the form of the word (a list of ingredients inside the recipes of an antidotary without "ana" and measures; Cisiojanus; names of stars by constellation; lists of degrees from section B), write them down by this procedure and run the [sieve](../archiv/EXPERIMENTY_do_2026-10-29.md#sito-faktu). Confirmation: some real enumeration passes ≥ 18 of 21 without shuffling. Refutation: every real enumeration has a word gain > 0.02 and zero is given only by an artificial shuffling. Then such a source did not exist.

### 4. A running key from a prayer

**What it grows from.** The disc as in proposal 1; the key is not a letter at the start of a line, but a text that the scribe knows by heart (Pater noster, Credo, a psalm). It is described only in Bellaso (1553) and then in Vigenère; for the year 1420 there is no evidence. I mention it because it is the only manual procedure that cancels the binding of neighbours entirely.

**Procedure.**
1. The unit is a letter of the original. The scribe has a table of 23 cores, numbered.
2. To the number of the letter he adds the number of a letter of the prayer (on the disc: he turns the inner circle to the letter of the prayer and reads).
3. The resulting core he writes as a word: the beginning by the seam, the ending by the favour of the sheet.
4. At the start of a paragraph or page he begins the prayer again.

**The table (invented).** The letters a–z = 0–22 as in proposal 2. The cores: 0 ∅, 1 `k`, 2 `ch`, 3 `kch`, 4 `ke`, 5 `kee`, 6 `che`, 7 `chee`, 8 `ked`, 9 `keed`, 10 `ched`, 11 `cheed`, 12 `d`, 13 `kche`, 14 `kched`, 15 `chd`, 16 `kd`, 17 `kchd`, 18 `cho`, 19 `ko`, 20 `o`, 21 `ckhe`, 22 `chckh`.

**Example.** RECIPE with the key PATERN:

| letter + key | sum mod 23 | core | word |
|---|---|---|---|
| R 16 + P 14 | 7 | `chee` | `cheey` |
| E 4 + A 0 | 4 | `ke` | `qokey` |
| C 2 + T 18 | 20 | `o` | `or` |
| I 8 + E 4 | 12 | `d` | `daiin` |
| P 14 + R 16 | 7 | `chee` | `sheey` |
| E 4 + N 12 | 16 | `kd` | `okdy` |

The whole sentence would give 64 words.

**What it explains.** 1, 2, 3, 4 (the sum of two texts has almost no binding of neighbours and nothing repeats), 5 partly (the ending by the sheet), 7.
**What it breaks.** Evidence for that time is missing. Speed: an addition for every letter. The whole manuscript would carry only about 38 thousand letters, six thousand words. Clusters of frequent words and repetition of a word every other one (2.6×) do not arise from the key. The rich vocabulary of cores (2,219) does not fit into a table of 23 cores; the rest would have to be scribal noise.
**Reading.** Unambiguous when the reader knows the prayer and knows where it starts again.
**Deciding test.** (a) The agreement of cores of words L places apart for L = 41–600, separately counting from the start of a paragraph and from the start of a page; confirmation: a sharp peak at one length and its multiples. (b) The mutual information between the core and the ordinal number of the word from the start of the paragraph (1–60), against shuffling paragraphs; confirmation: above zero even after omitting the first line. Refutation: both flat.

### 5. A record of properties instead of sentences (Lull, degrees of medicines)

**What it grows from.** Lull, *Liber principiorum medicinae* (about 1274–78) and *Ars compendiosa medicinae*: medicines and their degrees are written with letters (A heat, B dryness, C moisture, D cold and compound chambers). *Tacuinum sanitatis* (Ibn Butlān, in Latin 13th century): every thing is a row of a table with nature, degree, benefit, harm. *Circa instans*: for every herb "warm and dry in the second degree". Behind the text is the Latin of scholastic pharmacy, but written as chambers, not as sentences.

**Procedure.** The scribe does not write a sentence, but for every thing or operation one word composed from compartments: `q` = operation (without `q` a thing), gallows = warm (without = cold), bench `ch` = dry (without = moist), e-series = degree, `d` = boiled or compound, ending = kind of thing (root, leaf, water, wine …, about 16).

**Example.** Iris is in *Circa instans* warm and dry in the second degree (from memory, not verified).

| part of the sentence | content | compartments | word |
|---|---|---|---|
| Recipe radicem ireos | operation; warm, dry, 2nd degree; root (`-ar`) | q·o·k·ch·ee·ar | `qokcheear` |
| et coque in aqua pluviali | boiled; cold, moist, 1st degree; water (`-ol`) | o·e·d·ol | `oedol` |
| donec tertia pars consumatur | measure: a third (`-s`), three | eee·s | `eees` |

**What it explains.** 1 and 2 entirely (chambers are by definition a full table). 8: labels are things, not operations, hence without `qo-`; the same word at different objects is the same nature. 4: no formulas, because "take" and "boil" are not words but compartments. 3 partly: natures of successive ingredients depend little on each other.
**What it breaks.** `k`/`t` and `ch`/`sh` would have to be free, which fits; but the ending would be governed by the thing, not by the sheet (5), and the seam (end → beginning of the next) should not arise at all. The vocabulary would be small and without two thirds of single-use words. A page of the herbal would have one prevailing core (the nature of its plant), and what is measured is that the unit is the sheet, not the page.
**Reading.** Unambiguous in what it carries (nature, degree, kind), but it does not name the thing itself; the name is given by the picture.
**Deciding test.** On the herbal pages measure the concentration of the class of core (gallows yes/no × `ch` yes/no × length of the e-series) by pages against shuffling words between pages of the same sheet. Confirmation: a page has its prevailing class clearly above the level of the sheet and the distribution of the length of the e-series has four degrees with ratios constant across sections. Refutation: a page does not differ from the sheet (which I expect).

### 6. Syllabic shorthand letters

**What it grows from.** Syllabic Tironian notes in Italian notarial documents of the 9th–11th century (Schiaparelli, studies on *tachigrafia sillabica*, 1910–1915). A Tironian note has a main sign and an auxiliary sign for the ending in a fixed place (Schmitz, *Commentarii notarum Tironianarum*, 1893). John of Tilbury (*Ars notaria*, about 1174) proposed a new shorthand script with composed signs. The signs `9`, `4o`, `-rum` in the manuscript are the shape of a common Latin abbreviation with a fixed place in a word.

**Procedure.** One word of the manuscript = one syllable: gallows and bench = initial consonant, e-series and `o`/`a` = vowel, ending = close of the syllable. The syllables of one word the scribe writes sometimes together, sometimes separately.

**Example** (an invented table: r → `l`, c → `k`, p → `ch`, d → `t`; e → `e`, i → `ee`, a → `a`; an open syllable `-y`, closed on m → `-aiin`, on s → `-s`):

| syllable | word |
|---|---|
| re | `ley` |
| ci | `keey` |
| pe | `chey` |
| ra | `lal` |
| di | `teey` |
| cem | `keaiin` |

**What it explains.** 1, 2 (Chinese by syllables is the only text with this structure and with 2.1 bits per sign), 7 (word boundaries are syllable boundaries and they fluctuate).
**What it breaks.** 3 and 4 in full: syllables in a row have a binding of 0.45–0.59 even over a list (measured). By itself it is dead. I mention it as a script that could lie beneath proposal 1 or 4 in place of a word abbreviation.
**Reading.** Full and unambiguous.
**Deciding test.** [The attack "syllable to word"](../archiv/EXPERIMENTY_do_2026-10-29.md#utok-na-slabika-na-slovo) according to FAKTA L has no power, so it excluded nothing. A substitute test: in a language the distribution of the length of a word in syllables is stable (1–4) and the first syllable of a word has a different distribution from the last. Measure whether the words of the manuscript can be divided into two classes "a word begins / a word continues" so that the gain between neighbours inside the groups rises (a hidden two-state model over words, states without hints). Confirmation: the model finds states with a run length around 2–3 and the gain inside a run grows. Refutation: the states correspond only to the place in the line.

### 7. A word as a number into a register

**What it grows from.** The nomenclator of Gabriele de Lavinde (1379): words and names have signs of their own. Cistercian numerals (13th–15th century; King, *The Ciphers of the Monks*, 2001): one number is one sign composed of four compartments (units, tens, hundreds, thousands). Greek and Hebrew numerals by letters have for every order a set of signs of its own, that is a fixed place of a sign in a word.

**Procedure.** Every word of the manuscript is a number written by orders: `q`, `o`, `l` are higher orders (yes/no), gallows and bench middle, the e-series counts 0–3, the ending is the order of units (16 values). The number points into a register of words.

**Example** (the register invented: recipe 9, radix 141, ireos 318; endings 0–15 in the order `y dy ey al ar ol or aiin ain am s r l in ir m`; e-series × 16; `k` = +64; `ch` = +128; `o` = +256):

| word | number | decomposition | spelling |
|---|---|---|---|
| Recipe | 9 | ending 9 | `am` |
| radicem | 141 = 128 + 13 | `ch` + ending 13 | `chin` |
| ireos | 318 = 256 + 48 + 14 | `o` + `eee` + ending 14 | `oeeeir` |

**What it explains.** 1 and 2 better than anything else: numbers are a full table without exceptions, signs of orders have a fixed place, the gap is redundant. Measured: [a text of Roman numerals](../archiv/EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi) hits 1.8–2.0 bits per sign, 8–10 endings, zero word gain and 9 bits per word, that is what no language has. The firmness of positions, on which Roman numerals fall, would be had by a script with a set of signs of its own for every order.
**What it breaks.** A register cannot be carried in the head. 3 and 4: the number of a word is still that word, the binding stays. The seam and the favour of endings by sheets do not arise, unless the units are free.
**Reading.** Unambiguous with the register, impossible without it.
**Deciding test.** Repeat `numerals.py` with numerals by orders with a set of signs of their own (the Greek model) over numbers that do not count (e.g. numbers of words of a Latin text in an alphabetical register). Confirmation of the structure: firmness of positions ≥ 0.75 and the other agreements remain. Refutation of the procedure as a whole: the word gain over the text stays ≥ 0.02 (which I expect).

## B. What original text constraints 3–5 would make natural

1. **A book of lots.** *Experimentarius* (attributed to Bernardus Silvestris), *Prenostica Socratis Basilei*, *Liber Alfadhol*, later Italian *libri delle sorti*. The answers are deliberately scattered so that the asker would not find them without a draw. But it is the lines that have no order, not the words in them. Test: the gain between neighbouring words inside a line would stay, between lines zero; in the manuscript it is zero everywhere, so only with proposal 3 on top.
2. **Tables of degrees of the zodiac.** Lists where each of the 360 degrees has a property from a small set (masculine, feminine, bright, dark, smoky, empty, well, increasing fortune); the order appears random. That is a real medieval text without a binding of neighbours. Test: the vocabulary would have 8–12 words; in the zodiac count distinct words in the rings of 30 labels. Against: the labels of the zodiac have a rich vocabulary.
3. **Ingredients of a recipe.** Inside a recipe the order of ingredients is free and the names return in neighbouring recipes (clusters, repetition every other one). Test: from a Latin antidotary take out only the names of ingredients, write them down by proposal 3, run the sieve; compare separately clusters of frequent words and ABA.
4. **Cisiojanus and other mnemonic verses by syllables.** The words are fragments of names, there is no sentence. Test: put the Latin, German and Czech Cisiojanus into the corpus of 503 texts and measure the word gain.
5. **Litanies and lists of names.** Measured on Liber Iuratus: it does not resemble (words do not repeat). Dropped.
6. **A glossary.** Measured 0.15. Hildegard's glossary (about 1,000 names ordered from God to insects, with families of endings) has a factual order, not an alphabetical one; test: put it into the corpus, I expect a value below 0.15, but not zero.
7. **A record of drawing lots** (geomantic figures, dice throws). Sixteen figures correspond to the number of sixteen endings and the stream is by definition without memory. Test: figures from random dots are equally frequent and have no colour by sheet; the endings have it. Dropped, unless the hand chooses the ending.
8. **Verse.** The reset at the end of a line, the mark of the start and end of a line and echoes (`tedy otedy tedy`) speak for the line as a verse. But verse has a binding of neighbours. Test: the corpus already contains verses; select only them and check that none falls below 0.02.

No kind of text alone satisfies constraint 3 at the level of 0.005 without a shorthand record that leaves of an item only two or three compartments.

## C. What was excluded too fast

1. **The key.** Only a [key shifted per word](../archiv/EXPERIMENTY_do_2026-10-29.md#klic-ktery-se-posouva-s-kazdym-slovem) with a period of 2–40 is excluded. Not tried: a [key per line written by the first letter of the line](../archiv/EXPERIMENTY_do_2026-10-29.md#klic-po-radcich-zapsany-prvnim-znakem-radku) (proposal 1), a key per paragraph, a [running key](../archiv/EXPERIMENTY_do_2026-10-29.md#bezici-klic-z-textu-znameho-zpameti) longer than 40 (the Pater noster has about 49 words and over 250 letters), a key per sheet. The colour of the sheet is at the same time a direct hint that some setting changes with the sheet.
2. **Nulls.** Tried up to 50%. Not tried: 80–95% filler with carrier words recognizable by shape (proposal 2).
3. **"Any fixed rule fails on repeated series of words."** It holds for one rule for the whole text. With k rules alternated per line, the number of repetitions falls about k-fold; for k = 7–15 that gives the range that Voynich has. The claim needs a test by classes of lines.
4. **Repetition of long strings of signs.** F18 says that strings of 16 signs without gaps repeat as in texts, and attributes it to the small vocabulary. If `gen_d` gives the same 71–122 per 1,000, it is true. If it gives fewer, there is repeated content in the manuscript that only the fluctuating gaps and free endings hid from counting by words. That is a cheap and deciding test and in the files I read I do not see its result.
5. **The word as a unit.** [The gap can be recovered from the surrounding at 94–96%](../archiv/EXPERIMENTY_do_2026-10-29.md#je-mezera-dana-okolnimi-znaky) and boundaries fluctuate. The gain 0.005 is measured on words separated by a gap. I would repeat it on units cut by a rule (a cut before every gallows; a cut before every `ch`/`sh`/gallows that is not preceded by `o`/`l`/`q`). The binding of parts inside a word is 0.36 bits, in the band of letters of languages; that the whole of it is made by the structure of the word is a conclusion from the comparison with `gen_a`, which had the structure tuned to Voynich.
6. **Syllable to word.** The attack "has no power", so it excluded nothing.
7. **Homophones.** A random choice is excluded. A choice by the seam and the favour of the sheet is not random and that is exactly what `head_ciphers.py` does with 16 of 21.

## Order of tests by cost

1. C4: repetition of sixteen-sign strings in `gen_d` against the manuscript.
2. Proposal 1: word gain, cores and repeated quadruples by classes of the first glyph of the line.
3. Proposal 2: streams of marked words.
4. A0: merging `p→k`, `f→t` in the first line of a paragraph.
5. Proposal 4: agreements at a distance of 41–600 and the binding to the order of the word in a paragraph.
