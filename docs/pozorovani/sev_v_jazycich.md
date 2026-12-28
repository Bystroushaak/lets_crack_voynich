# Six languages with a seam like the manuscript: is it the same thing?

A suggestion of RemoteFox from 5 Oct 2026 (`TODO.md`, item 10). Script `scripts/archive/analysis/seam_languages.py`, printout `data/results/2026-10-05_seam_languages/seam_languages_run.txt`. All numbers are copied from the printout.

**The seam** is the project's name for the fact that the beginning of a word follows the last sign of the word before it ([what the text does](../../PROPERTIES.md#seam-between-words)). It is measured in bits: how much the last sign of a word says about the first sign of the next, over the same text with shuffled words. Form B of the manuscript has 0.245 bits, languages a median of 0.077. In the measurement by the one path ([extreme corpora](krajni_korpusy.md)), however, six texts of 83 lie in the range of form B (0.221 to 0.277): Amharic, Ge'ez, Maltese, Sardinian, Tagalog and Welsh. Here I compare them with the manuscript up close.

> !! **In brief.** The number is the same, the thing is not. In Welsh, Sardinian and Tagalog the seam is carried by a few frequent little words and their short forms (`a r`, `ed issu`, `sapagka t`); without the fifty most frequent words 39 to 49% of it remains, in the manuscript 69%. In Maltese it is the article written with a hyphen that assimilates to the beginning of the noun (`it-total`, `is-sena`); outside hyphens Maltese has 0.108 bits. In Amharic and Ge'ez it is a property of the syllabic script: after transcription into sounds 0.02 to 0.06 bits remain and the narrow spread of word length disappears too. In all six the whole next word follows the previous word, not only its first sign: the second sign carries 52 to 144% of what the first does, in the manuscript 11%. And none of the six lost word linkage (19 to 61 times above the upper limit of the manuscript). The seam of the manuscript thus has no analogue among them; what they have in common is the size of the number.

What is supported by what stands at the end in the section [What is measured and what I infer](#what-is-measured-and-what-i-infer).

## Which texts

The system measured the largest text of each language. Next to it I measured with the same functions the other works of the same language that we have (at least 12,000 words), as a check between works.

| text | seam (bits) | shuffled words | signs of the script | word length | spread of length |
|---|---|---|---|---|---|
| manuscript, form B | 0.244 | – | 25 | 4.50 | 1.58 |
| manuscript, form A | 0.137 | – | 25 | 4.01 | 1.52 |
| hands 1 / 2 / 3 | 0.139 / 0.259 / 0.239 | – | 24 to 25 | 3.98 / 4.36 / 4.60 | 1.51 / 1.53 / 1.60 |
| Amharic, New Testament **(measured)** | 0.255 | 0.006 | 207 | 3.90 | 1.51 |
| Ge'ez, Psalms **(measured)** | 0.258 | −0.003 | 185 | 4.13 | 1.35 |
| Ge'ez, Genesis | 0.315 | 0.004 | 187 | 3.80 | 1.20 |
| Ge'ez, Exodus | 0.332 | −0.001 | 189 | 3.93 | 1.29 |
| Maltese, news 2020 **(measured)** | 0.229 | 0.001 | 27 | 4.83 | 2.71 |
| Maltese, Wikipedia 2021 | 0.209 | 0.000 | 28 | 4.88 | 2.79 |
| Sardinian, Carta de Logu 1392 **(measured)** | 0.245 | 0.000 | 26 | 4.69 | 2.63 |
| Tagalog, New Testament 1905 **(measured)** | 0.232 | 0.001 | 25 | 4.64 | 2.89 |
| Welsh, Mabinogion, Red Book **(measured)** | 0.267 | 0.001 | 24 | 3.58 | 2.37 |
| Welsh, Mabinogion in modern orthography | 0.192 | 0.001 | 23 | 3.77 | 2.47 |
| Welsh, Brut y Tywysogion | 0.274 | 0.001 | 25 | 4.02 | 2.76 |

- My numbers for the measured texts came out the same to a thousandth as the stored ones.
- Shuffling the words kills the seam everywhere (at most 0.006 bits). The measure thus measures word order, not the composition of the vocabulary.
- **"In the range of the manuscript" is shaky.** The other works of the same language fall out on both sides: Genesis and Exodus are above the range, Mabinogion in modern orthography and Maltese Wikipedia below it. A language has a strong seam in all works (0.19 to 0.33; the median of languages is 0.077), but hitting the narrow band of the manuscript is a matter of one text.
- The spread of word length in the range of the manuscript (1.447 to 1.709) is held among these six only by Amharic.

## What the seam carries: examples side by side

For each text I listed the pairs "last sign → first sign" that hold the most information, and for each the most frequent word pairs. "Expected" is the count that would come out by chance. "Distinct word pairs" says on how many distinct word pairs the sign pair stands; "most frequent" is the share of that one most frequent.

| text | sign pair | how many times / expected | distinct word pairs | most frequent | examples |
|---|---|---|---|---|---|
| **manuscript B** | `-y q-` | 2,999 / 1,746 | 1,760 | 2% | `chedy qokain` 73, `chey qokain` 42, `chedy qokedy` 41 |
| | `-n ch-` | 1,483 / 920 | 847 | 3% | `qokain chedy` 48, `qokain chckhy` 36 |
| | `-r a-` | 738 / 214 | 405 | 9% | `or ain` 64, `ar ain` 36, `r ain` 31 |
| | `-s a-` | 208 / 34 | 121 | 20% | `s ain` 41, `s ar` 9 |
| **Welsh** | `-a r-` | 263 / 84 | 26 | 82% | *a r* 215 |
| | `-c y-` | 462 / 234 | 117 | 14% | *ac yn* 63, *ac y* 59, *ac yna* 50 |
| | `-y g-` | 377 / 187 | 149 | 19% | *y gwr* 72, *y gaer* 21 |
| | `-a c-` | 179 / 46 | 85 | 11% | *a chymryt* 20, *a cherdet* 12, *a chledyf* 8 |
| **Maltese** | `-t t-` | 394 / 144 | 295 | 3% | *it-total* 11, *it-tnejn* 6, *fit-tieni* 6 |
| | `-s s-` | 184 / 30 | 128 | 7% | *tas-saħħa* 13, *is-sena* 9 |
| | `-r r-` | 121 / 17 | 104 | 3% | *ir-rebħa* 4, *għar-rebħ* 3 |
| | `-d d-` | 136 / 33 | 105 | 4% | *fid-dar* 5, *id-dinja* 5 |
| **Sardinian** | `-t a-` | 631 / 188 | 136 | 52% | *hat a* 326, *hant a* 136 |
| | `-d i-` | 221 / 32 | 69 | 11% | *ed issu* 25, *ed issos* 24, *ed in* 24 |
| | `-h i-` | 146 / 9 | 21 | 18% | *ch'illi* 27, *ch'in* 22, *ch'illu* 20 |
| | `-i h-` | 417 / 178 | 56 | 46% | *chi hat* 192, *chi hant* 88 |
| **Tagalog** | `-g m-` | 988 / 446 | 297 | 20% | *ng mga* 201, *ang mga* 192, *kaniyang mga* 56 |
| | `-a t-` | 478 / 227 | 64 | 31% | *sapagka't* 146, *datapuwa't* 141 |
| | `-a y-` | 296 / 142 | 32 | 34% | *siya'y* 102, *sila'y* 70 |
| | `-i j-` | 143 / 12 | 27 | 40% | *ni Jesus* 57, *si Jesus* 35 |
| **Amharic** | `-ቀ መ-` | 121 / 7 | 18 | 26% | ደቀ መዛሙርቱም 32, ደቀ መዛሙርቱ 25 |
| | `-ር ግ-` | 68 / 12 | 3 | 96% | ነገር ግን 65 |
| | `-ታ ሆ-` | 36 / 1 | 3 | 94% | ጌታ ሆይ 34 |
| **Ge'ez** | `-የ ወ-` | 399 / 212 | 362 | 1% | ሰማየ ወምድረ 5, አምላኪየ ወመድኀኒየ 4 |
| | `-ዎ ለ-` | 89 / 14 | 59 | 16% | ሰብሕዎ ለእግዚአብሔር 14, ባርክዎ ለእግዚአብሔር 8 |
| | `-ለ ይ-` | 138 / 25 | 82 | 7% | እለ ይነብሩ 9, እለ ይፈርህዎ 7 |

The difference is already visible from the table. In the manuscript the main pair `-y q-` stands on 1,760 distinct word pairs and the most frequent makes 2%. In Welsh `-a r-` stands 82% on a single pair *a r*. In the manuscript the eight strongest pairs hold more than the whole information (135%: the other pairs are, on the contrary, rarer than they would be by chance), in Latin-script languages 50 to 82%, in Ethiopic script 13 to 16%.

The word reader by which the texts are read (`metrics.language_words`) divides a word at every sign that is not a letter. The Maltese *it-total*, Tagalog *sapagka't* and Sardinian *ch'illi* it therefore reads as two words. In the Welsh of the Red Book *a r* is written with a space already in our file.

## Language by language

### Welsh

The conjecture was: Welsh changes the first sound of a word after certain words (mutation). From the text:

- **The seam is carried by a few little words.** I took a list of words that I know from knowledge of Welsh trigger mutation or are the article (*y, yr, 'r, a, ac, o, i, yn, ar, am, gan, heb, wrth, na, ny, neu, pan, dy, vy* and others; the list is in the script). They touch 68% of the boundaries between words. Among the remaining boundaries the seam is 0.106 bits instead of 0.267; those words carry 87% of the seam. In the modern orthography 79%, in the Brut 74%. The ten most frequent words of the text, selected without knowledge of the language (*a, y, ac, yn, r, o, ar, ef, e, oed*), carry 82%.
- **Mutation is visible in the text:** the same name is *Kei* 29 times (after *heby*, *oruc*) and *Gei* 26 times (after *y*, *ar*); after *a* the word begins with `ch` (*a chymryt*, *a cherdet*, *a chledyf*).
- **But equally strongly the end of the first word also changes by the beginning of the second:** *a* before a consonant, *ac* before a vowel (*ac yn* 63, *ac y* 59), *y* and *yr*. And the article *'r* after a vowel is in the file a separate word (*a r* 215 times).
- It is triggered by the word, not by a sign: the whole previous word predicts the beginning of the next 2.3 times better than its last sign (ratio 0.43; the manuscript 1.38, there the sign leads).

The conjecture thus fits partly: mutation is there, but the seam is made by a whole bundle of short little words around a noun and a verb, in which mutation is one of three things (mutation, *a*/*ac* and *y*/*yr*, a detached *'r*).

### Maltese

The conjecture: the article assimilates to the beginning of the noun. It fits, and it is almost the whole seam:

- Boundaries written with a hyphen or an apostrophe without a space are 16%. The seam on them alone is 1.349 bits, on all the others 0.108. Hyphens carry 60% of the seam (Wikipedia: 70%, elsewhere 0.074).
- On those boundaries there is the **same sign** on both sides in 24.8% of cases, elsewhere in 5.0%: *tas-saħħa* 13, *it-total* 11, *is-sena* 9, *iz-zmien* 8.
- Before the hyphen there stands the article and its forms fused with a preposition: *l* 683, *tal* 384, *il* 366, *b* 227, *f* 168, *fil* 141, *mill* 117.

If the Maltese article were read together with the noun, as Maltese writes it, Maltese would have a seam of 0.11 bits and would not be among the six. Its seam is to a large extent a matter of how we read words.

### Sardinian

The conjecture (adjustment of sounds at the boundary) fits only partly. Carta de Logu is a law code and the seam in it is made by three things:

- **The formulas *hat a* and *hant a*** ("has", "have" to do something; 326 and 136 times): 22% of the seam.
- **Forms by the beginning of the next word:** *e* before a consonant and *ed* before a vowel (*ed issu* 25, *ed issos* 24, *ed in* 24), *a* and *ad* (*ad alcuna* 7), *chi* and *ch'* (*ch'illi* 27, *ch'in* 22). The words *e, ed, et, chi, ch* carry 44% of the seam.
- The ten most frequent words carry 61%; without the fifty most frequent 0.100 bits remain.

I chose both sets of words only after looking at the pairs, not beforehand. We have no second work in the same language.

### Tagalog

The conjecture: the ligature has a form by the end of the previous word (*na* after a consonant, *-ng* after a vowel). In the text:

- The ligature *na* corresponds to it: after a word ending in a consonant (except *n*) it follows in 11.7% of cases, after a vowel in 4.1%, after *-ng* in 0.6%. 20.6% of longer words end in *-ng*. But it does not make the seam: without the boundaries with the words *na, ng, nang* 0.233 bits remain, that is everything.
- **The seam is made mainly by three other things.** The markers *ng* and *ang* before the plural marker *mga* (*ng mga* 201, *ang mga* 192; the pair `-g m-` holds 23% of the information). The short forms *'t* and *'y* of the words *at* and *ay* after a vowel (*sapagka't* 146, *datapuwa't* 141, *siya'y* 102, *sila'y* 70); the words *t, y, at, ay* carry 32% of the seam. And names after the markers *si* and *ni* (*ni Jesus* 57, *si Jesus* 35).
- The ten most frequent words touch 71% of boundaries. Without the fifty most frequent 0.115 bits remain, without two hundred 0.077.

The short forms *'t* and *'y* are the only place in the whole six where the beginning of the next word changes by the end of the previous one, as the project claims about the manuscript. But they are two words.

### Amharic and Ge'ez

Both are written in Ethiopic script, in which one sign is a consonant with a vowel. Our texts have 185 to 207 distinct signs; the manuscript 25.

- **Pairs of signs have nothing to do with sounds at the boundary.** The eight strongest pairs hold 13 to 16% of the information. In Amharic behind them stand fixed phrases: ደቀ መዛሙርቱ (in the New Testament "disciples"; in four forms 80 times), ነገር ግን 65 times, ጌታ ሆይ 34 times, በዚያን ጊዜ 51 times. In Ge'ez sentence structure: a verb with a suffix and after it a noun with the preposition `ለ` (ሰብሕዎ ለእግዚአብሔር 14 times), a noun and after it a word with the conjunction `ወ`. I give meanings from knowledge of the languages; what is measured is only that they are repeated word pairs.
- The seam here is spread over the vocabulary similarly to the manuscript: the ten most frequent words carry 26 to 28% (they touch 18 to 25% of boundaries), without the fifty most frequent 67 to 81% remain.
- **But it is a property of the script,** see the next section.

## Amharic and Ge'ez: script, or language?

I decomposed each sign into a consonant and a vowel by its name in Unicode (`ETHIOPIC SYLLABLE HAA` = consonant `H`, vowel `AA`). The consonant is one letter (38 distinct; the glottal stop and the pharyngeal count as consonants, `W` after another consonant as a second letter). The vowel is one letter by order: `A` first, `U` second, `I` third, `AA` fourth, `EE` fifth, `E` sixth, `O` seventh. The sixth order (39% of signs) is a consonant alone, or with a short vowel; from the script it cannot be told. I therefore measured both: the "bare" transcription writes only the consonant, "with e" writes the short vowel every time. The real pronunciation lies between them. Example: ወለደ = `w-a-l-a-d-a`; ከሩት = `k-a-r-u-t` or `k-a-r-u-t-e`.

| text | form | signs of the script | seam | word length | spread of length |
|---|---|---|---|---|---|
| Amharic | signs | 207 | **0.255** | 3.90 | **1.51** |
| | sounds, bare | 39 | 0.054 | 6.21 | 2.52 |
| | sounds, with e | 40 | 0.022 | 7.81 | 3.03 |
| Ge'ez, Psalms | signs | 185 | **0.258** | 4.13 | 1.35 |
| | sounds, bare | 31 | 0.058 | 6.68 | 2.28 |
| | sounds, with e | 32 | 0.045 | 8.29 | 2.70 |
| Ge'ez, Genesis | signs / bare / with e | 187 / 32 / 33 | 0.315 / 0.083 / 0.066 | 3.80 / 6.25 / 7.62 | 1.20 / 2.08 / 2.40 |
| Ge'ez, Exodus | signs / bare / with e | 189 / 32 / 33 | 0.332 / 0.095 / 0.068 | 3.93 / 6.35 / 7.90 | 1.29 / 2.17 / 2.57 |

**Both the seam and the narrow spread of word length disappear after transcription.** The seam falls to a fifth to a tenth (to the level of ordinary languages, median 0.077), the spread of length rises to 2.1 to 3.0 as in other languages. Both are a property of the syllabic script, not of Amharic.

Where the seam of signs sits: the consonant of the last sign against the consonant of the first gives 0.055 to 0.087 bits, the vowel against the consonant 0.022 to 0.070, a whole sign against a whole sign 0.259 to 0.338. The coupling is thus between whole signs; a sign with 200 possibilities carries so much about its word that one can tell which word comes.

Measured by the whole set of measures, Amharic in signs has 8 measures of 36 in the range of the manuscript, in sounds 3 (bare transcription) and 6; Ge'ez 5, then 2 and 3.

### The reverse experiment: a language in Latin script written with syllabic signs

I took all 70 texts in Latin script (the largest of each group), divided the words into syllables (`syllable_id.syllabify`) and took each distinct syllable as one sign. Check: the same syllables shuffled inside each word (the word length stays, the place of the syllable in the word does not).

| | seam | word length | spread of length |
|---|---|---|---|
| manuscript B (range) | 0.244 (0.221 to 0.277) | 4.50 (4.17 to 4.87) | 1.58 (1.45 to 1.71) |
| 70 texts in letters, median | 0.074 | 4.55 | 2.49 |
| the same in syllabic signs, median | 0.567 | 1.78 | 0.88 |
| syllables shuffled inside words, median | 0.371 | 1.78 | 0.88 |
| words shuffled, median | −0.002 | | |

- **The seam grows with a syllabic notation for 68 texts of 70, by a median of 7.7 times,** and that beyond the range of the manuscript: 2 texts of 70 are in the range, 66 above it. In letters 4 are in the range.
- **The spread of length narrows, but too much:** below the range of the manuscript are 65 texts of 70, in it 2. A word has a median of 1.78 signs; the manuscript 4.5. Seam and spread both in the range of the manuscript at once: none of the 70.
- With syllables shuffled inside words two thirds of the seam remain (median 66%). The majority of the seam of syllabic signs is therefore not made by its being the last and first syllable, but by the fact that any syllable of a word gives away which word it is, and words follow each other. For Vietnamese, where a word is one syllable, it is the same number (1.214 and 1.147).
- Latin and Italian in syllabic signs have in the range of the manuscript 7 and 9 measures of 36 (in letters a language has a median of 7); bits per sign 3.70 and 3.74 against 1.89, word linkage 0.437 and 0.170.

**What follows for the manuscript.** A syllabic script gives a seam "for free" and usually gives too much. Amharic hit the range of the manuscript because it has about 200 signs and long words (3.9 signs); texts in Latin script with 301 to 5,157 distinct syllables and words of 1.8 syllables overshoot it. "The sign of the manuscript is a syllable" this does not support: the manuscript has 25 signs and 1.89 bits per sign, syllabic notations hundreds to thousands of signs and 3.7 to 3.9 bits per sign (Ethiopic script and two texts measured by the whole set), and in the range of bits per sign none of the 83 texts lies. It is useful in another way: it shows where a strong seam comes from when it is not made by a phonetic rule. It comes from the fact that a unit at the edge of a word carries a lot about which word it is. Whether in the manuscript that role is played by pieces of several signs (the beginning `qo`, the ending `-dy`) I did not measure; that is a consideration.

## The shape of the seam: four properties

About the seam of the manuscript the project claims four things: the beginning of the next word changes (not the end of the previous), it reaches beyond the first sign, it is broken at the end of a line and it is spread over the vocabulary and over all hands. I measured each on the manuscript and on the languages by the same function.

### 1. Which side changes

The test of the project (`boundary_direction.py`): inside one word type I guess its shape from the neighboring sign; the number says how many errors the neighbor removes against "always the most frequent shape". The shape is either the first (last) sign of the word, or a sign that is there or not (*y*/*yr*, *at*/*'t*, `okedy`/`qokedy`). Shuffled words give −6 to +1%.

| text | beginning by the end of the previous (a different sign / an extra sign) | end by the beginning of the next (a different sign / an extra sign) |
|---|---|---|
| manuscript B | −0.4% / +2.5%; by the project's split (`qo`, `o`, `y`, `d`, `s` before the remainder) **+6.3%** | +2.8% / +6.4% |
| manuscript A | −1.6% / +0.1%; by the project's split −1.0% | −0.2% / +1.6% |
| Amharic | −0.2% / +0.5% | +2.1% / +1.1% |
| Ge'ez, Psalms | +0.6% / +2.0% | +0.9% / +1.8% |
| Maltese | +1.1% / +14.7% | **+20.6% / +29.9%** |
| Sardinian | +5.7% / +12.2% | +6.2% / **+25.8%** |
| Tagalog | +9.8% / **+24.7%** | +17.6% / +14.8% |
| Welsh | +3.6% / +17.0% | +7.8% / **+25.1%** |

- **Maltese and Sardinian change mainly the end of the first word** (*tal* / *tas* / *tat* before *partit* / *saħħa* / *tim*; *e* / *ed*). That is the opposite direction to the one the project states for the manuscript.
- **Tagalog changes mainly the beginning** (*at* / *'t*, *ay* / *'y*), Welsh both.
- **Amharic and Ge'ez have no direction** (at most a few percent), as expected for something not made by a phonetic rule.
- **The manuscript is weak in this test in both directions.** By the project's split +6.3% forward and +2.8% backward come out; when "an extra sign" is taken as the shape, +2.5% forward and +6.4% backward come out. Languages with a phonetic rule have 15 to 30%. Row D6 ("the direction is forward") rests on a split into beginnings that only the manuscript knows; the general test does not decide the direction.
- The reading "an extra sign" takes as one type also different words (Sardinian *si*, *sa*, *su* are for it forms of *s'*). It is an upper estimate: it catches phonetic alternation and ordinary sentence structure alike.

### 2. How deep it reaches

How much the last sign of a word says about the **second** sign of the next word when I already know the first; and how much the **penultimate** sign says about the first sign of the next word when I already know the last. In bits over shuffled words.

| text | first sign | second sign extra | penultimate extra | second / first |
|---|---|---|---|---|
| manuscript B | 0.245 | 0.027 | 0.027 | **11%** |
| manuscript A | 0.137 | 0.024 | 0.032 | 17% |
| hands 1 / 2 / 3 | 0.137 / 0.257 / 0.239 | 0.021 / 0.025 / 0.021 | 0.033 / 0.021 / 0.028 | 15 / 10 / 9% |
| Amharic | 0.257 | 0.237 | 0.249 | 92% |
| Ge'ez (three works) | 0.260 to 0.337 | 0.186 to 0.193 | 0.143 to 0.191 | 57 to 72% |
| Maltese (two works) | 0.228 / 0.208 | 0.161 / 0.108 | 0.227 / 0.180 | 71 / 52% |
| Sardinian | 0.244 | 0.189 | 0.229 | 78% |
| Tagalog | 0.233 | 0.160 | 0.200 | 69% |
| Welsh (three works) | 0.197 to 0.269 | 0.272 to 0.323 | 0.187 to 0.252 | 102 to 144% |

This is the sharpest difference. **In languages the whole word follows the previous word:** the second sign is predictable almost as well as the first and the penultimate sign says almost as much as the last. **In the manuscript the seam sits on one sign on each side;** deeper it is a tenth. The project has so far emphasized that the seam of the manuscript "reaches beyond the first sign" (D18). It does, but compared to languages it is shallow, not deep.

A reservation: the second sign of a manuscript word is in itself very predictable (1.89 bits per sign), so there is less left to say about it than in a language. The ratio "second / first" thereby favors the manuscript. The difference in bits (0.027 against 0.11 to 0.32) stands even so.

### 3. Is it broken at the end of a line or a sentence?

The seam separately by what stands between words. In parentheses the number of boundaries.

| text | space | comma and other punctuation | full stop and end of sentence | end of line |
|---|---|---|---|---|
| manuscript B | 0.244 (20,606) | – | – | **−0.002** (1,990); across the end of a paragraph 0.011 (487) |
| hands 1 / 2 / 3 | 0.137 / 0.258 / 0.239 | – | – | −0.004 / 0.001 / 0.003 |
| Amharic | 0.313 | 0.148 (1,067) | 0.129 (2,993) | – |
| Ge'ez (three works) | 0.326 to 0.359 | – | 0.006 to 0.019 | – |
| Maltese, news | 0.127; with a hyphen 1.351 | 0.065 (886) | 0.020 (957) | – |
| Sardinian | 0.292 | 0.079 (3,359) | 0.119 (582) | 0.138 (668) |
| Tagalog | 0.233; with an apostrophe 0.417 | 0.039 (1,684) | 0.008 (1,274) | – |
| Welsh, Red Book | 0.297 | – | 0.003 (2,295) | **0.148** (1,540) |
| Welsh, Brut | 0.290 | – | 0.032 (1,849) | **0.182** (1,720) |

- **In languages the seam is broken at the end of a sentence** (Ge'ez, Tagalog, Maltese, Welsh: almost to zero; Amharic and Sardinian to a half) and weakens at a comma. That is sentence structure.
- **At the end of a line it is not broken in languages.** The Welsh texts from the Red Book and the Sardinian law code have in the file the lines of the source; the seam across them holds by a half (0.138 to 0.182). A half, not all, partly because the lines of the source break words in the middle and the reader then reads two fragments.
- **In the manuscript across the end of a line it is zero** for all hands. The manuscript has no punctuation, so it cannot be said whether it is broken at the end of a line, or at the end of a sentence that would coincide with the line. A language written into lines regardless of sentences would, however, have the seam across the end of a line.
- The Maltese texts are sentences ordered alphabetically; the boundary between lines means nothing there.

### 4. A few words, or the whole vocabulary?

The seam between boundaries that touch none of the N most frequent words, as a share of the seam of the whole text. And how much of the seam the ten most frequent words carry (in parentheses how many boundaries they touch).

| text | without the 10 most frequent | without 50 | without 200 | the ten most frequent carry |
|---|---|---|---|---|
| manuscript B | 84% | **69%** | 63% | 48% (they touch 39%) |
| manuscript A | 111% | 82% | 61% | 30% (37%) |
| hands 1 / 2 / 3 | 109 / 77 / 83% | 80 / 66 / 69% | 65 / 53 / 69% | 33 / 57 / 47% |
| Amharic | 89% | 67% | 55% | 27% (18%) |
| Ge'ez (three works) | 82 to 101% | 65 to 96% | 56 to 82% | 18 to 35% |
| Maltese (two works) | 98 / 100% | 101 / 106% | 75 / 52% | 41% (40%) |
| Sardinian | 75% | **41%** | 34% | 61% (48%) |
| Tagalog | 91% | **49%** | 33% | 73% (71%) |
| Welsh (three works) | 36 to 60% | **33 to 45%** | 24 to 36% | 78 to 84% (56 to 64%) |

- **Welsh, Sardinian and Tagalog have the seam concentrated in frequent words.** Without the fifty most frequent 33 to 49% of it remains. In the manuscript 69% (by hand 66 to 80%), and even among boundaries where none of the two hundred most frequent words meet, 53 to 69% holds.
- **Maltese and Ethiopic script are spread like the manuscript,** each for a different reason: in Maltese it is one grammatical boundary (article and noun) across all nouns, in Ethiopic script a property of the sign.
- A second measure of the same that the system already had: how many times better the last sign predicts the beginning of the next word than the whole previous word. Manuscript 1.38; Amharic 1.27 and Ge'ez 1.50 (in the range of the manuscript); Maltese 0.61, Sardinian 0.59, Tagalog 0.53, Welsh 0.43.

### Together

| | which side | depth (second / first) | end of line | spread | same thing? |
|---|---|---|---|---|---|
| **manuscript B** | weakly both; by the project's split the beginning | 11% | broken (−0.002) | over the vocabulary (without 50: 69%) | |
| Welsh | both, triggered by the word | 102 to 144% | holds by a half; broken at a full stop | in a few little words (82%) | no |
| Maltese | end (article) | 52 to 71% | –; broken at a full stop | over nouns, but only for the article with a hyphen | no |
| Sardinian | end (*e*/*ed*, *chi*/*ch'*) and formulas | 78% | holds by a half | in frequent words (without 50: 41%) | no |
| Tagalog | beginning (*'t*, *'y*) and end | 69% | –; broken at a full stop | in frequent words (without 50: 49%) | no |
| Amharic | none | 92% | –; at a full stop a half | over the vocabulary | no: a property of the script |
| Ge'ez | none | 57 to 72% | –; broken at a full stop | over the vocabulary | no: a property of the script |

None of the six agrees with the manuscript in all four. In depth none agrees.

## Measure by measure

The manuscript against each of the six in both directions (`metrics.similar`): how many of the 36 measures of the text fall into the range of the manuscript, and how many measures of the manuscript into the range of the text (the text and its two halves). Yardstick: a homogeneous sample of the manuscript against itself 35 to 36; another part of the manuscript 23 to 26; form A against B 24.

| text | form | in range B | B in its range | in range A | A in its range |
|---|---|---|---|---|---|
| Amharic | as it is / glued | 8 / 5 | 11 / 9 | 8 / 3 | 14 / 7 |
| Ge'ez | as it is / glued | 5 / 4 | 7 / 6 | 7 / 3 | 6 / 3 |
| Maltese | as it is / glued / divided | 10 / 3 / 2 | 6 / 5 / 5 | 7 / 2 / 4 | 8 / 3 / 2 |
| Sardinian | as it is / glued / divided | 11 / 11 / 5 | 9 / 6 / 6 | 5 / 8 / 5 | 2 / 7 / 5 |
| Tagalog | as it is / glued / divided | 12 / 11 / 5 | 8 / 8 / 4 | 6 / 9 / 9 | 2 / 8 / 7 |
| Welsh | as it is / glued / divided | 10 / 5 / 4 | 7 / 6 / 5 | 8 / 7 / 4 | 2 / 8 / 4 |
| *without a seam:* Early New High German (Rationale) | as it is | 13 | 8 | | |
| *without a seam:* Judeo-Castilian (Isaiah) | as it is | 11 | 9 | | |
| *without a seam:* Franco-Italian (Pampelune) | as it is | 11 | 8 | | |

"Glued" is a text from which spaces are left out by the habit of the manuscript, "divided" a glued text cut again (Latin script only; against the manuscript after the careful cut).

- **Closest are Tagalog and Sardinian** (12 and 11 measures in range B; both directions together 20), Amharic 19.
- **They are no closer than languages without a seam.** The nearest text without a seam, the German translation Rationale, has 13 measures in range B and in both directions 21. Among the 83 texts the six stand at the 2nd, 9th, 13th, 16th, 32nd and 61st place. A seam does not bring a language closer to the manuscript by more than what it adds itself as a measure (the seam is counted in three of the 36 measures).
- **In all six** only three measures fit: the seam, the seam inside a line (the same thing measured a second time) and clusters of frequent words (those have in range 79 texts of 83).
- **For Amharic in addition** fit the spread of word length (both measures), the last sign against a word, a word every other one and the share of words written once. The spread and the last sign against a word are a matter of the script: after transcription into sounds Amharic has a ratio 0.44 or 0.18 instead of 1.27 and Ge'ez 0.46 or 0.36 instead of 1.49. For the Latin-script four mainly the size of the vocabulary and word length fit.
- Second works: Genesis 5, Exodus 4, Maltese Wikipedia 6, Mabinogion in modern orthography 8, Brut 10.

The whole table of 36 measures with values is in the printout (section MEASURES).

## What stays different

**Word linkage** (what the previous word says about the next beyond its first and last sign). Manuscript B 0.0045 bits, upper limit of the range 0.0073.

| text | as it is | glued | divided | remains after gluing | after dividing | how many times above the limit of the manuscript |
|---|---|---|---|---|---|---|
| Amharic | 0.299 | 0.206 | – | 69% | – | 41 times |
| Ge'ez | 0.139 | 0.089 | – | 64% | – | 19 times |
| Maltese | 0.187 | 0.146 | 0.184 | 78% | 98% | 26 times |
| Sardinian | 0.445 | 0.354 | 0.401 | 80% | 90% | 61 times |
| Tagalog | 0.432 | 0.315 | 0.389 | 73% | 90% | 59 times |
| Welsh | 0.195 | 0.141 | 0.165 | 73% | 85% | 27 times |
| all 83 texts, median | 0.302 | | | 71% | 94% (70 texts) | |

- None loses it more easily than other languages: in the order "how much remains after gluing" the six stand among 83 texts at the 22nd to 74th place. After dividing the Latin-script four are 4 to 9 times above the upper limit of the divided manuscript.
- **All six keep outside the range of the manuscript 15 measures of 36,** of which 7 of the 25 measures that are not tailored to the signs of the manuscript: bits per sign (2.80 to 3.93 against 1.89), firmness of the positions of signs (0.60 to 0.68 against 0.80), word linkage, own repeated words of a section (0.21 to 0.70 against 0.016), words bound to a section (1.44 to 1.78 against 1.10), the seam across the end of a line and words written once at the beginning of a line. The last two say nothing for languages: a language is just poured into the lines of the manuscript, the real lines are measured above.

## What is measured and what I infer

**Measured** (printout, check by shuffled words, for four languages a second work):

- which sign pairs and which word pairs carry the seam; how much of the seam remains without the listed words and without the N most frequent;
- the Maltese seam sits on boundaries with a hyphen (1.35 against 0.11 bits), in two texts;
- Amharic and Ge'ez lose the seam and the narrow spread of word length after transcription into sounds, in four texts and two readings of the sixth order;
- a syllabic notation raises the seam for 68 texts of 70 and for 66 beyond the range of the manuscript;
- depth, breaks at punctuation and at lines, concentration and the direction test, the manuscript and languages by the same function;
- the counts of measures in both directions and word linkage in three forms.

**From knowledge of the languages, not measured:** the selection of Welsh words that trigger mutation and of Maltese forms of the article; the meanings of words in the examples; that *'t* and *'y* are short forms of *at* and *ay* (in the text one sees only that they stand after a vowel and with an apostrophe).

**Chosen only after looking at the data:** the Sardinian sets of words, the Tagalog *t, y, at, ay*.

**A consideration:** that the seam of the manuscript may arise the same way as with a syllabic script, that is by an edge piece of a word carrying a lot about the word.

**Limits:**

- One text per language, for Sardinian and Tagalog without a second work. What I say about a language holds for that text. Three of the six texts are bibles, one a law code full of formulas, two Maltese ones are sentences without context.
- Reading of words: clitics separated by a hyphen or an apostrophe are counted as words. For Maltese this produces the seam, for Tagalog and Welsh it adds to it.
- The direction test with a general split (first or last sign) does not fit the manuscript; the project's split in turn cannot be used on languages. The comparison of direction is therefore the weakest of the four.
- Bits depend on the number of signs of the script. The seam as a share of the entropy of the first sign of a word: manuscript B 8.0% (A 4.4%), the six 4.8 to 6.8%, second works up to 7.0%. In this recomputation B is above all six, but the difference is small.
- The lines of the Welsh and Sardinian texts are lines of the edition or the source and they break words; the seam across them is therefore rather underestimated.
- The syllabification is coarse (it divides at the vowels `aeiouy`) and gives closed syllables, thus many more distinct signs than Ethiopic script.
