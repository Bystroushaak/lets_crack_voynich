# Bucket corpus: every unit one bucket

*Observation, 6 Oct 2026. RemoteFox's proposal: "If we know that every word is a bucket |beginning|root|ending|, wouldn't it make sense to have a normalisation where we make a corpus that has only this? No word 'a', if it stands alone, it should be merged to the one before or after; and throw out the illustrations and keep only dense text, where it is stable." ([wheel theory file](../../docs/pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out)). Scripts `scripts/corpus.py` (layer `bucket`, checks), `scripts/metrics.py` (form `bucket`, samples of dense text), `scripts/archive/analysis/word_bits.py` (bits of a unit), `scripts/archive/analysis/extreme_corpora.py earn`; outputs `data/corpus/build_run.txt`, `data/results/2026-10-06_word_bits/word_bits_run.txt`, `data/extreme/earn_run.txt`, `data/metrics/tables/bucket.tsv`.*

## In short

- **The form is built and is in the measurement system.** It starts from the cut into standalone words and glues 12 pieces without a core (`d`, `o`, `l`, `qo`, `r`, `s`, `ol`, `sol`, `sal`, `al`, `y`, `sor`) to the next word. The paragraph text has 34,730 units (as written 34,390, after the cut into standalone words 38,717).
- **It resembles the text as written, not the cuts.** The gluing of pieces returns most of what the cut divided. Distinct words in 9,000: B has 1,418 (as written 1,732, into standalone words 906), word linkage 0.010 bits (as written 0.005, careful cut 0.031).
- **A check on a text with known boundaries:** 96.8 % of true units returned whole; of the merged boundaries it finds 78.1 %, of the separately written pieces it glues on 77.7 %.
- **False hits:** of 1,794 pairs glued across a space, the manuscript never writes 652 as one word. It writes a pair with a piece together elsewhere in 64 %, a pair with a check word in 23 %. Four pieces of twelve (`al`, `sal`, `sol`, `sor`) look like words in that check.
- **It passed the test of the form, with a caveat.** The manuscript is told apart from all four texts without words in it by 12 measures of 36 (cleaned 11, careful cut 14) and of the eleven measures of the cleaned text 9 hold. The share of words written once, however, does not tell the manuscript from words drawn by two signs, just as in the text as written.
- **A unit carries 8.57 bits** (B, first 20,000): beginning 2.06, core 4.26, ending 2.25. The core has 19 equally frequent choices and 14.8 % of units are without a core.
- **How much of "the core has only 13 choices after the split" is made by the cut: in B six tenths.** The text as written has 25 choices, the cut into standalone words 13, the bucket corpus 19. Of the drop of 0.96 bits 0.38 remains; the rest vanishes when pieces without a core are returned to their words. For hands 2 and 3 it is the same (59 and 55 %), for hand 1 less (37 %).
- **Dense text gives the same:** core in B 27 / 13 / 20 choices. In the dense sample hand 1 keeps 7,024 words of 10,481, hand 2 9,574 of 10,806, hand 3 11,520 of 11,703.
- **On the bucket corpus it cannot be tested whether a word is a bucket.** The form stands on that model.

## What the form is

The hypothesis of the wheel theory says that the aid gives out one bucket per unit of input: beginning, core, ending. None of the five existing [forms of the text](../distributed/korpusy/korpusy.md) has such a unit. The text as written has merged words of two buckets (`chedyqokal`) and the cuts on the contrary produce units that are not buckets (`l`, `ol` cut off from a word). The bucket corpus is the sixth form. It has one rule with two directions:

- **A word of two buckets is split.** The finished [cut into standalone words](../distributed/korpusy/korpusy.md#split-into-standalone-words) (layer `standing`) is taken: a word outside the pattern is split only when it is wholly a chain of words that the manuscript writes standalone at least ten times. No new cut was written.
- **A piece that is not a bucket is glued to its neighbour.** A piece is a word without a core that the manuscript writes mostly together with the next word.

On top of this a sample of **dense text only**: lines of paragraphs that are not interrupted by a drawing. It is not a layer, it is a selection of lines; the form can be measured on the whole text and on the dense one only.

## How a piece is recognised

It is measured in the same way as in `scripts/archive/analysis/glued_words.py` (`docs/FACTS.md` A17), only for every word, not for a hand-made list:

- **merged:** the written word outside the pattern begins with this word and the rest is a pattern word (`lchedy` = `l` + `chedy`);
- **separately:** the word stands before a pattern word and together they would not be a pattern word (`l chedy`).

Places where this cannot be told (`o kedy` and `okedy` are both pattern words) are counted on neither side. A piece is a word that has at least 20 such places and more than 50 % of them are written merged. It is learned on the paragraph text without noise (34,390 words), after the removal of the extra sign and with the free forms merged.

A piece can only be a word **without a core**: an ending alone (`l`, `r`, `al`), a beginning alone (`o`, `d`, `qo`, `s`), or a beginning with an ending (`ol`, `sol`). A word with a core is always a bucket. There are 29 such words without a core with at least 20 places and 12 of them are a piece:

| word | merged | separately | share merged | |
|---|---|---|---|---|
| `d` | 60 | 1 | 98 % | piece |
| `o` | 230 | 13 | 95 % | piece |
| `l` | 1,079 | 135 | 89 % | piece |
| `qo` | 110 | 16 | 87 % | piece |
| `r` | 271 | 111 | 71 % | piece |
| `s` | 32 | 14 | 70 % | piece |
| `ol` | 909 | 428 | 68 % | piece |
| `sol` | 30 | 17 | 64 % | piece |
| `sal` | 27 | 22 | 55 % | piece |
| `al` | 161 | 133 | 55 % | piece |
| `y` | 44 | 40 | 52 % | piece |
| `sor` | 14 | 13 | 52 % | piece |
| `dal` | 117 | 121 | 49 % | stays a word |
| `qol` | 94 | 108 | 47 % | stays a word |
| `dy` | 48 | 89 | 35 % | stays a word |
| `or` | 147 | 306 | 32 % | stays a word |
| `ar` | 90 | 221 | 29 % | stays a word |
| `dar` | 42 | 171 | 20 % | stays a word |
| `daiin` and `dain` | 14 | 648 | 2 % | stays a word |

The numbers are from the whole paragraph text. On hands 2 and 3, where line A17 measured them, `l` comes out 90 %, `r` 79 %, `ol` 70 %, `al` 55 %, `or` 34 %, `ar` 30 % (A17: 90 / 78 / 71 / 54 / 35 / 31 %; the difference is made by the removed noise and extra sign).

**Where a piece is glued.** Forward, to the nearest next unit of the same stretch of writing (a line, or a part of a line on one side of a drawing). Several pieces in a row go to the same word. A piece at the end of a line or before a drawing goes backward. A stretch of writing made only of pieces stays one unit that is not a bucket.

## What the layer does to the text

Paragraph text, the whole manuscript:

| | units |
|---|---|
| as written (without noise) | 34,390 |
| after the cut into standalone words | 38,717 |
| bucket corpus | 34,730 |

- 3,999 pieces are glued into 3,496 units. In 1,302 of them the piece and the word lie in one written word: there the layer only reverses the cut into standalone words (`lchedy` → `l chedy` → `lchedy`). In 2,194 the gluing is across a space.
- Backward, at the end of a line or before a drawing, went 536 pieces.
- Stretches of writing made only of pieces number 12.
- Outside the word pattern are 22.5 % of units (text as written 25.3 %, after the cut into standalone words 14.0 %). The gluing of pieces therefore returns most of the words outside the pattern that the cut removed.

The same lines in three forms:

| line | cleaned | into standalone words | bucket corpus |
|---|---|---|---|
| f50r.4 | `… or ar alol keodaiin ols` | `… or ar al ol keo daiin ols` | `… or ar alolkeo daiin ols` |
| f58v.20 | `… okal ar chkalarol` | `… okal ar chkal ar ol` | `… okal ar chkal arol` |
| f75r.12 | `… shey r ol cheey shey dy …` | `… shey r ol cheey shey dy …` | `… shey rolcheey shey dy …` |
| f111r.10 | `… chedy lkeeody oraiin oty` | `… chedy l keeody oraiin oty` | `… chedy lkeeody oraiin oty` |

On f50r.4 a weakness is also visible: the cut into standalone words split `keodaiin` into `keo` and `daiin` and the pieces `al`, `ol` were then glued to `keo`.

## Check 1: a text with known boundaries

Built in the same way as the first check `scripts/archive/unglued.py check`: of the paragraph text of hands 2 and 3 only the pattern words remain (each is one word) and they are merged with neighbours with the shares that the manuscript has for each word. A true piece is a word without a core merged forward in more than 50 %; a true unit is a word with pieces before it. The layer is learned only from the merged text: words standing standalone, pieces and the cut.

| | count | correct |
|---|---|---|
| true units returned whole | 15,408 | 96.8 % |
| units of the layer that are true | 15,385 | 97.0 % |
| unit boundaries written merged (the cut should find them) | 817 | 78.1 % |
| unit boundaries written with a space (should stay) | 12,191 | 100.0 % |
| pieces written separately from their word (should be glued) | 373 | 77.7 % |
| pieces written together with their word (should stay) | 440 | 95.2 % |

- A cut inside a true word: 53 times (0.33 % of words).
- Of 814 true pieces 81.2 % end in the correct unit, 9.7 % remain alone, 9.1 % in a different unit.
- There are 7 true types of piece in that text and the layer learns 3 of them (`l`, `r`, `ol`; 681 of 814 occurrences). It does not learn `d`, `o`, `qo`, `sol`: in a text made only of pattern words their merging almost always gives a pattern word again and is not visible. In the manuscript it is visible, because words outside the pattern stand there too.
- **What the check does not see.** The text is lighter than the manuscript (the same caveat as for A18): it merges according to the model piece + neighbour and has no words like `odaiin` and `choky`. The shares according to which it merges are computed over all places of a word; the layer learns only from places where merging can be recognised. The check therefore also tests whether the two lists agree.

## Check 2: false hits

An analogue of the check "second word of a line" for the extra sign. A word stands before the next written word and the layer glues them. Does the manuscript write the same pair somewhere as one word? And is the space between them uncertain in the transcription?

| group | types | places | the pair is written elsewhere as one word | never | uncertain space |
|---|---|---|---|---|---|
| pieces | 12 | 1,794 | 63.7 % | 652 | 41.4 % |
| words without a core that stay (check) | 17 | 3,286 | 23.3 % | 2,521 | 9.8 % |
| words with a core written mostly merged (not taken) | 51 | 832 | 40.3 % | 497 | 29.4 % |
| other words (check) | 109 | 13,043 | 8.1 % | 11,983 | 4.7 % |

All spaces inside stretches of writing are uncertain in 8.1 %.

- **Gluing on pairs that the manuscript never writes merged: 652 of 1,794** (36 %). In 394 of them the second word stands standalone at least ten times, so it is not just the rarity of the word.
- **Pieces differ from the check words:** the manuscript writes a pair with a piece together elsewhere almost three times more often than a pair with a word that stays (64 % against 23 %), and the space is four times more often uncertain.
- **Not all pieces alike.** One by one:

| piece | places | pair elsewhere as one word | uncertain space |
|---|---|---|---|
| `o` | 147 | 81.6 % | 72.1 % |
| `d` | 30 | 80.0 % | 70.0 % |
| `l` | 162 | 79.6 % | 61.1 % |
| `s` | 241 | 77.2 % | 43.6 % |
| `r` | 129 | 64.3 % | 34.9 % |
| `ol` | 560 | 63.9 % | 29.6 % |
| `y` | 217 | 58.1 % | 60.8 % |
| `qo` | 51 | 54.9 % | 47.1 % |
| `al` | 184 | 39.7 % | 19.0 % |
| `sal` | 30 | 23.3 % | 10.0 % |
| `sol` | 25 | 20.0 % | 20.0 % |
| `sor` | 18 | 16.7 % | 11.1 % |

`al`, `sal`, `sol` and `sor` behave in this check like the words that stay (23 %), not like pieces. The threshold took them narrowly (52 to 64 % merged, `sal`, `sol`, `sor` on 27 to 49 places). Together that is 257 gluings of 1,794 that are most likely false. I did not change the rule because of it.

## Check 3: does the form earn its place?

The same test as for the other forms (`scripts/archive/analysis/extreme_corpora.py earn`, output `data/extreme/earn_run.txt`): language B and four texts from it from which someone removed the words (signs shuffled inside words; signs dealt over the whole text; words drawn by one and by two previous signs). Each is run through the layers of the form as a machine. A measure holds when none of those four texts lies in the range of B. The condition set earlier: the cut must keep at least two thirds of the measures that hold in the cleaned text (there are 11 of them).

| form | measures of 36 that tell the manuscript from all four checks | of the eleven measures of the cleaned text hold | only against signs shuffled in words | only against words drawn by two signs |
|---|---|---|---|---|
| as written | 11 | 9 | 24 | 17 |
| cleaned | 11 | 11 | 25 | 14 |
| carefully split | 14 | 11 | 29 | 17 |
| freely split | 16 | 10 | 32 | 17 |
| into standalone words | 14 | 10 | 27 | 15 |
| **bucket corpus** | **12** | **9** | **28** | **17** |
| to the end (study only) | 10 | 9 | 22 | 13 |

- **It passed.** It holds 9 of 11 (the condition is 8) and has more valid measures than the text as written and the cleaned one. Therefore it is in `STACKS` in `scripts/metrics.py`, that is, among the forms against which machines are measured.
- **It lost** against the cleaned text the clusters of frequent words and the word once at the beginning of a line; **it gained** the linkage of cores, the tie of the front and back piece and words outside the pattern.
- **Caveat: words written once.** The careful and free cut and the cut into standalone words gained the share of words written once as a valid measure. The bucket corpus did not: the manuscript has 62.7 % (range 59.6 to 65.9 %) and words drawn by two signs 64.9 %. It is in the same position as the text as written and the cleaned one. Claims about words written once should not lean on this form.
- **The rule for inclusion I set before the run:** the verdict of the script "stays" and no fewer valid measures than the cleaned text. The split "to the end" has the same verdict, but 10 valid measures and the vocabulary in it does not tell the manuscript from any check.
- **Scale references** (a part of the manuscript against a range from another part, measures of 36): pages alternately 33, 34 and 36, halves of B 25 and 25, language A 22, hand 1 20. As for the other forms.
- **Machines against this form** (remeasured on the evening of 6 Oct, 822 runs; [results](../distributed/korpusy/vysledky_stroju.md#bucket-corpus)): the scribe's manual 29 measures of 36, folios with a list of words 16 to 20 (S8 over shuffled words of the input 20, S1 over shuffled 19, S1 18, S5a 16), Naibbe 14, discs M7 A 9, the check with shuffled letters 11; median of all 73 rows 10, least 3. References: a sample of the same text 33 to 36, another part of the manuscript 25, language A 22, hand 1 20.

## How much one unit carries

`scripts/archive/analysis/word_bits.py`, output `data/results/2026-10-06_word_bits/word_bits_run.txt`. The entropy of a unit and its chain decomposition according to `scripts/word_parts.py`: beginning; core given the beginning; ending given the beginning and core. The three parts together give the entropy of the unit. In brackets the number of equally frequent choices (2^H) and the number of distinct values. Free forms merged, first 20,000 units.

The five lines of the quick count from 6 Oct ([wheel theory file](../../docs/pozorovani/bucket_korpus.md#how-much-one-unit-carries-by-form-of-the-text)) came out the same by script, the largest difference is 0.005 bits (rounding).

**Form B, the whole paragraph text:**

| form of the text | unit | beginning | core | ending | without core | three most frequent cores |
|---|---|---|---|---|---|---|
| as written | 8.91 | 2.05 (4 of 7) | 4.64 (25 of 1,311) | 2.22 (5 of 16) | 16.3 % | `k` 24 %, empty 16 %, `ch` 12 % |
| cleaned | 8.72 | 2.01 (4 of 7) | 4.48 (22 of 1,193) | 2.23 (5 of 16) | 16.8 % | `k` 24 %, empty 17 %, `ch` 12 % |
| careful cut | 7.50 | 1.92 (4 of 7) | 3.41 (11 of 716) | 2.16 (4 of 16) | 31.2 % | empty 31 %, `k` 24 %, `ch` 14 % |
| free cut | 7.38 | 2.00 (4 of 7) | 3.15 (9 of 465) | 2.24 (5 of 16) | 29.8 % | empty 30 %, `k` 25 %, `ch` 15 % |
| into standalone words | 7.94 | 1.97 (4 of 7) | 3.68 (13 of 581) | 2.29 (5 of 16) | 23.0 % | `k` 25 %, empty 23 %, `ch` 13 % |
| **bucket corpus** | **8.57** | 2.06 (4 of 7) | **4.26 (19 of 989)** | 2.25 (5 of 16) | **14.8 %** | `k` 26 %, empty 15 %, `ch` 13 % |

**Hands**, the core in bits and in choices, and the share of units without a core (all units of the hand, by form: hand 1 10,246 to 12,153, hand 2 10,633 to 13,126, hand 3 11,591 to 14,774):

| | as written | into standalone words | bucket corpus |
|---|---|---|---|
| hand 1 | 5.13 = 35 choices, 17.0 % | 4.11 = 17 choices, 21.7 % | 4.48 = 22 choices, 17.1 % |
| hand 2 | 4.12 = 17 choices, 18.4 % | 3.32 = 10 choices, 24.8 % | 3.79 = 14 choices, 16.8 % |
| hand 3 | 5.10 = 34 choices, 13.9 % | 4.08 = 17 choices, 21.6 % | 4.64 = 25 choices, 12.9 % |

A unit of the bucket corpus carries for hands 1 / 2 / 3 8.52 / 8.13 / 8.72 bits.

**Dense text only** (lines of paragraphs without a drawing; B first 20,000 units of 21,394, hands 6,933 / 9,422 / 11,675 units of the bucket corpus):

| | as written | into standalone words | bucket corpus |
|---|---|---|---|
| B | 4.74 = 27 choices, 15.8 % | 3.71 = 13 choices, 22.7 % | 4.35 = 20 choices, 14.3 % |
| hand 1 | 5.07 = 34 choices, 16.9 % | 4.10 = 17 choices, 21.6 % | 4.43 = 22 choices, 17.1 % |
| hand 2 | 4.08 = 17 choices, 17.9 % | 3.29 = 10 choices, 24.4 % | 3.76 = 14 choices, 16.2 % |
| hand 3 | 5.10 = 34 choices, 13.9 % | 4.08 = 17 choices, 21.6 % | 4.64 = 25 choices, 12.9 % |

Dense text differs from the whole by at most two choices. Throwing out the lines with a drawing changes nothing in this number.

### How much of "13 choices" is made by the cut

The question for which the form came about. The core of B:

| step | core | choices | without core |
|---|---|---|---|
| as written | 4.64 | 25 | 16.3 % |
| cleaned (noise and extra sign gone) | 4.48 | 22 | 16.8 % |
| cleaned, pieces glued, nothing cut | 4.80 | 28 | 11.9 % |
| into standalone words (cut, pieces stand alone) | 3.68 | 13 | 23.0 % |
| bucket corpus (cut, pieces glued) | 4.26 | 19 | 14.8 % |

- **Of the drop of 0.96 bits (25 → 13 choices) 0.38 bits remain in the bucket corpus (25 → 19).** Six tenths of the drop were units without a core that the cut made from pieces, or pieces written separately. By hands, 37 % (hand 1), 59 % (hand 2) and 55 % (hand 3) of the drop disappears.
- **What remains has two parts.** Cleaning the text makes 0.16 bits (25 → 22). The remaining 0.22 is the account of two things against each other: gluing separately written pieces raises the core (by 0.32 bits, to 28 choices, because `l` before `chedy` gives the core `lch`), the cut of words of two units lowers it (by 0.54).
- **There are fewer units without a core in the bucket corpus than in the text as written** (14.8 % against 16.3 %), because pieces that the manuscript writes separately are glued too. I expected 17 to 19 %; that prediction did not come out. The prediction of the core (4.2 to 4.4 bits) came out.
- **"13 × 4 × 5 positions" holds only for the text after the cut.** Where the unit is a bucket, it is 19 × 4 × 5, for hand 3 25 × 4 × 5. The beginning and the ending hardly move between the forms (1.92 to 2.06 and 2.16 to 2.29 bits).
- **A unit of the bucket corpus carries 8.57 bits,** a third of a bit less than a written word and 0.63 bits more than a unit after the cut into standalone words. Syllables of forty texts have 7.38 to 8.69 bits (median 7.86), words 7.83 to 10.51 (median 8.96; `data/results/2026-10-04_syllable_units/syllable_units_run.txt`). The bucket lies in both ranges, closer to the word.

### Correction for sample size

Entropy computed from frequencies comes out lower, the more so the more distinct values there are. Two corrections:

- **Miller and Madow** (to the entropy (K − 1) / (2 N ln 2) is added): the core of B comes out 4.71 / 3.71 / 4.31 bits instead of 4.64 / 3.68 / 4.26 (as written, into standalone words, bucket). The difference between two forms shifts by at most 0.06 bits.
- **The same length:** all texts shortened to 9,425 units (dense text to 6,343). For hands the differences shift by at most 0.07 bits. For B more, up to 0.32 bits (the drop from the text as written to the cut 0.78 instead of 0.96, to the bucket corpus 0.35 instead of 0.38). That is not an estimation error: the first 9,425 units of B are a different piece of the text, almost all hand 2.
- **Does it change anything?** The order of the forms no: the sign of none of the 32 compared differences changed. The share of the drop that remains in the bucket corpus is in B 40 % at 20,000 units and 45 % at 9,425. The numbers themselves hold as a comparison between rows, not as absolute bits.

## Limits

**What is a choice and what another choice would do** (paragraph text, units; core of B):

| choice | pieces | units | core of B |
|---|---|---|---|
| threshold 50 % (the form) | 12 | 34,730 | 4.26 bits, 19 choices |
| threshold 40 % (`dal`, `qol` are added) | 14 | 34,142 | |
| threshold 60 % (`al`, `sal`, `sor`, `y` drop out) | 8 | 35,720 | 4.06 bits, 17 choices |
| pieces learned only on hands 2 and 3 (without `s`, `sor`, `y`, with `dal`) | 10 | 35,238 | |
| without the condition "without a core" | 63 | 32,526 | 4.56 bits, 24 choices |

- **Threshold 50 %.** It decides about `al`, `sal`, `sol`, `sor`, `y` on one side and `dal`, `qol` on the other. The check of false hits says that `al`, `sal`, `sol`, `sor` are rather words. The answer to the main question shifts with the threshold 60 % from 19 to 17 choices.
- **The condition "without a core".** Without it there are 63 pieces, because the measurement takes as "merged" every word outside the pattern that begins with the given word. For `l` that fits. For `che`, `cho`, `cheo` it measures the narrowness of the word pattern: `chodaiin` and `choky` need not be two words. When such a word is taken as a piece, lines of separately written words are glued into one unit: f30v.7 `sho kcho tcho ctho sos` gives a single unit, 1,066 units have two or more pieces, the longest has 18 signs. Therefore a word with a core is always a bucket. The assignment of 6 Oct asks about a piece only for units without a core, but does not state the condition explicitly; I tried the rule without it and this is what it did.
- **What is "without a core".** A beginning alone (`o`, `d`, `qo`, `s`) I take as a word without a core. `scripts/word_parts.py` assigns it a core, because it separates the beginning only from a longer word; in the bit tables above it is counted that way further.
- **Setting marks are not in the measured text.** Whether signs standing alone are setting marks (wheel theory), they vanish from the text in two places. The extra sign before the first word of a line is removed by the layer `letters`, and that is had by five forms of six (all except the text as written): 801 signs at 3,319 first words of a line (A21). And the bucket corpus in addition glues to the next word signs standing alone inside a line: across a space 926 one-sign pieces (`s` 241, `y` 217, `l` 162, `o` 147, `r` 129, `d` 30) and 51 times `qo`. Of 1,794 gluings across a space 652 are on pairs that the manuscript never writes as one word; those are places where the piece is most likely not a detached beginning of a word. It is not lost: the sign of the line is in the column `letter` and glued pieces can be subtracted back from the columns `standing_stem` and `bucket_stem`. A test where a mark is the state, however, must take it from there, not from the text of the form; the right unit for it is the pair (mark, bucket).
- **Direction.** Only merging with the next word is measured and gluing is forward. A piece that the manuscript glues to the previous word (`am`, `dy`, `ain` after a word) the rule does not see and leaves it standing.
- **The cut is borrowed.** A word outside the pattern that is not a chain of standalone written words stays whole: 22.5 % of units are outside the pattern and the form does not say about them whether they are one bucket. And where the cut into standalone words split `keodaiin` into `keo` and `daiin`, two units remain, of which the second has no core.
- **A piece inside an unsplit word** (`lr` on f34v.6) the rule does not see.
- **A unit glued from a piece and a word can itself look like a piece** (`s` + `or` = `sor`). It is glued once, not repeatedly.

**What the checks do not see.**

- The share of merging is measured only where merging can be recognised. For `s` that is 46 places, but it stands before the next word 241 times; for `y` 84 places against 217. A minority decides about most occurrences.
- A text with known boundaries is lighter than the manuscript and merges according to the same model that the form assumes. It says whether the rule does what it should, not whether the model is right.
- "The manuscript never writes this pair as one word" means nothing for a rare word; therefore beside it stands a check group and the number of pairs with an ordinary second word (394).
- The test with shuffled signs stands on two seeds of each check and the check from a chain of signs copies words of the manuscript (the caveat of the fifth review, valid for all forms).

**Circle.** The bucket is our model. The form comes about by arranging the text into that model, so it cannot be used to test whether a word is a bucket, nor the construction of a word at all: the number of choices of the core, the share of units without a core and "19 × 4 × 5" are a description of the text after this adjustment, not a measurement of the aid. What can be tested on it is what is between buckets: order, the tie of neighbours, bits per unit against syllables and words. A state only when it is carried by the end of the previous unit; a state written by a separate mark this form deletes from the text (see above).

## What next

- Run the tests of state and order from the wheel theory on the bucket corpus alongside the five forms; the cracker of the table cipher has the form `--form`, the bucket is not in it yet.
- A piece glued backward: the same measurement for merging with the previous word and decide whether `am`, `dy`, `ain` after a word belong to it.
- An independent review of `scripts/corpus.py` (layer `bucket`) and `scripts/archive/analysis/word_bits.py`.

## How much one unit carries, by form of the text

On RemoteFox's question what the bits say about a limited alphabet. Bits per word are the uncertainty of which word comes when we know nothing else; 8.9 bits is the same uncertainty as drawing from 480 equally frequent words, although the distinct words in the text number thousands. The difference between those two numbers is that a few forms are very frequent. In the same way every part of a word can be recomputed: how many equally frequent choices it corresponds to.

Form B, first 20,000 words, free forms merged; the decomposition is a chain (beginning; core given the beginning; ending given the beginning and core). In brackets the number of equally frequent choices and the number of really distinct ones. Computed by script (`scripts/archive/analysis/word_bits.py`, `data/results/2026-10-06_word_bits/word_bits_run.txt`; `docs/FACTS.md` A49); the quick count from the afternoon came out the same.

| form of the text | word | beginning | core | ending | three most frequent cores |
|---|---|---|---|---|---|
| as written | 8.91 | 2.05 (4 of 7) | 4.64 (25 of 1,311) | 2.22 (5 of 16) | `k` 24 %, empty 16 %, `ch` 12 % |
| cleaned | 8.72 | 2.01 (4 of 7) | 4.48 (22 of 1,193) | 2.23 (5 of 16) | `k` 24 %, empty 17 %, `ch` 12 % |
| careful cut | 7.50 | 1.92 (4 of 7) | 3.41 (11 of 716) | 2.16 (5 of 16) | empty 31 %, `k` 24 %, `ch` 14 % |
| free cut | 7.38 | 2.00 (4 of 7) | 3.15 (9 of 465) | 2.24 (5 of 16) | empty 30 %, `k` 25 %, `ch` 15 % |
| **into standalone words** | **7.94** | 1.97 (4 of 7) | **3.68 (13 of 581)** | 2.29 (5 of 16) | `k` 25 %, empty 23 %, `ch` 13 % |
| **bucket corpus** | **8.57** | 2.06 (4 of 7) | **4.26 (19 of 989)** | 2.25 (5 of 16) | `k` 26 %, empty 15 %, `ch` 13 % |

The same measure on 20,000 units of 40 comparison texts (`data/results/2026-10-04_syllable_units/syllable_units_run.txt`): syllable 7.38 to 8.69 bits (median 7.86), word 7.83 to 10.51 (median 8.96).

- **A written word carries as much as a word of a language, a unit after the last split as much as a middle syllable, a unit of the bucket corpus lies between them, closer to the word (8.57).** "Syllable by syllable, at most a word" fits the bits without anything having to be merged, if the message is carried by the whole unit.
- **The aid behaves like 19 × 4 × 5 positions, not 13 × 4 × 5.** The core shrinks by the cut from 25 to 13 equally frequent choices, but six tenths of that drop were made by pieces without a core that the cut separated from their words: in the [bucket corpus](#bucket-corpus-the-assignment-and-what-came-out), where the pieces are returned, the core has 19 choices (hands 1 / 2 / 3: 22 / 14 / 25). The beginning and the ending hardly move between the forms. In order of magnitude it fits the counts on the wheel (seventeen marks, with 6 to 13 distinct things under them), but the number of equally frequent choices and the number of distinct things in the picture are not the same quantity.
- **How much merging each form needs.** When the message is carried by the whole unit, none. If it were carried only by the core and the input were a syllable (7.9 bits), about eighteen distinct syllables after the cut would fall on one core (core 3.7 bits) and about twelve in the bucket corpus (4.3 bits).
- **How much of it is visible as a state.** Almost nothing: the end of the previous word explains of the two bits of the beginning about a quarter of a bit (seam 0.13 to 0.25), the sheet from the ending about 0.12 to 0.15. The rest is either the message or the scribe's choice. The sentence "the beginning is the whole state; five to six bits remain for the input", which stood in the sheet of properties of the cipher, was stronger than the measurement.
- **Limits.** The measure is computed from twenty thousand words with a downward error; the comparison between rows holds, not the numbers themselves. The older decomposition 1.41 + 5.26 + 2.24 (A11) is from the first days and divided the word differently; with today's division it does not come out, even though the sum fits. And the numbers hang on the form of the text: the cuts produce mainly units without a core (16 % as written, 23 to 31 % after the cuts). Hence the proposal below.

## Bucket corpus: the assignment and what came out

> "If we know that every word is a bucket |beginning|root|ending|, wouldn't it make sense to have a normalisation where we make a corpus that has only this? No word 'a', if it stands alone, it should be merged to the one before or after; and throw out the illustrations and keep only dense text, where it is stable. Call it a bucket corpus." (RemoteFox, 6 Oct 2026)

The hypothesis says that the aid gives out one bucket per unit of input, so it should be measured on a text where the unit is exactly one bucket. None of the five forms is such: the text as written has merged words of two buckets, the cuts on the contrary produce pieces that are not buckets.

- **One rule, two directions.** A word of two buckets is split (`chedyqokal` → `chedy` + `qokal`); a piece that is not a bucket is glued to its neighbour. To which one, the manuscript itself says: it writes `l` together with the next word in 90 % of cases, `r` in 78 %, `ol` in 71 % (A17), so forward.
- **Dense text only.** Lines interrupted by a drawing and labels out; the corpus already has the flag of an interrupted line and samples of continuous text. The estimate that almost the whole of hand 1 would drop out did not come out: in the dense sample hand 1 keeps 7,024 words of 10,481, hand 2 9,574 of 10,806 and hand 3 11,520 of 11,703.
- **When a unit without a core is a bucket.** `daiin` is obviously a word and has no core; `ol` stands alone in a quarter of cases, `or` and `ar` in half. Proposal: what is written mostly merged is a piece; what mostly alone is a word. It is a choice and the result will depend on it.
- **Circle.** The bucket is our model. On such a corpus it cannot be tested whether a word is a bucket; what is between buckets can be tested: order, bits per unit, and a state, if it is carried by the end of the previous unit.
- **Setting marks are not in the measured text.** Whether signs standing alone are setting marks (wheel theory), they vanish from the text in two places. The extra sign before the first word of a line is removed by the layer `letters`, and that is had by five forms of six (all except the text as written): 801 signs at 3,319 first words of a line (A21). And the bucket corpus in addition glues to the next word signs standing alone inside a line: across a space 926 one-sign pieces (`s` 241, `y` 217, `l` 162, `o` 147, `r` 129, `d` 30) and 51 times `qo`. Of 1,794 gluings across a space 652 are on pairs that the manuscript never writes as one word; those are places where the piece is most likely not a detached beginning of a word. It is not lost: the sign of the line is in the column `letter` and glued pieces can be subtracted back from the columns `standing_stem` and `bucket_stem`. A test where a mark is the state, however, must take it from there, not from the text of the form; the right unit for it is the pair (mark, bucket).
- **It must earn its place like the other forms:** a check on a text with known boundaries and a test that in it the measures tell the manuscript from shuffled signs ([How we measure](../distributed/system.md)). The split "to the end" dropped out on that test.

**Built on the evening of 6 Oct 2026** ([document with the checks](../../docs/pozorovani/bucket_korpus.md), [page about the corpora](../distributed/korpusy/korpusy.md), A49). It is the sixth form beside the existing ones, not a replacement of the last split.

- **What came out of the data as a piece:** twelve words without a core that the manuscript writes mostly together with the next word: `d`, `o`, `l`, `qo`, `r`, `s`, `ol`, `sol`, `sal`, `al`, `y`, `sor`. Words stay `dal`, `qol`, `dy`, `or`, `ar`, `dar`, `daiin`. A word with a core is always a bucket; without that condition there were 63 pieces and whole lines of separately written words were glued.
- **The form resembles the text as written, not the cuts.** The paragraph text has 34,730 units (as written 34,390, after the cut into standalone words 38,717); the splitting of merged words and the gluing of pieces almost cancel in count.
- **Main result:** of the drop of the core after the cut (25 → 13 equally frequent choices) 25 → 19 remains in the bucket corpus. Six tenths of the drop were made by pieces without a core (hand 2 59 %, hand 3 55 %, hand 1 37 %). Units without a core are 14.8 %, fewer than in the text as written (16.3 %). Dense text gives the same (27 / 13 / 20 choices).
- **Checks:** on a text with known boundaries it returns 96.8 % of units whole, of merged boundaries it finds 78.1 % and of separately written pieces it glues on 77.7 %. It passed the test of the form (12 measures of 36 tell the manuscript from texts without words; cleaned text 11, careful cut 14), so it is among the forms for machines.
- **Where it is weak:** of 1,794 gluings across a space 652 are on pairs that the manuscript never writes merged, and four pieces (`al`, `sal`, `sol`, `sor`) behave in that check rather like words. With a threshold of 60 % instead of 50 % the core comes out at 17 choices instead of 19. The share of words written once in this form does not tell the manuscript from words drawn by two signs, just as in the text as written. A piece glued backward (`am`, `dy` after a word) the rule does not see.
- **Machines against this form** (822 runs, [results](../distributed/korpusy/vysledky_stroju.md#bucket-corpus)): the scribe's manual 29 measures of 36, folios with a list of words 16 to 20 (S8 over shuffled words of the input 20, S1 over shuffled 19, S1 18, S5a 16), Naibbe 14, discs M7 A 9, the check with shuffled letters 11; median of all 73 rows 10, least 3. References: a sample of the same text 33 to 36, another part of the manuscript 25, language A 22, hand 1 20. The picture is the same as in the other forms: a typical machine has less than half of what another part of the manuscript has, and folios over shuffled words of the input come out the same or better than over the text, so their closeness is made by tables copied from the manuscript.
- **What remains:** the review did not take place; the cracker does not know the form (`TODO.md`).
