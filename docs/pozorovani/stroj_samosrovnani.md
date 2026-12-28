# A machine that aligns itself: a table row by the last sign on the page

> !! **The seam falls out of the procedure by itself, the rest only partly, and the order of speech the procedure does not hide.** A cipher in which the table row for the next word is taken from the last sign of the word just written and the line of writing starts from rest gives a seam inside the line (0.34 to 0.36 bits; manuscript 0.24) and after splitting fused words it has it in the manuscript range in 9 texts of 10. The scribe watches nothing in it and the reader reads word by word. The best variant (P4) has in the manuscript range 19 / 16 / 21 / 23 measures of 36 in four corpora; the chain with a stop O2 has 10 / 11 / 7 / 9, the page S1 15 / 15 / 15 / 14, the instruction for the scribe 25 / 25 / 29 / 30 (these three from the second run of the machine measurement, 5 Oct). It does not fall out by itself: the share of words written once (41 to 52 % against 65 %), the preference of endings by sheets, the word returning every other one, and above all the order of speech, which is visible in the write-up (word linkage 1.2 bits against 0.005). The order is hidden only by writing the line in a skipping order by a strip (0.04 bits, still above the range).

*Observation, 5 Oct 2026. RemoteFox's task: build and measure a procedure of writing in which the regularities of the manuscript arise by themselves, without the scribe watching them ([requirements from practice](../archiv/SIFRA_2026-10-13.md#provedeni)). Script `scripts/archive/machines_selfsync.py`, printout `data/results/2026-10-05_machines_selfsync/machines_selfsync_run.txt`. Measured by the [measurement system](../distributed/system.md) (36 measures, four corpora, ranges from halves of language B), comparison with the [results of the other machines](../distributed/korpusy/vysledky_stroju.md).*

**The second round (5 Oct at night)** tried to get from the procedure the start of a line, the preference of endings by sheets and the words written once; it is [at the end](#second-round). In brief: the start of a line works only partly (70 % against 88 %), the preference of endings is given exactly by a page of the list per sheet (176 mbit against 169), but at the price of the head of the dictionary, and words once nothing raises above 57 %.

## In brief

- **The idea:** the table row for the next word is determined by the last sign of the word that already stands on the page. No hidden state. At the start of a line of writing it begins from a fixed position.
- **What falls out of it by itself:** the seam inside a line; the null across the end of a line (when the text itself does not continue across the end); that the last sign predicts the start of the next word better than the whole word; more different words; an error damages 1.06 units.
- **What came out differently from what I expected:** a disc that turns whole words (D1) gives no seam at all (0.012 bits). The seam arises only when the start of the word itself changes by line. That fits the measurement that the start goes mainly with its core and with the previous ending only weakly (`docs/FACTS.md` D19).
- **Why O2 and O10 fail:** not on the seam and not on the frequencies of cores, but on two things. The circles of seventeen can do 867 words (dictionary, words once, length of a word) and the chain turns both circles by a whole position, which flattens all frequencies (the ten most frequent words 5.7 % of the text against 23 %) and erases the preference of the sheet.
- **The main brake:** a unit smaller than a word written in the order of speech. The same machine over shuffled units (P1s) has 17 / 17 / 20 / 22 measures, over the text 15 / 14 / 18 / 21.
- **The count of measures is a coarse number.** The stock of forms of the manuscript alone without any procedure (N0) gives 12 / 14 / 14 / 16. The procedure adds 5 to 7 measures, not 20.

## Why O2 and O10 fail

The [chain with a stop](../archiv/hypotezy_agenti/mechanismus.md) is closest to this idea: the state is read from the word just written and at the start of a line it returns to rest. In the second run of the machine measurement (5 Oct) O2 has 10 / 11 / 7 / 9 measures and O10 10 / 10 / 8 / 11. I compared them with machines of the same family that have the same circles and do not have the chain (O1, O3, O6, O9); the numbers are from the stored tables, form "as written".

| measure | manuscript B | O2 | O10 | without the chain (O1, O3, O6, O9) | where it comes from |
|---|---|---|---|---|---|
| different words in 10,000 | 1,807 | 911 | 1,153 | 680 to 1,142 | circles |
| of them once | 65 % | 14 % | 26 % | 14 to 34 % | circles |
| word length | 4.50 | 3.49 | 3.54 | 3.43 to 3.59 | circles |
| bits per sign | 1.89 | 2.27 | 2.31 | 2.10 to 2.21 | circles |
| words outside the pattern | 28 % | 0 % | 1.2 % | 0 to 2.9 % | circles |
| four most frequent cores | 54 % | 46 % | 45 % | 45 to 57 % | in range; after splitting fused words outside (46 % against 59 to 81 %) |
| seam | 0.245 | 0.106 | 0.111 | 0.005 | the chain gives it, but half |
| word linkage | 0.005 | 0.007 | 0.010 | 0.18 to 0.22 | the chain hides the order |
| ten most frequent words | 23 % | 5.7 % | 5.3 % | 8.4 to 19 % | the chain flattens frequencies |
| link of front and back piece | 0.33 | 0.025 | 0.023 | 0.033 to 0.31 | the chain (and circles turned separately) |
| preference of endings (mbit) | 169 | 2.8 | 5.3 | 43 to 228 | the chain erases it |
| sheet → back piece | 0.12 | 0.004 | 0.004 | 0.04 to 0.23 | the chain erases it |
| word every other one | 2.47 | 0.93 | 1.25 | 1.37 to 2.70 | the chain |
| clusters of frequent words | 1.54 | 1.07 | 1.00 | 1.13 to 1.78 | the chain |
| last sign against the word | 1.38 | 2.40 | 2.49 | 0.08 to 0.12 | the chain, overshoots |

What follows:

- **The dictionary and words once are a matter of the circles, not of the chain.** Seventeen front pieces, three counts of `e` and seventeen back pieces are at most 867 words, and syllables are composed over each other into seventeen positions. Machines without the chain fail on it the same.
- **It is not the frequencies of cores.** O2 has four cores in range (46 %); outside they fall only against the split manuscript.
- **A chain of the form "turn both circles by the position of the word just written" is too strong a state.** The circle of front pieces is turned by the position of the back piece and vice versa, i.e. by a number that is almost uniform. Every piece then comes out almost equally often. Thereby the heavy head of the dictionary, the link of pieces, the preference of the sheet and the clusters disappear. The order of speech it hides, but at the price of everything else.
- **The seam is half,** because the state is the position of a whole piece and the last sign shows only a part of it.

Adjustments that follow from this and that the machines below try:

1. Instead of circles of seventeen the whole stock of forms, sorted by frequency.
2. The state only from the last sign (six rows), not from the position of both pieces.
3. The state may move only the start of a word. The rest of the word carries the unit of input unchanged, so the frequencies stay.
4. The order of speech must be hidden differently than by a state (a strip, P3).

## Variants

All write over the same ten texts (Albanian, Breton, Middle French, Judaeo-Spanish, Lithuanian, Middle Dutch, Occitan, Quechua, Tagalog, Vietnamese; every fifth language group of the family of ciphers), 20,000 words, a line of 7 to 12 units, a paragraph of 3 to 8 lines.

**What each machine takes from the manuscript** (language B, the text of paragraphs as written, free forms merged):

- a list of words (N0, D1) or of word bodies (the others) sorted by frequency; a body is a word without a start, i.e. core and ending. There are 3,729 words, 2,667 bodies;
- which starts stand before a body that begins with a given sign (share above 5 %): before `k` these are `qo`, `o`, nothing, `y`; before `ch` nothing; before `a` nothing, `d`, `s`; before `l` nothing, `o`, `qo`; before `r` nothing, `o`;
- which last signs are frequent enough to have their own row (above 10 %): `y`, `n`, `l`, `r`.

**What it does not take:** any table "what after what". The row in which a word is written is determined by the text written so far; the unit is determined by the input. Units are assigned to forms by the rank of frequency in the given text. The order of rows (`y`, `n`, `l`, `r`, another sign, start of a line = a turn by 0 to 5 places) is arbitrary and I did not tune it.

| machine | unit | what the table row does | in addition |
|---|---|---|---|
| N0 | syllable | nothing (one table) | the base: what the stock of forms gives alone |
| D1 | syllable | turns the whole list of words by 0 to 5 places | disc of words |
| P1 | syllable | turns the circle of starts; the body stays | one place further when the syllable begins a word of the text |
| P1x | syllable | as P1 | without a return to rest at the start of a line (check) |
| P2 | syllable | as P1 | habit: a word of one or two signs is in half of the cases written without a space to the next |
| L1 | pair of letters | as P1 | |
| M2 | the 200 most frequent words whole, the rest by syllables | as P1 | habit as P2 |
| W2 | every word has a codeword (2,592 codewords, the rest is omitted) | as P1 | habit as P2 |
| P3 | syllable | as P1 | the line is written in a skipping order by a strip |
| P4 | syllable | as P1 | strip and habit as P2 |
| P1s | syllable, input shuffled | as P1 | check: the table remains, not the text |

### P1 in detail

**Aid.** A list of syllables with the body of a word for each (median 1,780 rows; a period nomenclator had hundreds of entries, this is a few pages) and a small table of circles: twelve columns by the first sign of the body, six rows by the last sign on the page.

**Procedure, four steps per word:**

1. Look at the last sign of the word you have just written. It gives the row (`y`, `n`, `l`, `r`, anything else; at the start of a line of writing a fixed sixth row).
2. Find the syllable in the list and take its body.
3. In the table of circles find the column by the first sign of the body and in it the start on your row. If the syllable begins a word of the text, take the start one place further.
4. Write the start and the body.

**Example** (a table from the Latin herbal Egerton 747):

```
aqua vite bis in die  ->  kedy lky okeol y chekey chedy cheekeey
   a     start of a line, begins a word   body kedy,     circle qo o - y, place 5+1 -> nothing   kedy
   qua   after y, inside a word           body lky,      circle - o qo,   place 0   -> nothing   lky
   vi    after y, begins a word           body keol,     circle qo o - y, place 0+1 -> o         okeol
   te    after l, inside a word           body y,        circle - d,      place 2   -> nothing   y
   bis   after y, begins a word           body chekey,   circle only nothing                     chekey
   in    after y, begins a word           body chedy,    circle only nothing                     chedy
   die   after y, begins a word           body cheekeey, circle only nothing                     cheekeey
```

The same syllable `a` is written after `y` as `qokedy` or `okedy`, after `n` as `okedy` or `kedy`, after `l` as `kedy` or `ykedy`. That is "several spellings of the same unit", only the scribe does not choose among them: the page chooses.

**Reading back.** The reader has the same list sorted by bodies. The sign before the word tells him the row, the body the syllable, the place of the start in the circle whether the syllable begins a word. He needs to write nothing and does not need to read from the start of a line: the table row for any word he sees on the page.

**Writing in a skipping order (P3).** A strip with numbers says in which order the units of a line are taken: every fourth, then the same from the second, from the third, from the fourth. It is still written left to right. The reader lays the same strip over the line and reads in the order of the numbers; he can, because the table row for every word tells him the sign before it. I did not try this with people.

## Výsledky

The count of measures in the range of language B of 36, by medians over ten texts. In parentheses the lowest and highest count for a single text. The rows O2, O10, S1, Naibbe, instruction for the scribe and shuffled letters are from the second run of the machine measurement (5 Oct).

| machine | as written | cleaned | carefully split | freely split |
|---|---|---|---|---|
| N0 stock without a state | 12 (6 to 17) | 14 (4 to 16) | 14 (8 to 17) | 16 (10 to 18) |
| D1 disc of words | 16 (6 to 16) | 16 (7 to 16) | 16 (11 to 18) | 16 (10 to 18) |
| P1 circle of starts | 15 (11 to 17) | 14 (10 to 17) | 18 (13 to 18) | 21 (13 to 21) |
| P1x without return to rest | 14 (9 to 16) | 13 (8 to 16) | 17 (12 to 18) | 19 (13 to 20) |
| P2 with the habit of fusing | 16 (11 to 17) | 14 (10 to 16) | 17 (13 to 19) | 22 (16 to 21) |
| L1 pairs of letters | 10 (8 to 14) | 12 (7 to 15) | 13 (10 to 17) | 16 (10 to 18) |
| M2 nomenclator of 200 words | 12 (11 to 17) | 11 (9 to 17) | 17 (12 to 18) | 18 (14 to 21) |
| W2 codeword for every word | 11 (6 to 18) | 9 (6 to 18) | 11 (8 to 16) | 13 (11 to 17) |
| P3 strip | 17 (11 to 19) | 15 (12 to 17) | 20 (16 to 20) | 23 (15 to 23) |
| **P4 strip and habit of fusing** | **19** (13 to 21) | **16** (12 to 21) | **21** (15 to 21) | **23** (17 to 24) |
| P1s check, shuffled input | 17 (13 to 19) | 17 (13 to 21) | 20 (17 to 22) | 22 (18 to 24) |
| O2 chain with a stop | 10 | 11 | 7 | 9 |
| O10 chain and habits of the edges | 10 | 10 | 8 | 11 |
| S1 page with a list of words | 15 | 15 | 15 | 14 |
| Naibbe | 19 | 18 | 16 | 17 |
| instruction for the scribe | 25 | 25 | 29 | 30 |
| check: shuffled letters | 9 | 11 | 16 | 17 |

The measures in question, in the form "as written" (medians; in bold in the range of B):

| measure | manuscript B | range | N0 | D1 | P1 | P1x | P2 | M2 | W2 | P3 | P4 | P1s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| seam (bits) | 0.245 | 0.221 to 0.277 | 0.021 | 0.012 | 0.355 | 0.356 | 0.349 | 0.392 | 0.724 | 0.346 | 0.336 | 0.337 |
| link across a space | 0.239 | 0.214 to 0.289 | 0.038 | 0.024 | **0.287** | 0.377 | **0.282** | 0.298 | 0.553 | **0.262** | **0.247** | **0.262** |
| seam inside a line (mbit) | 247 | 227 to 275 | 21 | 12 | 355 | 356 | 349 | 392 | 725 | 346 | 337 | 337 |
| last sign against the word | 1.38 | 0.96 to 1.83 | 0.12 | 0.23 | **1.32** | **1.26** | **1.40** | **1.57** | 2.59 | 2.68 | 2.79 | 2.71 |
| seam across the end of a line (mbit) | 4.9 | −4.0 to 18.1 | 18.5 | **9.0** | 31.3 | 337 | 34.4 | **12.9** | **11.7** | **1.9** | **5.1** | **0.4** |
| different words in 10,000 | 1,807 | 1,344 to 2,733 | 923 | 854 | **1,471** | **1,417** | **1,751** | **2,036** | **2,658** | **1,580** | **1,934** | **1,762** |
| of them once | 65 % | 62 to 70 % | 35 % | 24 % | 41 % | 40 % | 48 % | 46 % | 60 % | 43 % | 52 % | 44 % |
| once of all words | 10.5 % | 5.2 to 21 % | 2.0 % | 1.2 % | 3.9 % | 3.7 % | **5.7 %** | **6.4 %** | **10.3 %** | 4.4 % | **7.1 %** | 4.6 % |
| four most frequent cores | 54 % | 38 to 67 % | **58 %** | **57 %** | **43 %** | **43 %** | **40 %** | 33 % | **39 %** | **42 %** | **40 %** | **42 %** |
| word linkage (bits) | 0.005 | up to 0.007 | 1.12 | 0.38 | 1.19 | 1.25 | 1.10 | 0.95 | 0.51 | 0.039 | 0.036 | **0.005** |
| once: start of a line | 2.43 | 2.10 to 2.60 | 1.00 | 1.20 | 1.54 | 1.00 | 1.63 | 1.75 | 1.61 | 1.17 | 1.23 | 1.13 |
| own repeated words | 0.016 | up to 0.099 | **0.063** | **0.052** | 0.101 | 0.101 | 0.133 | 0.110 | 0.295 | 0.108 | **0.097** | **0.005** |
| words tied to a section | 1.10 | 1.03 to 1.18 | 1.25 | **1.13** | 1.25 | 1.25 | 1.26 | 1.35 | 1.44 | 1.25 | 1.25 | 1.00 |

The same against the carefully split manuscript:

| measure | manuscript B | range | N0 | P1 | P2 | P3 | P4 | P1s |
|---|---|---|---|---|---|---|---|---|
| seam (bits) | 0.352 | 0.293 to 0.425 | 0.115 | **0.380** | **0.382** | **0.371** | **0.371** | **0.372** |
| last sign against the word | 1.17 | 0.87 to 1.41 | 0.52 | **1.08** | **1.10** | **1.37** | **1.38** | **1.36** |
| seam across the end of a line (mbit) | 7.9 | −24 to 28 | **19.4** | **26.4** | 30.0 | **1.2** | **5.0** | **1.6** |
| of them once | 62 % | 59 to 65 % | 32 % | 39 % | 45 % | 42 % | 49 % | 43 % |
| word linkage (bits) | 0.031 | 0.006 to 0.044 | 0.75 | 0.72 | 0.71 | 0.083 | 0.084 | 0.050 |
| four most frequent cores | 70 % | 59 to 81 % | **73 %** | **64 %** | **63 %** | **64 %** | **63 %** | **64 %** |

Reading back and the price (medians over texts; one sign damaged in every fiftieth word):

| machine | letters of input returned | word boundaries returned | units lost per damaged sign | signs per letter of input | table rows |
|---|---|---|---|---|---|
| N0 | 100 % | 0 % | 1.00 | 1.66 | 1,780 |
| D1 | 100 % | 0 % | 1.22 | 1.65 | 1,780 |
| P1, P1x, P3 | 100 % | 73 % | 1.06 to 1.07 | 1.72 | 1,780 |
| P2 | 98.7 % | 71 % | 1.06 | 1.72 | 1,780 |
| L1 | 100 % | 73 % | 1.08 | 2.32 | 350 |
| M2 | 99.1 % | 71 % | 1.06 | 1.57 | 1,948 |
| W2 | 89.4 % | 69 % | 1.04 | 0.99 | 2,592 |
| P4 | 96.6 % | 70 % | 1.27 | 1.72 | 1,780 |

- Word boundaries are not returned for bodies before which stands only one start (mainly `ch`).
- For W2 5.7 % of units are missing: words for which no body was left in the stock.
- For P4 a fused word that cannot be split shifts the whole line on the strip.

## What of the manuscript falls out of the procedure by itself and what not

**Falls out by itself:**

- **The seam inside a line.** Without a state 0.021 bits (N0), with a table row by the last sign 0.34 to 0.36. Against the split manuscript it is in range in 9 texts of 10. Against the text as written it is about 1.4 times stronger than the manuscript and not in range; the link across a space without subtracting chance is in range (0.25 to 0.29).
- **The seam is a matter of the start of a word, not of the whole word.** A disc that turns the whole list of words (D1) gives 0.012 bits: the first signs of all rows of the table are still the same mixture. I expected the opposite beforehand.
- **The null across the end of a line is a matter of the return to rest.** Without it 337 mbit (P1x), with it 31 (P1). Those 31 are not a seam but text: syllables continue across the end of a line and carry by themselves 18.5 mbit even without a state (N0). When the order of the text is not visible, it is null (P3 1.9; P1s 0.4).
- **The last sign predicts the next start better than the whole word.** P1 1.32 times as written (manuscript 1.38). For machines without the order of speech (P3, P4, P1s) it overshoots against the written manuscript (2.7 times), against the split one it fits (1.37 times against 1.17).
- **The dictionary grows.** N0 923 different words in 10,000, P1 1,471, with the habit of fusing 1,751, with strip and habit 1,934; manuscript 1,807.
- **An error damages one word.** 1.06 units per damaged sign; two only when the last sign is damaged.
- **The first word of a line differs from the inside.** Only the size and direction do not fit: for P1 a start or a gallows has 53 % of first words and 62 % of inner ones, in the manuscript 88 % and 59 %. The direction determines which position the rest has; there are six possibilities and I tried one. The second word of a line does not differ in the machine (62 %), in the manuscript it does (48 %).
- **A word written once stands more often at the start of a line.** 1.5 to 1.6 times (P1, P2), manuscript 2.4 times; without a state 1.0 times. The direction fits, the size not.

**Falls out of the stock of forms, not of the procedure** (N0 has it too): bits per sign, firmness of positions, word length and its spread, four most frequent cores, words outside the pattern, the link of front and back piece.

**Falls out of the text, not of the procedure:** clusters of frequent words against the text as written (1.13 to 1.23; in range in 7 to 9 texts of 10; shuffled input 0.96 and in none). Against split corpora not any more.

**Does not fall out:**

- **The order of speech.** Word linkage 1.19 bits (manuscript 0.005), repeated pairs 3.5 times (manuscript 1.24 times). A table row by the last sign does not hide the order, because the body of the word carries the unit unchanged. The strip pulls it down to 0.039 and the repeated pairs into range (1.49 times), but the linkage stays five times above the upper edge of the range.
- **The share of words written once.** 41 % (P1), 48 % (P2), 52 % (P4) against 65 %. Closer is only the codeword for every word (W2, 60 %), which fails on almost everything else.
- **The preference of endings by sheets** (35 to 37 mbit against 169; in range in no text) and sheet → back piece (0.03 against 0.12). What is there is carried by the text; shuffled input has zero.
- **A word every other one** (0.7 to 1.0 against 2.5).
- **`qok` after `-y` and `ok` after `-n`** (0.36 and 0.37 against 0.59 and 0.74). This is a matter of the order of table rows, which I chose without looking; another order would shift it. So it is neither a finding against nor for.
- **Ending → next core.** With the order of speech 0.25 (too much), without it 0.013 (too little); manuscript 0.082.
- **Topic.** Text over real speech holds words at its section more than the manuscript (1.25 times against 1.10 times; own repeated words 0.10 against 0.016).

## Predictions

Written in the header of the script. The first try (two texts, only seam, dictionary and linkage) showed that the first prediction was wrong; the others are written after it and before the full run. By seam and dictionary I thus selected the design and they are not independent tests.

| prediction | came out |
|---|---|
| any table with rows gives a seam (D1 0.15 to 0.6) | **no:** 0.012 |
| P1 seam 0.28 to 0.40, across the end of a line 10 to 50 mbit, P1x above 100 | yes: 0.355; 31; 337 |
| P1 13 to 21 measures | yes: 14 to 21 |
| N0 9 to 13 measures | partly: 12 to 16 |
| P2 5 to 10 points more words once than P1 | yes: 48 % against 41 % |
| W2 55 to 62 % words once, seam above P1 | yes: 60 %; 0.72 |
| word linkage above the text 0.3 to 1.2, P1s in range | nearly: 0.38 to 1.38; P1s 0.005 |
| P3 and P4 linkage 0.01 to 0.1, repeated pairs in range, 16 to 20 measures as written and 19 to 23 after the cut | yes: 0.039 and 0.036; 1.49 times; 17 and 19; 20 to 23 |
| the first word of a line has a start more often than the inside | **no:** 53 % against 62 %, the other way round |
| preference of the sheet, clusters and a word every other one will not come out | preference and word every other one no; clusters against the written text came out of the text by themselves |
| reading back 100 % without fusing, 97 to 99 % with it, error 1.0 to 1.3 units | yes; P4 96.6 % |

## Second round

Three things that the best machine of the first round (P4) lacks, tried as a side effect of the procedure, not as an extra rule. All variants stand on P4 (circle of starts by the last sign, strip, habit of fusing). Printout `data/results/2026-10-05_machines_selfsync/machines_selfsync_run2.txt` (two calls of the script in a row: P4 to P11 and P12 to P14), the same ten texts.

**Measured against new tables.** During the second round `scripts/metrics.py` changed after the second review: the dictionary is counted on 9,000 words instead of 10,000 (the ranges of two dictionary measures shifted, the other 34 are the same). P4 has against the new tables the same 19 / 16 / 21 / 23 measures as in the first round. How to read that scale: a sample of the same text (every second page of language B) has 36 measures of 36, another part of the manuscript (another hand and section) 21 to 28. The comparison rows of the other machines were being remeasured at that time, so in the printout they are from an older run (`machines_unmerged_*`).

| machine | what it has in addition to P4 | what it takes from the manuscript in addition |
|---|---|---|
| P5 | the line of writing begins in the table row after which there are most starts (no row of its own for rest) | nothing |
| P6 | rest is a row of its own, in which the circle has no empty place, so every body gets a start | rarer starts before a body (above 1 %): before `ch` these are `d`, `y`; before `k` `qo`, `o`, `y`; before `a` `d`, `s`, `o` |
| P7 | every unit has three spellings (the same core, ending 0, 1, 2 places further in the order of frequency); the scribe has per sheet (30 lines) one page of the list with one of them | the order of sixteen endings by frequency |
| P8 | the same spellings; the scribe keeps a favourite for every unit and changes it once in 50 uses | the same |
| P9 | P6 and P7 | both |
| P10 | the same spellings; the scribe writes the first and in one use of twenty takes another | as P7 |
| P11 | P6 and P10 | both |
| P12 | three spellings only for the most frequent units (how many bodies remain in the stock), the spelling is a whole body from the stock (period homophones); a page per sheet | nothing |
| P13 | spellings as P12; the first and occasionally another | nothing |
| P14 | P6 and P12 | as P6 |

Reading back stays: the reader knows all spellings of the same unit.

### Results of the second round

Medians over ten texts; measures from the form "as written", the count of measures in four corpora.

| machine | measures of 36 | first word with a start / second / inside | once: start of a line | preference of endings (mbit) | sheet → back piece | clusters of frequent words | of different words once | different words in 9,000 | four cores | own repeated words | words tied to a section | letters back |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| manuscript B | | 88 / 48 / 59 % | 2.43 | 169 | 0.123 | 1.54 | 65.8 % | 1,732 | 54 % | 0.016 | 1.10 | |
| range | | | 2.10 to 2.60 | 76 to 224 | 0.039 to 0.165 | 1.07 to 1.89 | 62.5 to 69.5 % | 1,257 to 2,682 | 38 to 67 % | up to 0.099 | 1.03 to 1.18 | |
| P4 | 19 / 16 / 21 / 23 | 54 / 62 / 63 % | 1.23 | 36 | 0.031 | 1.13 | 52.5 % | 1,833 | 40 % | 0.097 | 1.25 | 96.6 % |
| P5 | 19 / 15 / 21 / 23 | 70 / 63 / 62 % | 0.82 | 36 | 0.031 | 1.12 | 52.1 % | 1,758 | 40 % | 0.090 | 1.25 | 96.8 % |
| P6 | 19 / 15 / 21 / 23 | 100 / 63 / 62 % | 1.22 | 35 | 0.030 | 1.16 | 52.7 % | 1,858 | 40 % | 0.088 | 1.24 | 97.0 % |
| P7 | 10 / 9 / 16 / 16 | 55 / 61 / 61 % | 1.32 | **176** | 0.168 | 2.54 | 56.9 % | 2,927 | 25 % | 0.259 | 1.38 | 97.5 % |
| P8 | 13 / 12 / 17 / 15 | 56 / 61 / 61 % | 1.29 | **78** | **0.062** | **1.32** | 50.3 % | 2,032 | 25 % | 0.113 | 1.20 | 97.1 % |
| P9 | 10 / 10 / 15 / 15 | 100 / 61 / 61 % | 1.29 | **178** | 0.176 | 2.49 | 57.4 % | 2,987 | 25 % | 0.246 | 1.37 | 97.9 % |
| P10 | 12 / 10 / 18 / 17 | 54 / 61 / 61 % | 1.14 | 30 | 0.030 | 1.15 | 54.5 % | 2,018 | 26 % | 0.106 | 1.25 | 98.0 % |
| P11 | 13 / 10 / 15 / 17 | 100 / 60 / 61 % | 1.32 | 27 | 0.029 | 1.15 | 54.9 % | 2,091 | 26 % | 0.088 | 1.25 | 98.1 % |
| P12 | 12 / 9 / 16 / 12 | 54 / 63 / 62 % | 1.36 | 69 | **0.067** | 2.33 | 53.5 % | 2,592 | 26 % | 0.131 | 1.28 | 98.0 % |
| P13 | 14 / 12 / 16 / 18 | 54 / 60 / 60 % | 1.24 | 30 | 0.031 | 1.16 | 53.4 % | 1,931 | 30 % | 0.088 | 1.20 | 98.9 % |
| P14 | 12 / 9 / 16 / 13 | 100 / 61 / 62 % | 1.34 | 72 | **0.062** | 2.44 | 52.8 % | 2,650 | 26 % | 0.158 | 1.30 | 98.5 % |

In bold are the values of the three sheet measures that are in the range of the manuscript. One damaged sign costs 1.23 to 1.31 units as for P4.

Edges of a line, by the same function on the manuscript and on the machines (lines of at least five words):

| | first word written once | last once | inside once | last ends in `m` | inside in `m` | last ends in `y` | inside in `y` |
|---|---|---|---|---|---|---|---|
| manuscript B | 19.3 % | 20.3 % | 8.1 % | 18.6 % | 0.6 % | 42 % | 46 % |
| P4 | 8.6 % | 7.1 % | 6.9 % | 2.5 % | 2.9 % | 44.5 % | 45.6 % |
| P5 | 5.6 % | 7.1 % | 7.0 % | 2.6 % | 2.9 % | 45.0 % | 45.5 % |
| P6 | 8.4 % | 7.2 % | 7.1 % | 2.7 % | 2.9 % | 44.8 % | 45.8 % |
| P7 | 15.1 % | 12.5 % | 11.6 % | 3.8 % | 3.7 % | 43.4 % | 43.9 % |

### 1. Start and end of a line

- **Rest as an ordinary table row (P5) gives the direction, not the size.** The first word has a start or a gallows in 70 % of cases against 62 % inside; manuscript 88 % against 59 %. More cannot be got from it: a quarter of words has a body on `ch`, before which in an ordinary circle there is no start.
- **Rest that offers a start to every body (P6) gives 100 %,** i.e. more than the manuscript. That is no longer a side effect: it is a table row built so as to give a start, and it takes from the manuscript rare starts in addition. The scribe watches nothing in it, but somebody had to write the table like that.
- **The second word of a line does not fall out.** For all variants it has a start as often as a word inside (61 to 63 %); in the manuscript 48 % against 59 % (A27). The second word is written in the table row by the end of the first word and the end of the first word does not differ from others.
- **A word written once at the start of a line does not fall out.** The ratio against the inside 0.82 (P5) and 1.22 (P6) against 2.43. The first word is written once in 5.6 to 8.6 % of cases, inside in 7 %; manuscript 19 % against 8 %. Forms from the rest row largely coincide with forms from other rows, so they are not rare.
- **The end of a line: the machine does nothing there and it is visible.** The last word ends in `m` in 2.5 % of cases as inside (manuscript 18.6 % against 0.6 %) and is written once as often as a word inside (manuscript 20 % against 8 %, A29). The end of a line does not fall out of this procedure; in the manuscript something is done to a word at the end of a line (A28).
- **The count of measures did not move** (19 / 15 / 21 / 23): the set of measures hardly sees the start of a line.

### 2. The preference of endings by sheets

- **A page of the list per sheet (P7) gives it exactly.** The preference of endings 176 mbit (manuscript 169), in range in all ten texts and in all four corpora. Sheet → back piece 0.168 (manuscript 0.123; just above the range as written, in range after the cut in all texts). In addition came out what I did not expect: **a word returning every other one** 2.53 (manuscript 2.47, in 8 texts of 10), which no variant of the first round had.
- **A favourite spelling that changes slowly (P8) gives it weaker:** 78 mbit (lower edge of the range, in 5 texts of 10), sheet → back piece 0.062 and clusters 1.32 in range in all texts.
- **An occasional other spelling (P10) gives nothing** (30 mbit).
- **The price is the head of the dictionary, for all variants with more spellings.** The four most frequent cores fall from 40 to 25 to 30 % (manuscript 54 %), the ten most frequent words from 15 to 8 to 10 % (manuscript 23 %), words outside the pattern rise from 37 to 47 to 56 %, bits per sign from 2.00 to 2.13 to 2.35. For the page of the list per sheet in addition: different words 2,927 (above the range), clusters 2.54 (too much), repeated pairs 3.9 times (manuscript 1.24 times), because inside a sheet the same words are held. The count of measures therefore falls from 19 to 10 to 14.
- **That price is not a flaw of one construction.** I tried two: three endings for one core (P7 to P11), where the common cores `k` and `ch` are used up after five units instead of sixteen, and whole bodies from the stock only for the most frequent units (P12 to P14), where the remaining units get bodies from the end of the list. Both end at 25 to 30 %. The stock of forms of the manuscript has one head; whoever deals it out three times loses it.

### 3. Words written once and the topic

- **More spellings hardly raise the share.** From 52.5 % (P4) to 56.9 % with a page of the list per sheet (P7), 54.5 % with an occasional other spelling (P10), 53.5 % with whole bodies (P12); a favourite spelling lowers it to 50.3 % (P8). Manuscript 65.8 %, range from 62.5 %; in range there is no text of any variant as written.
- **Why:** spellings used equally often produce new common words, not rare ones. And an occasional other spelling repeats for a frequent unit, so it is not written once either.
- **The topic with a page of the list per sheet rises, as threatened.** Own repeated words 0.097 → 0.259 (range up to 0.099), words tied to a section 1.25 → 1.38 (range up to 1.18). That is the same trouble as with the glossary S8: a word that lives only on its sheet looks like a topic. For a favourite spelling (P8) and an occasional other one (P10) the topic does not rise (0.11 and 1.20 to 1.25).

### The order of speech

Not addressed. For P4 to P6 the word linkage remains 0.033 to 0.038 bits against 0.005 (upper edge of the range 0.007), i.e. five times more; with a page of the list per sheet 0.06.

### What of the second round fell out by itself and what not

- **By itself, and well:** the preference of endings, sheet → back piece and the word every other one from a page of the list per sheet. The scribe watches nothing, he just has another page before him.
- **By itself, but only the direction:** the first word of a line has a start more often than the inside, when rest is not a row of its own (70 % against 62 %).
- **Does not fall out:** the second word of a line, a word written once at the edges of a line, `m` and `y` at the end of a line, the share of words written once.
- **Does not go together:** the preference of the sheet from more spellings and the head of the dictionary. The best machine by count of measures therefore stays P4 (or P6 with a start on every first word), not any variant with the preference of the sheet.

### Predictions of the second round

| prediction | came out |
|---|---|
| P5: first word with a start in 65 to 75 %, second as inside | yes: 70 %; 63 % against 62 % |
| P6: first word in 95 to 100 %, second as inside | yes: 100 %; 63 % against 62 % |
| P6: a word once at the start of a line 2 to 4 times more often | **no:** 1.22 times |
| P6: one to two measures more than P4 as written | **no:** the same (19) |
| P7: preference of endings above the range (over 250 mbit) | **no:** 176, in range |
| P7: 8 to 12 points more words once | **no:** by 4.4 points |
| P7: the topic rises outside the range, the ten most frequent words fall | yes: 0.259 and 1.38; 8.1 % |
| P8: preference 40 to 90 mbit, the topic rises less than for P7 | yes: 78; 1.20 |
| P8: the same gain of words once as P7 | **no:** a drop by 2 points |
| the last word of a line does not differ from the inside | yes |
| P10 (after a try on two texts): 58 to 66 % words once, 20 to 35 % more different words | **no:** 54.5 %; by 10 % |
| P12 to P14: four cores as P4 | **no:** 26 to 30 % |
| P12: preference 60 to 150 mbit, 2,300 to 2,900 different words, 50 to 56 % once | yes: 69; 2,592; 53.5 % |
| P13: within two measures of P4 | **no:** 14 against 19 |

## What I am not sure about

- **How much of the result is the stock of forms.** The machines write the forms of the manuscript in its frequencies. N0 without a procedure has 12 to 16 measures and shuffled letters 9 to 17 (second run of the machine measurement, 5 Oct). The difference of P4 against N0 is 7 / 2 / 7 / 7 measures.
- **The size of the seam is not a finding.** It depends on the order of rows and on how much of the input the start carries: when it carries nothing (W2, every unit begins a word), the seam is 0.72. It can thus be tuned anywhere between 0.3 and 0.7 and probably lower. The finding is only that it arises, where it breaks and what carries it.
- **The range from halves is narrow** and the count of measures jumps: for one text 11, for another 19. Ten texts, one seed.
- **The measures of the seam against the written manuscript do not fit in any variant** (0 texts of 10), they fit only against the split one. In split corpora the cut itself adds the seam: a machine without a state has after the cut 0.11 to 0.18.
- **The strip.** Reading in a skipping order thanks to the visible table row I did not verify on people. Step four I chose once; I did not try other steps. Reshuffling words has its own exclusion in `SIFRA.md` (E7, E8, E15), against which I did not measure the strip.
- **The habit of fusing** (a word of up to two signs, in half of the cases) is made up, not measured. The cut uses pieces of the manuscript.
- **The mark "begins a word" in the start of a word** is my choice how to let the start carry input. Another choice gives another seam and another reading of boundaries.
- **Second round: three spellings and the ending "one place further" are one choice.** Two spellings instead of three, or a page that differs only for a part of the units, would cost the head of the dictionary less and give the preference of the sheet weaker; where the balance is I did not look. A sheet has for the machine 30 lines, the measure measures blocks of 100 and 300 words; with another length of the sheet other numbers will come out.
- **Second round: the comparison rows of the other machines are from an older run** (machine texts unmerged, dictionary on 10,000 words). After the remeasurement finishes the script takes them from the new tables by itself.
- **The printout of the second round is from two calls of the script** and the first attempt at it fell in the summary, because the tables changed under it; the values in the document are from a repeated run against the new tables.
- **An independent review did not take place.** By the rules of the project the summary after longer independent work is to go to a review before reading, with the task "look for what is wrong".

## What next

- **The order of speech is the only thing that decides.** It is worth measuring the strip against the reshuffling tests (E7, E8, E15, the period test) and trying steps 3 to 6 and a strip over two lines.
- **The position of rest and the order of rows.** Go through all six positions of rest and see whether some gives the first word of a line a start in 84 % and the second in 39 % at once. If not, the edge of a line does not fall out of this procedure.
- **How much input the start carries.** The manuscript has a seam of 0.24 and the start goes mainly with the core (D19). A machine where the start carries more than one bit of input should have a weaker seam; it can be computed how many bits it would have to be.
- **Words once.** No variant over syllables exceeded 52 %. Try a unit between a syllable and a word (a nomenclator of 500 to 1,000 words) together with the strip.
- **The preference of the sheet.** The second round: a page of the list per sheet gives it (176 mbit), but deals out the head of the dictionary. Try a page that differs from the neighbouring only for a part of the units or only for the rarer, and two spellings instead of three; and measure against H17 whether such a page does not look like a key.
- **The end of a line and the second word.** They do not fall out of the procedure. The end of a line has in the manuscript an intervention of its own (A28); as a habit of the hand it could be added, but that is already an extra rule.
- **Review** of this document and of the script.

## Files

- `scripts/archive/machines_selfsync.py`: machines, reading back, measurement via `scripts/metrics.py`
- `data/results/2026-10-05_machines_selfsync/machines_selfsync_run.txt`: the whole printout of the first round (110 runs, values of all 36 measures, matrices by texts)
- `data/results/2026-10-05_machines_selfsync/machines_selfsync_run2.txt`: the printout of the second round (80 and 30 runs, against the tables from 5 Oct)
- comparison rows: `data/metrics/machines_*.tsv`
