# Typologist: which language and which spelling would give the measured properties (2 Oct 2026)

Basis: `PROPERTIES.md`, `docs/FACTS.md` (all of it), `docs/distributed/korpusy/jazyky_skupiny.md`, `docs/gramatika/lazne_ruka2.md`. I computed nothing. Everything below is hypotheses; I write the example sentences in foreign languages from memory and they must be checked against an edition before use.

## 0. What I say beforehand

No language construction by itself gives constraint 3 (zero word linkage). The reason is general: any spelling that converts a text in the order of speech unit by unit and always in the same way preserves the linkage, whether the unit is a word, a syllable, a sound or a morpheme. Smaller units even have it stronger (syllables 0.45–0.59, letters 0.58; [FAKTA L](../FACTS.md#l-ciphers-and-generators-what-was-tried), F9). The direction "units smaller than a word" therefore worsens constraint 3, it does not improve it.

Five ways remain in which there can be a language under the text and the linkage still not come out. Every candidate below uses one of them and I write which.

- **C1, a source without composition.** The text is an enumeration of one-word items in arbitrary order. Real enumerations have linkage (F11), so the order would have to be truly arbitrary.
- **C2, free choice of spelling spread over many bins.** The same unit of language has many spellings and the scribe chooses according to the [seam](../../PROPERTIES.md#seam-between-words), the line and the habit of the sheet. The linkage does not disappear this way, it only hides: no single bin shows it and on whole words the sample is too sparse. F2 (cores 0.001) says that identity must not sit in the core itself.
- **C3, filler.** Most words carry nothing and are chosen for sound or looks. F13 excludes the version "frequent words are filler"; what remains is the version where filler does not differ from the text in frequency.
- **C4, order broken at a distance larger than 12 words.** Words are not written in the order of speech (copying from slips, from a table, from an exemplar with an unknown direction of reading). E15 and F16 exclude a grille and short distances.
- **C5, a word is not a unit of language but a separate record** (number, code, property mark). Then the language is not in the order of words but inside the word.

One thing in the data speaks for something linguistic remaining: the generator `gen_d` gives a class gain of 0.030, the manuscript 0.098 (FAKTA L). This remainder is the only place where, in my opinion, it pays to look for a language.

## A. Candidates, ranked

I rank by how many of the hard constraints a candidate explains by construction, not by historical attractiveness.

### 1. A syllabic script with many free forms per syllable (type man'yōgana and hentaigana)

**The real model.** Old Japanese written in man'yōgana: every syllable has up to dozens of interchangeable signs and the choice is up to the scribe and the scroll. In later kana calligraphy there is a custom of alternating forms when a syllable repeats close by, and some forms keep to the beginning or end of a line. A European analogue to a weaker degree: extensible letters at the end of a line in Hebrew manuscripts and the kashida in Arabic ones.

**How a sentence is written.** Man'yōshū 5:793: `余能奈可波 牟奈之伎母乃等 志流等伎子 伊与余麻須万須 加奈之可利家理`, read *yo no naka pa / munasiki mono to / siru toki si / iyoyo masumasu / kanasikarikeri*, "when I realise that the world is an empty thing, the more and more sad I am". The syllable *ma* is written twice differently in the word *masumasu* (`麻`, `万`), and so is the syllable *ka* (`可`, `加`). In the Voynich notation a syllable would be one "word" and the free forms would be bins:

```
syllable ka:  [ ] [o] [k] [ain]   or  [q][o] [k] [aiin]  or  [ ] [o] [t] [ain]
syllable ma:  [ ] [ ] [ch][edy]   or  [ ] [ ] [sh][edy]  or  [ ] [ ] [ch][eedy]
```

This is an illustration of the principle, not a reading.

**Constraints.** 1 yes (the table is designed as a grid, hence it is full). 2 yes (syllable = word, like Chinese in pinyin). 4 yes: the same sentence is never written twice in the same way, while long strings of signs repeat because the inventory is small. 5 yes: the preference for forms is a habit of the working batch. 6 yes: a form at the beginning and end of a line and the avoidance of a form one above another are precisely calligraphic habits of this type. 7 yes: the space is after the syllable, a word of the language has no boundary. 8 yes: a [label](../../PROPERTIES.md#labels-and-pictures) is a pair of syllables without ornaments. **3 only by way C2 and only apparently**: the syllable linkage (about 0.5 bits) remains in the text, only the measurement on 8 thousand types does not see it. The candidate therefore fails if it is not visible even after merging the forms. F2 (cores 0.001) and F9 (no single feature) already say that merging by a single bin is not enough. The [seam](../../PROPERTIES.md#seam-between-words) (D1) it does not explain, it must be added as a rule for choosing the form.

**Language and route.** Any; most cheaply Italian or German written by syllables. Japanese itself is out of reach. It is a principle that a single person could come up with who wants the text to look rich.

**Test.** A search for a hidden class with a check on a held-out sample. Divide word types into K classes (K = 20, 40, 80) by an exchange algorithm that maximises the mutual information of neighbouring classes on the odd half of the pages; measure it on the even half and subtract the value for words shuffled within a line. A class may depend only on the middle of the word (core, row of `e`, `d`), it must not see the first bin or the last sign, otherwise it finds the seam. A language under free forms gives at least 0.15 bits on the held-out sample; a generator zero. Calibration: download the Man'yōshū, books 5, 14, 15, 17–20 in the original spelling in signs (these books are written syllabically), one "word" = one sign; and an Italian text encrypted by the [Naibbe](docs/archiv/HYPOTEZY_2026-10-13.md#rozvlacna-sifra-naibbe-a-dva-kralykovy-navrhy) table (Greshko 2025).

### 2. Abbreviated spelling of a word (beginning + ending class) over an enumeration without sentences

**The real model.** The Latin system of abbreviations taken to the end: suspension (a word cut off after the first letters) and a mark for the ending class (`-us`, `-um`, `-is`, `-orum`). Legal and medical manuscripts of the 14th–15th century write this way routinely; a recipe book is an enumeration.

**How a sentence is written.** *Recipe radicis ireos, foliorum rute, seminis feniculi* ("take the root of iris, the leaves of rue, the seed of fennel"):

```
radicis   → [ra]    + class -s   → [ ][o][k]  [ ][ ][ain]
foliorum  → [fo]    + class -m   → [ ][ ][ch] [e][d][y]
rute      → [ru]    + class -e   → [q][o][k]  [ee][ ][y]
```

**Constraints.** 1 yes. 2 yes. 6 and 7 partly. 4 yes, if the ending is free. **3 by way C1**: the project has already [measured 16 of 21](../archiv/EXPERIMENTY_do_2026-10-29.md#sifry-na-dvou-slotech-slova-zkratka-zacatek-trida-konce) (`head_ciphers.py`), but only over a list shuffled in blocks of 300 words; over a continuous text 0.11–0.78. A real recipe book has linkage 0.35–0.56. The candidate therefore stands on whether an enumeration without order exists, and that is no real genre (section C).

**Language and route.** Latin or Italian, northern Italy, a medical milieu. The least exotic.

**Test.** The paragraph boundary (described in section B, point 5). An enumeration of items by plants or recipes must have a jump in the vocabulary of cores at the paragraph boundary; a generator with a setting per sheet does not have it.

### 3. A syllable with bins, a space after every syllable and written sandhi (type Tibetan, 'Phags-pa, early hangul)

**The real model.** A Tibetan syllable has seven fixed places: prefix, superscript letter, root, subscript letter, vowel, suffix, second suffix. The word `bsgrubs` is `[b][s][g][r][u][b][s]`. After every syllable there is a dot, word boundaries are not marked. Particles change the first letter according to the last letter of the previous syllable: the genitive `kyi` after `d b s`, `gyi` after `n m r l`, `gi` after `g ng`, `'i` after a vowel; a final particle doubles the preceding final consonant (`yin no`, `yod do`, `lags so`). The Korean hangul arose in 1443, that is, in the same decades as the parchment, and in the 15th century it was written so that a final consonant jumped to the beginning of the next syllable: `말ᄊᆞᆷ` + `이` was written `말ᄊᆞ미`. Tone was marked by dots to the left of the syllable. 'Phags-pa (1269) was invented by one person on the model of Tibetan.

**How a sentence is written.** In Tibetan *sman gyi rgyal po* "king of medicines", *nad kyi rgyal po* "king of diseases":

```
sman   [ ][s][m][ ][a][n]
gyi    [ ][ ][g][y][i][ ]     ← after -n
nad    [ ][ ][n][ ][a][d]
kyi    [ ][ ][k][y][i][ ]     ← after -d
rgyal  [ ][r][g][y][a][l]
```

Against the Voynich: `[q][o][l][k][ch][e][d][y]`; `k` → `ok` → `qok` according to the last sign of the previous word (D2) is the same kind of rule as `gi/kyi/gyi`.

**Constraints.** 1 yes. 2 yes (Tibetan in Wylie transcription has a high positional rigidity in the corpus and a seam of 0.25, [FAKTA M](../FACTS.md#m-fact-sieve-scripts-archive-facts-py-tests-archive-test-facts-py)). A seam governed by a sign and a forward direction yes (D5, D6). 7 yes. **3 no**: Tibetan passes only 6 of 18 and has a strong syllable linkage. **4 no**: translated literature is full of formulae. In Tibetan the seam is carried by ten particles; in the Voynich it is carried even by words that occur once (D7), and that excludes the "particle" type and leaves only the "consonant jump" type as in Korean.

**Language and route.** Neither Tibetan nor Korean is in Europe. The principle of a syllable block with bins could have been seen by a Franciscan or a merchant on the way to the khans ('Phags-pa is on Mongol seals and paizas). The language under it would have to be monosyllabic, or the scribe would divide a European language into syllables.

**Test.** How much of the seam is carried by a closed set of words. Decompose the tie "last sign → first bin of the next word" by the type of the following word (without the prefix); compute the share carried by the 20 most frequent types. Tibetan: over 80 %. Consonant jump and Sanskrit sandhi: spread evenly according to frequency. Calibration: Tibetan and Sanskrit from the corpus; download a Middle Korean text in 15th-century orthography (*Seokbo sangjeol* or *Yongbi eocheonga* in Yale transcription by syllables).

### 4. A language with sandhi and pause forms, a verse handbook, written in groups of signs (type Sanskrit)

**The real model.** Vāgbhaṭa's *Aṣṭāṅgahṛdaya* has the lowest linkage of all 503 texts (0.020), a seam governed by sound (ratio 11) and positional rigidity 0.81. Sanskrit also has what D16 shows: a word has a different ending when nothing follows it (the pause form `-ḥ`) than inside a sentence (`-o`, `-r`, `-ś`).

**How a sentence is written.** The first verse: *rāgādirogān satatānuṣaktān aśeṣakāyaprasṛtān aśeṣān / autsukyamohāratidāñ jaghāna yo 'pūrvavaidyāya namo 'stu tasmai*, "to him who destroyed the diseases beginning with passion, constantly clinging, spread over the whole body, all of them, those that give desire, delusion and aversion, to that physician, such as there was none before, let there be homage". `-dān` before `j-` is `-dāñ`; `yaḥ` before `a-` is `yo`; `namaḥ` before `astu` is `namo`. In a script of the devanagari type a sign (akṣara) is a row of fixed places: `[consonants one above another][vowel][nasal or aspiration]`.

**Constraints.** 3 closest of all real texts, but still four times above the Voynich. Seam yes, but the direction is opposite: in Sanskrit the ending of a word changes according to the following beginning, in the Voynich the beginning according to the previous ending (D6). Pause forms yes (D16). 6 partly (a verse has a fixed place in the line). **2 no in a transcription by letters** (3.2 bits per sign); nobody has measured what a transcription by akṣara places gives. 1 no: the Sanskrit vocabulary is not four cores. 4 unknown.

**Language and route.** Sanskrit is not in Europe. An Indo-Aryan language did come to Europe, however, exactly in the window of the parchment: the Roma are attested in 1407 in Hildesheim, 1417 in the German lands, 1422 in Bologna, 1427 in Paris. Romani was an unwritten language, that is, exactly the case of "a script invented by one person". But it does not have sandhi of the Sanskrit type and the Romani Bible in the corpus does not stand out in any way.

**Test.** Transcribe the Sanskrit texts from the corpus by akṣara places (one sign per place: row of consonants, vowel, final mark), put the spaces according to the surrounding signs so that they can be returned 95 %, and run the sieve. Download from GRETIL the unsegmented text of the *Aṣṭāṅgahṛdaya* and in addition the *Dhanvantari-nighaṇṭu* (a verse list of synonyms for plants, the genre with the least composition that I know). If even that does not give a word gain below 0.01, the type is dead.

### 5. A Semitic type: a chain of proclitics before a stem, a script with positional forms (type Arabic, Hebrew)

**The real model.** An Arabic word is `[wa-/fa-][bi-/li-][al-] stem [ending][enclitic]`. An enumeration is written with a conjunction before every item. Letters have a shape according to the place in the word (Italian in Arabic script has a positional rigidity of 0.78–0.81, A3) and at the end of a line the shapes are stretched.

**How a sentence is written.** *wa-yanfaʿu min as-suʿāl wa-r-rabw wa-wajaʿ aṣ-ṣadr*, "and it helps against cough and shortness of breath and pain of the chest":

```
wa-yanfaʿu   [wa][ ][yanfaʿ][u]      →  [q][o] core ending
as-suʿāl     [  ][l][suʿāl][ ]       →  [ ][o] core ending
wa-r-rabw    [wa][l][rabw][ ]        →  [q][o][l] core ending
```

**Constraints.** 8 yes and cheaply: a label is a bare name without a conjunction, hence without `qo-`; D9 (a lone word has the form `ok-`) would be the article. 6 yes (positional and line forms). 2 partly (A5: a ratio as for a spelling without vowels). 1 partly: `qo-` binds only to cores with gallows (D3), a conjunction would not select cores. **3 no, 4 no**: Arabic and Hebrew have ordinary linkage and strong agreement in the corpus. That `qo-` is governed by the last sign of the previous word (D2), a Semitic conjunction cannot do.

**Language and route.** Arabic, Hebrew, Judaeo-Arabic: a physician in the Mediterranean. Historically the easiest, typologically weak.

**Test.** The position of `qo-` in a paragraph with the last sign of the previous word fixed: the share of `qo-` for cores on `k/t` separately for the first three words of a paragraph, the first word after a line beginning, the interior. A conjunction before an item of an enumeration must be missing on the first word of a paragraph and be equally frequent elsewhere, regardless of the previous sign. Calibration: `wa-` in the Arabic herbals from the corpus (Ibn al-Bayṭār), divided into entries.

### 6. An agglutinative language with vowel harmony (type Kipchak Turkic, Hungarian)

**The real model.** A Turkic word is a row of places without exceptions: `at-lar-ımız-da` "at our horses'". Suffixes have two rows according to the stem (front and back); those would be the rows `-edy/-ey/-eey` against `-ain/-al/-ar/-ol/-or`, which according to the [grammar of the baths](../gramatika/lazne_ruka2.md) almost exclude each other inside a word. Cuman is attested within Italian reach (*Codex Cumanicus*, Genoese merchants and Franciscans in the Crimea), there were many Tatar slaves in Genoa and Venice; Hungarian had its own script with ligatures and omitted vowels.

**How a sentence is written.** In Kipchak *otnı suvğa salıp qaynatğıl*, "put the herb into water and boil it" (herb-ACC water-DAT put-CONV boil-CAUS-IMP):

```
ot-nı        [ot][ ][nı]
suv-ğa       [suv][ ][ğa]
sal-ıp       [sal][ ][ıp]
qayna-t-ğıl  [qayna][t][ğıl]
```

**Constraints.** 1 halfway: the tables are full and without exceptions, but there are thousands of stems in the language and they stand in front; in the Voynich four cores cover half of the words. Harmony is refuted already by the fact that the core `k` takes both rows (`qokedy`, `qokain`). **3 no, 4 no** (Turkish 4 of 18).

**Test.** Purity of the row: for every core with at least 20 occurrences, the share of endings of the row `e`. A harmonic language has a distribution with two peaks at 0 and 1 (download the whole *Codex Cumanicus* and Old Anatolian Turkish from the corpus); I expect the Voynich to have one peak in the middle and the candidate to end there.

### 7. A word as a number in a letter system with fixed places (a code book)

**The real model.** Greek and Hebrew letter numerals: different letters for units, tens, hundreds, each only in its place; `͵ατμε` = 1345 is `[͵α][τ][μ][ε]`. Cistercian numerals (13th–15th century) compose a number up to 9999 from one mark with four places. [Roman numerals the project has already measured](../archiv/EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi): they hit the bits per sign, the number of endings, word gain 0.000 and 9 bits per word, that is, what no language does.

**Constraints.** 2 yes. 1 yes (the grid is full by definition). C5 yes (frequent numbers are not shorter). 8 yes (the same number for different things is natural). 3 by way C5. **Against:** the places of a number are almost independent of one another, in the Voynich the core says 0.85 bits about the ending (G10). A language would be under this only via a code book, and that always writes the same thing the same way (fails on 4), unless it has several numbers per word. It cannot be done from memory.

**Test.** The product of the frequencies of the places: the overall correlation between prefix, core and ending against numbers. Download the star catalogue of the Almagest in Greek numerals and the Alfonsine tables in Roman ones.

## Answers on the mechanisms you asked about

- **A syllable written as a word of onset + a word of rhyme** (Chinese *fanqie*; Pahawh Hmong writes the rhyme before the onset): would give an alternation of two classes of words with period 2. F20 and F16 exclude it. Onset and rhyme are rather parts of one word (candidate 3).
- **Units smaller than a syllable:** they raise the linkage, see the introduction.
- **A notation of tones or metre instead of words:** metre is periodic (F20) and does not give a vocabulary with two thirds of once-only words. A melody in solmization syllables has strong linkage because it moves by steps.
- **Free order of subunits:** inside a line the tie would be the same at distance 1, 2 and 3 (E7, F16 exclude it).
- **Identity rewritten by sandhi:** sandhi changes one sign at the edge, it leaves the core. Cores themselves have no linkage (F2), so sandhi explains the seam and nothing more.

## B. Other divisions of the stream of signs

1. **A cut by the order of bins, spaces thrown away.** Give every sign a bin number; start a new unit where the number does not grow. It is mechanical and does not depend on the scribe. I expect almost the same as with spaces (E11), but it removes the split pieces (`s ain`, `otar am`), which make half of the seam (D10) and half of the direction (F14). Measure the word gain, seam and repeated rows again.
2. **A unit across a space: ending + prefix of the next word.** The stream is read as `core, link, core, link`. Measure whether the link depends on the pair of cores more than on each separately, that is, I(link; core on the right | core on the left). A language with a linking element (ezāfe, construct state, the linking vowel of compounds) gives a positive value; a sound rule gives zero.
3. **Prefix + core and ending as two words.** The project has it in pieces (F17, G9); what is missing is the class gain over this stream with a check on a held-out sample, as for the test of candidate 1.
4. **A line as a unit.** The set of cores of a line against the set of cores of the next line, with a check for the page. If a line is a sentence or an item, neighbouring lines share more than lines five apart. F16 suggests zero; then the line is not a unit of meaning at all.
5. **A paragraph as a unit (this I would do first).** In the recipes (f103–f116, over 300 paragraphs): the similarity of the vocabulary of cores between the first and second half of the same paragraph against the similarity between the end of a paragraph and the beginning of the next, at the same distance in words. Real collections of entries have a jump at the boundary; a generator with a smooth drift across sheets has only a dependence on distance. Calibration: recipe books and herbals from the corpus that have preserved entry boundaries. This is a test for any content, independent of the type of language.
6. **Distance 1 to 300 words inside a page.** Word gain for each distance separately. A broken order (C4) would give a spike at one distance; now it has been measured only up to 12.
7. **A pair of words as a unit makes no sense to measure:** 18 bits per unit cannot be estimated on 35 thousand words.

## C. Genres without linkage of neighbouring words

In a real language I know of no such genre. The nearest are:

- **A verse list of synonyms** (Sanskrit *nighaṇṭu*, *Amarakośa*): names in one case, the order governed by metre. The words, however, almost do not repeat.
- **One column of a bilingual dictionary** sorted by the second language: the order is random for the written language. Words do not repeat, clusters across sheets do not arise.
- **Mnemonic verses of abbreviated words** (*Cisiojanus*: syllables of saints' names, one per day): common in 15th-century central Europe, the words are cut-off beginnings of unrelated names. Short texts; they do not explain the length of the manuscript.
- **Incantations and names of angels:** measured, it does not resemble (FAKTA L).
- **The output of a draw:** geomancy has 16 figures arising from random dotting, books of lots, Lullian wheels (three concentric rings of letters give a word as three bins; [rotating rings in the manuscript](../pozorovani/f57v_kotouc.md) are drawn). That is the only period genre where the independence of neighbours follows from the procedure. It is not a language; it is the period form of a generator without content.

Only the last is therefore plausible, and the assignment excludes it.

## Order of work

1. The paragraph boundary (B5): decides whether there is any content by items in the text at all.
2. A hidden class on a held-out sample (candidate 1, B3): decides way C2.
3. How much of the seam is carried by a closed set of words (candidate 3): tells a particle from a sound rule.
4. Distances up to 300 (B6): decides way C4.
