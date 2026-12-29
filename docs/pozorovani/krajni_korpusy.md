# Extreme corpora, continuous text and languages by the same route

*5 Oct 2026. RemoteFox's suggestion: spaces are the least reliable thing in the transcription, so add extreme forms of the text (split as much as possible; spaces thrown out and found again), measure continuous text separately and run everything again. Three things were added along the way: the [fourth review](recenze_2026-10-06_b.md) showed that the split "to the end" does not tell the manuscript from noise; RemoteFox wanted texts of real languages in the system, glued the same way as the manuscript; and he wanted the comparison as a function of two texts. Scripts `scripts/corpus.py`, `scripts/metrics.py`, `scripts/archive/analysis/extreme_corpora.py`, `scripts/archive/analysis/found_spaces.py`; outputs `data/extreme/`, `data/results/2026-10-05_found_spaces/found_spaces_run.txt`, `data/metrics/`.*

> !! **The fifth review (5 Oct 2026) went through this document. The points in "In brief" are corrected according to it, the analysis below is in its original wording.** ([review](recenze_2026-10-05_e.md); `docs/FACTS.md` A46, A48, C12 to C15.) What stands and is firmer: gluing does not turn a language into the manuscript. Otherwise than written here: the numbers "falls to 71%" and "the cut returns 94%" say less than they look like (the first is mainly done by the drawing of lots at fusing, the second holds only for fusing by lot); the linkage of 0.031 bits after the careful cut is partly produced by the cut itself; "text without words" made from a chain of signs is 84% written by real words of the manuscript; six languages with a seam do not have it of the same kind as the manuscript ([analysis](sev_v_jazycich.md)); the bands of the ruler for A and B overlap; and of the differences A against B at the same layout the seam and word length hold, `qok` after `-y` does not.

## In brief

- **The split "to the end" is not a corpus.** After it the manuscript has 44.8% of different words written once and a text with signs shuffled inside words 43.6%; all seven vocabulary measures lie for the four texts without words within the range of the manuscript. Machines were not measured against it. It stays as a layer and a study.
- **The split into standalone words is a corpus.** It splits only a word that is wholly a chain of words written standalone at least ten times. The share of words once in it tells the manuscript from texts without words, but narrowly: manuscript 54% (range up to 59%), texts without words 63 to 81%; the manuscript led by the path of a machine has 60%, words drawn by two signs 63%. All 822 runs of machines are measured against it.
- **Spaces found again are not a corpus.** The chosen model returns 83% of boundaries on languages, but only 48% of the found boundaries are correct. As a study it says: the scribe's spaces are not chopping into equally long pieces (manuscript 68% and 85%, chopped language 30% and 55%), but "spaces" in words drawn sign by sign are found equally well (58 to 64% and 96 to 98%). Well-found spaces thus do not say that these are words of a language. Whether a rigid word shape is enough for them is not decided: words of the chain are 84% real words of the manuscript, so a vocabulary of the manuscript without order may suffice (fifth review; derived by reading, the review did not run the space model).
- **The seam and word length are not made by the page layout.** At the same length the lines of A with a drawing and without differ in 5 measures of 38. The comparison of A without a drawing with continuous B (seam 0.149 against 0.246 bits, word length 3.76 against 4.42) however compares a section at the same time: the continuous sample of B is from the baths and recipes. On the herbal of both forms (3,406 words each, review recomputation) the seam is 0.147 against 0.217 and word length 3.76 against 4.21. `qok` after `-y` (29 against 35%, not 70%) and ending → next core (0.028 against 0.013) are a difference of sections, not of forms (A48).
- **Discs and lists are not closer.** In the form "into standalone words" the discs M7 have 11% of different words written once, sheet S1 32%, S5a 44%, the manuscript 54%; in the range are four machines of 73 (both forms of Naibbe, sheet S8 and its check with shuffled words). When a machine's text is glued by the manuscript's habit, every machine has more words once than the manuscript, even the check made of shuffled letters; that comparison thus distinguishes nothing.
- **Gluing does not turn a language into the manuscript.** A language has in the range of the manuscript 7 measures of 36 (median of 83 texts), glued 4, glued and split again 2; none of 83 glued texts got into the range of the manuscript's linkage (lowest 0.008 against the upper limit 0.007; a Sanskrit verse, one seed). The review confirmed this also for the rule that the conjecture expects: the most frequent function words always fused leave the linkage at 0.11 to 0.37 bits (six texts), the pairs with the strongest tie always fused lowest at 0.018; Hebrew, Arabic and Syriac fuse by orthography and have 0.16 to 0.58 (C12). The linkage of 0.031 bits that the manuscript has after the careful cut is partly produced by the cut itself: a text with shuffled signs has 0.022 to 0.027 (C13).
- **Languages A and B are at least as close as an ordinary pair of works in one tongue; the ruler says no more:** 24 and 25 measures of 36. Six pairs of this document (two Latin works 25 and 23, two Italian 18 and 20, related languages 13 to 21, unrelated 8 to 12) the review supplemented with nineteen others and the bands overlapped: the same tongue 14 to 31, related 13 to 25, distant and unrelated 8 to 20; Hebrew against Arabic 23 and 25, the same as A against B (C15).

## What changed in the plan along the way

1. The split to the end was to be the corpus against which all machines are measured. The review showed that noise too gives its 41 to 42%. I repeated the check inside the system with all 36 measures (below); the layer stayed, it does not belong to the measurement corpora and machines did not run against it.
2. The same check had to be passed also by the more careful form and by spaces found again.
3. Instead of "machines after the cut to the end" I measured the words written once for machines by gluing the machine's text by the manuscript's habit and reading it in the forms that have a check.
4. Languages were added as a source of text and the comparison of two sources in both directions.
5. The exclusions of ciphers were recomputed only on the form "into standalone words", not on the split to the end.

## A line interrupted by a drawing

The word table has four new columns: whether the line is interrupted by a drawing, which piece of writing in the line it is, the place of the word in the piece and the length of the piece. The old 26 columns are byte for byte the same.

- As an interruption count `<->` (746 times in paragraph text) and `<~>` (6 times). 616 lines of 4,130 are interrupted.
- The first word after a drawing begins with `d`, `y`, `s` in 41.6%, the first word of a line 48.3%, a word inside the same lines 15.6% (by glyphs, `sh` is not `s`, paragraph beginnings by the flag of the corpus). The review has by another route 41.5 / 48.5 / 15.7%.
- The mark sometimes divides one word: f34r.9 `qod<->ar<->ch…` is read as three words in three pieces. There are 193 pieces of one word.

Three new samples in the tables: **B continuous** (lines without a drawing in the recipes, on pages with text and in the baths; 18,490 words of cleaned text), **A uninterrupted** (7,627) and **A interrupted** (3,358). A line stays a line, a sample is a selection of lines.

### Do A and B make a difference of page layout?

All five samples cut to 3,358 words, cleaned text. "A layout matter" is a measure where A interrupted differs from A uninterrupted more than A uninterrupted from continuous B.

| measure | A uninterrupted | A interrupted | B continuous |
|---|---|---|---|
| seam | 0.149 bits | 0.124 | 0.246 |
| seam across the line end | 12 mbit | 74 | 18 |
| word length | 3.76 | 3.84 | 4.42 |
| `qok` after `-y` | 29% | 27% | 70% |
| ending → next core | 0.018 bits | 0.021 | 0.125 |
| of different words once | 68% | 68% | 66% |
| bits per sign | 2.05 | 2.10 | 1.71 |

- A layout matter is 5 measures of 38: seam across the line end, word linkage, preference of endings, words tied to a section, a word once at the line start. Other differences between A and B remain even when only continuous text is taken.
- The seam across the line end in interrupted lines (74 mbit against 12) deserves attention, but the sample has 3,358 words and the range of that measure is ±30.
- Limits: the samples are short; an interrupted line is measured as one line, not as two pieces of writing.

### What happens when the range is taken only from continuous B

Almost nothing. The whole of B has in the range from continuous B 35 to 36 measures of 36, continuous B in the range of B 34 to 35. Language A against the range from continuous B: 23 / 23 / 18 / 15 / 19 measures in the five forms, against the range of B 24 / 23 / 18 / 17 / 20. For machines the count changes by a few measures at most (scribe's guide 25 / 25 / 29 / 30 / 24 against 25 / 22 / 29 / 29 / 25).

## New forms of the text

Line f111r.10 (hand 3) in all forms:

| form | text |
|---|---|
| as written | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy lkeeody oraiin oty` |
| cleaned | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy lkeeody oraiin oty` |
| carefully split | `y keed aiin shek ain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |
| freely split | `ykeed aiin she kain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |
| into standalone words | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy l keeody oraiin oty` |
| to the end (study only) | `ykee daiin she kain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |

How it splits, how many words and what checks they have is in the [corpora](../distributed/korpusy/korpusy.md).

### Check: does a measure tell the manuscript from text without words?

Four texts from language B (the lines and the word counts in them stay): signs shuffled inside each word; signs dealt over the whole text; words drawn sign by sign by one and by two preceding signs. Each twice, each went through the layers of the form like a machine. A measure in a form holds when none of them lies in the range of B.

Share of different words written once (first 9,000 words):

| form | manuscript B | range of B | shuffled in words | dealt over the text | by one sign | by two signs |
|---|---|---|---|---|---|---|
| cleaned | 65.3% | 62.1 to 69.8% | 80.5% | 90.8% | 78.1% | **69.2%** |
| to the end | 44.8% | 41.2 to 47.0% | **43.6%** | **45.5%** | **44.8%** | **42.5%** |

In bold are the texts without words that lie in the range of the manuscript. After the cut to the end all of them are there, and likewise for the number of different words, word entropy, the share of words once of all words and the coverage by the ten most frequent words (there three of four).

How many measures of 36 hold in which form:

| form | against all four texts | only against signs shuffled in words | how many measures the texts without words have in the range of B |
|---|---|---|---|
| as written | 11 | 24 | 12 / 8 / 15 / 19 |
| cleaned | 11 | 25 | 11 / 9 / 15 / 22 |
| carefully split | 14 | 29 | 7 / 5 / 13 / 19 |
| freely split | 16 | 32 | 4 / 5 / 13 / 19 |
| into standalone words | 14 | 27 | 9 / 9 / 16 / 21 |
| to the end | 10 | 22 | 14 / 8 / 20 / 23 |

- **What holds in all forms** (a property of the text): seam inside a line in three measures, `qok` after `-y`, `ok` after `-n`, preference of endings, sheet → back piece.
- **What holds only in some** (a property of spaces or the cut): the share of words once holds after the careful and the free cut and after the cut into standalone words; in written and cleaned text a text drawn by two signs gives it too; after the cut to the end anything gives it. Word linkage holds only after the cut.
- **A new thing outside the assignment:** words drawn by two preceding signs have in the range of the manuscript 19 to 23 measures of 36, as many as another part of the manuscript and more than any machine except the scribe's guide. The scale "how many measures fit" alone does not recognise a text without content and without order; which measures they are decides.
- The cut to the end makes the seam partly by itself: a text with shuffled signs has after it a seam of 0.21 bits (manuscript 0.41).
- The condition I set in advance as "a form keeps two thirds of the measures that hold in cleaned text"; all forms meet it, even the cut to the end (9 of 11). I excluded it nevertheless, because it loses precisely the measures for whose sake it was made (the vocabulary) and adds none. It is a decision after the measurement, not by a threshold given in advance.

### The same on languages

An analogue of the cut to the end on 56 texts in Latin script (pattern = one syllable). The share of words once falls from 56.8% to 41.0% (median), though no word once arose from spaces in them; this confirms the review. The difference from the manuscript: for languages the cut still distinguishes a text from its shuffled letters (41% against 81%, different pieces 1,574 against 6,679). For the manuscript not. The pattern of the Voynich word lets shuffled signs through, the syllable of a language does not.

## Spaces thrown out and found again

**The method,** one and chosen before looking at the manuscript: a line is a chain of words drawn independently; the chance of a word is (how many times it already stood + 20 × the chance that it is spelled anew) / (number of words + 20); a new word is spelled sign by sign and after each sign it ends with a chance of 0.5. The values 20 and 0.5 are from the work of Goldwater, Griffiths and Johnson (2009), I did not tune them. Line ends are given. It is counted only inside lines: precision is the share of found boundaries that are spaces; recall the share of spaces that were found.

**Check on languages** (76 texts, one from each group, 10,000 words, lines as long as in the manuscript):

| text | precision | recall | boundaries per space |
|---|---|---|---|
| language as it is | 0.48 (0.32 to 0.61) | 0.83 (0.71 to 0.92) | 1.73 |
| the same with words shuffled | 0.51 | 0.95 | 1.87 |
| the same with signs shuffled in words | 0.25 | 0.83 | 3.35 |
| the same chopped at about 4.7 signs (63 texts in Latin script) | 0.30 | 0.55 | 1.85 |
| boundaries at random | 0.20 | | |

The prediction before the run was precision 0.8 to 0.95 and recall 0.5 to 0.7. It did not come out: the model cuts words into pieces (1.7 boundaries per space). The threshold for a corpus (both at least 0.85, like the careful cut) it did not meet, so **spaces found again are not a corpus** and neither machines nor languages were measured in that form.

**The manuscript** (paragraph text, cleaned):

| text | precision | recall | boundaries per space |
|---|---|---|---|
| language B, whole | 0.68 | 0.85 | 1.25 |
| language B, first 10,000 words | 0.68 | 0.88 | 1.29 |
| language A, whole | 0.61 | 0.86 | 1.42 |
| B with words shuffled | 0.66 | 0.98 | 1.48 |
| B with signs shuffled in words | 0.34 | 0.79 | 2.33 |
| words drawn by one sign | 0.58 | 0.96 | 1.65 |
| words drawn by two signs | 0.64 | 0.98 | 1.53 |
| B against the spaces of the free cut / of the cut to the end | 0.79 / 0.82 | 0.77 / 0.77 | |

- **Spaces are not chopping into equally long pieces.** Chopped language has 0.30 and 0.55; the manuscript 0.68 and 0.85. The scribe's spaces stand where even a model that knows nothing about the script finds them, and more precisely than in 75 of 76 languages (more only Chinese written in Latin script by syllables, 0.74).
- **But it does not say that these are words of a language.** Words drawn sign by sign, which are in no dictionary, have their spaces found almost equally well. A rigid word shape is enough.
- **Where they diverge.** The model splits 31.5% of written words: a word written once in 98.5% (with seven or more signs 823 of 824), a word outside the pattern in 68%, a word of the pattern in 18%, the last word of a line in 46%, a word inside a line in 29%. Of the boundaries it made inside written words 45% lie where the cut to the end divides too.
- **Which spaces it does not find.** In total it finds 84.5%. A space that the transcription marks as uncertain in 62%, a certain one in 86%; a space by a word of one or two signs in 73%. Most often it glues `or`+`ain`, `chedy`+`qokedy`, `ol`+`chedy`.
- The vocabulary after the found boundaries (504 different words in 20,000, 3% once) is a property of the model, not of the text: the model almost does not admit a new word.

## Three references of the scale in each form

How many measures of 36 a piece of the manuscript has in the range from another piece:

| what against what | as written | cleaned | careful | free | into standalone words | to the end (study) |
|---|---|---|---|---|---|---|
| odd pages of B against the range of B from the table | 36 | 36 | 36 | 36 | 34 | 35 |
| odd against even, even against odd | 35, 35 | 34, 32 | 34, 33 | 30, 34 | 33, 34 | 31, 30 |
| halves of B against each other | 23, 26 | 25, 28 | 26, 21 | 25, 21 | 21, 23 | 26, 22 |
| language A against B | 24 | 23 | 18 | 17 | 20 | 19 |

In the new form a homogeneous sample does not have 36 of 36 but 34. The old four forms came out the same to the number as before the rebuild.

## Machines

The 822 stored runs were not computed again; for each only the new form was added (89 minutes in two processes). The texts of machines lie in `data/metrics/texts/` (37 MB, outside git). Before that a verification: the first text of each machine written again and measured in the old forms gave for all verified machines every number the same as stored.

Measures in the range of B of 36 (in brackets in the range from continuous B), medians over the texts of a machine:

| machine | as written | cleaned | careful | free | into standalone words |
|---|---|---|---|---|---|
| scribe's guide | 25 (25) | 25 (22) | 29 (29) | 30 (29) | 24 (25) |
| Naibbe | 19 (19) | 18 (13) | 16 (15) | 17 (17) | 18 (14) |
| S5a, large sheet with an appendage | 17 (14) | 19 (15) | 14 (12) | 15 (14) | 20 (19) |
| S1, sheet with a list | 15 (10) | 15 (14) | 15 (12) | 14 (14) | 16 (16) |
| P4, self-comparing | 19 (17) | 16 (16) | 21 (21) | 23 (21) | 18 (18) |
| M7 A, two discs | 10 (9) | 9 (11) | 8 (11) | 6 (11) | 8 (8) |
| typical machine (median 73) | 10 | 10 | 10 | 11 | 11 |
| check: shuffled letters | 9 | 11 | 16 | 17 | 14 |
| discs and tables (26 machines), median | 10 | 9 | 9 | 12.5 | 10.5 |
| sheets S (9 machines), median | 15 | 15 | 13 | 13 | 16 |

What they fail on in the new form: almost all on the seam (the tie across a space, the seam inside a line), on `qok` after `-y` and `ok` after `-n`, on the preference of endings, on the share of words once and on the word every other one. The scribe's guide has the seam and the preference; it fails on words once, on the linkage of cores, on words tied to a section and on the word every other one. Complete lists are in the [results of machines](../distributed/korpusy/vysledky_stroju.md).

### Words written once: machine against the manuscript

Share of different words in the first 9,000 words; asterisk = in the range of B of that form.

| | as written | cleaned | careful | free | into standalone words |
|---|---|---|---|---|---|
| manuscript B | 65.8% | 65.3% | 61.3% | 54.0% | 53.6% |
| range of B | 62.5 to 69.5 | 62.1 to 69.8 | 58.3 to 65.0 | 51.2 to 56.7 | 50.8 to 59.3 |
| scribe's guide | 53.6 | 52.2 | 51.1 | 45.3 | 46.2 |
| Naibbe | 53.4 | 53.4 | 49.3 | 44.8 | 54.1* |
| S5a | 48.1 | 47.2 | 45.5 | 32.5 | 43.7 |
| S1 | 38.7 | 35.7 | 33.9 | 27.5 | 32.5 |
| P4 self-comparing | 52.5 | 52.6 | 48.9 | 44.9 | 43.7 |
| M7 A | 10.6 | 10.6 | 10.6 | 10.6 | 10.6 |
| median of all machines | 36.2 | 33.2 | 32.0 | 24.2 | 28.3 |
| machines in the range | 1 of 73 | 2 | 1 | 0 | 4 |

The number of different words is in the range for 24 to 34 machines of 73; just the words written once are missing. In no form with its own check did the discs or sheets approach the manuscript.

### The same when a machine's text is glued by the manuscript's habit

A machine's text is glued so that the space after a word drops out as often as the manuscript omits it after the same word (careful reading: 19% of spaces). This adds to the machine a rule read off the manuscript.

| | as the machine wrote it | glued, read as written | glued and carefully split |
|---|---|---|---|
| manuscript B | 65.8% (1,732 different) | | 61.3% (941) |
| M7 A | 10.6% (515) | 69.5% (1,704) | 57.1% (1,100) |
| S1 | 38.7% (1,259) | 68.0% (2,311) | 59.9% (1,327) |
| S5a | 48.1% (1,672) | 70.3% (2,706) | 63.3% (1,710) |
| Naibbe | 53.4% (2,222) | 71.5% (3,118) | 65.8% (1,920) |
| scribe's guide | 53.6% (1,436) | 71.4% (2,217) | 66.1% (1,199) |
| check: shuffled letters | 3.0% (297) | 76.6% (1,508) | 64.7% (763) |

After gluing, the share of words once is like the manuscript or higher for all 73 machines, even the check that writes 297 different words. The measure thus does not discriminate at all after gluing: gluing itself produces so many unique pairs that the stock does not matter. This confirms the narrower sentence of the review: the share of words once in written text does not exclude a machine that composes the written words from parts. Against a machine that writes whole words and fuses nothing it still holds. The careful cut does not return the glued pieces for a machine (it cuts by the pieces of the manuscript), so the third column is not "a machine without gluing".

## Languages by the same route

The largest text of each of the 83 language groups, the first 20,000 words, in three forms ([description](../distributed/korpusy/jazyky.md)). The remaining roughly 590 texts were not done in time.

Measures of 36 in the range of the manuscript (B):

| | as it is | glued | glued and split again (70 texts in Latin script) |
|---|---|---|---|
| language, median | 7 | 4 | 2 |
| nine texts of ten | 2 to 11 | 1 to 11 | 0 to 6 |
| most | 13 (Early New High German) | 12 | 10 |
| glued by the second rule | | 4 | 2 |
| the same text with words shuffled | 9 | 5 | 6 |
| the same with signs shuffled in words | 6 | 5 | 4 |

For comparison: another part of the manuscript 21 to 28, language A 17 to 24, scribe's guide 25, typical machine 10. **A language is farther from the manuscript than a typical machine and by gluing gets still farther.** A language with shuffled words is two measures closer to the manuscript than the language itself.

Measure by measure (medians of 83 texts; careful cut of B in brackets):

| measure | manuscript B | language, as it is | glued | glued and split | words shuffled: as it is / glued / split |
|---|---|---|---|---|---|
| word linkage (bits) | 0.005 (0.031) | 0.302 | 0.206 | 0.288 | 0 / 0 / 0.002 |
| different words in 9,000 | 1,732 (941) | 2,303 | 3,304 | 2,336 | 2,429 / 3,596 / 2,540 |
| of them once | 65.8% (61.3%) | 63.0% | 71.6% | 67.1% | 64 / 74 / 69% |
| word length | 4.50 (3.71) | 4.54 | 5.34 | 4.59 | |
| variance of length | 1.58 (1.63) | 2.47 | 2.72 | 2.73 | |
| seam (bits) | 0.245 (0.352) | 0.077 | 0.067 | 0.079 | 0.000 / 0.000 / 0.009 |
| ten most frequent words | 23.4% (33.9%) | 22.4% | 15.6% | 23.8% | |
| word entropy | 8.91 (7.50) | 9.35 | 10.45 | 9.13 | |

### Experiment 1: does a glued language begin to look like the manuscript?

No. Gluing omits 16% of spaces (the manuscript by the careful reading 17%).

- **Word linkage** falls to 71% (from 0.30 to 0.21 bits). The lowest glued text has 0.008, the upper edge of the range of the manuscript is 0.007; it is a Sanskrit medical text in verse, which has little even unglued (0.012). The second lowest unglued language has 0.075. The tie "short word → next word" is by gluing hidden inside the word only partly.
- **The vocabulary** grows (2,303 → 3,304 different words) and the share of words once rises from 63 to 72%. The manuscript has a smaller vocabulary than an unglued language; gluing moves a language away from the manuscript.
- **Word length and its variance** grow (4.5 → 5.3; 2.5 → 2.7); the manuscript has a variance of 1.6. A narrow word length gluing does not produce, on the contrary.
- **The seam** does not change (0.077 → 0.067); manuscript 0.245.
- **The ten most frequent words** cover less of the text (22 → 16%), the manuscript 23%.

The second gluing rule (by the order of frequent short words) gives the same to two significant digits. The answer does not hang on the rule.

### Experiment 2: does the cut return to a language what gluing took?

Almost everything, even though it returns only 58% of the omitted spaces (the second rule 50%; it splits 5% of unglued words). On the manuscript itself the careful cut returned 85 to 90%.

- **Word linkage** returns to 94% of the original value (0.29 of 0.30). Into the range of the carefully split manuscript (at most 0.044) got one text of 70, again that Sanskrit one.
- **A language with shuffled words** has after gluing and the cut a linkage of 0.002 bits. The cut thus does not produce linkage in a text without order.
- The project's sentence "after the cut the tie between full words is still almost zero" has survived this: a language to which the cut returns fewer boundaries than to the manuscript has the linkage back. The manuscript after the careful cut has 0.031 bits, a language 0.29, that is, ten times more.
- Limit: the manuscript's 0.031 bits after the cut is more than the 0.002 that the cut makes in a language without order. Whether it is the tie of a short piece to the word after it that the cut uncovered, or something that the word pattern produces, this experiment does not say; a language is cut by the syllable, the manuscript by the pattern.
- **Against itself:** a glued and split language has in the range of its unglued self 22 to 31 measures of 36 (ten texts in Latin script). Gluing and the cut thus spoil five to fourteen measures even where we know the answer.

### Which claims "no language has this" survived

Against what: 83 texts (one from each group), range B.

| claim | as it is | glued | glued and split |
|---|---|---|---|
| words do not link up | 0 texts of 83 in the range | 0 of 83 | 1 of 70 |
| seam | 6 of 83 in the range | 3 of 83 | 1 of 70 |
| narrow word length (variance) | 6 of 83 | 1 of 83 | 3 of 70 |
| share of words written once | 27 of 83 | 24 of 83 | 16 of 70 |
| a word once stands at the line start | 0 of 83 | 0 of 83 | 2 of 70 |
| bits per sign | 0 of 83 | 0 of 83 | 0 of 70 |
| preference of endings by blocks | 0 of 83 | 0 of 83 | 0 of 70 |

- **Holds everywhere:** words do not link up; bits per sign; preference of endings (which, however, is tailored to the signs of the manuscript and says little for Latin script).
- **Does not hold as "no language":** the seam as a number. In the range of B it is had by six texts: Amharic, Ge'ez, Maltese, Sardinian, Tagalog, Welsh. "No language has such a strong seam" thus does not hold; what holds is that most do not (median 0.077 against 0.245).
- **A narrow word length** is had by six texts (Amharic, Hebrew, Judeo-Arabic, Persian, Syriac, Vietnamese), mostly scripts without vowels or syllabic notation.
- **The share of words written once** is like the manuscript's in a third of languages; that was never "no language", but now it is measured by the same route.
- **The lowest linkage** among unglued languages is 0.012 bits (Sanskrit), not 0.020 as it stands in the overviews; those measured a different set of texts (503) with a different sample length.
- A word once at the line start a language cannot have: its lines are artificial here.

## Comparison in both directions

`metrics.similar(reference, text, form)`: how many measures of a text lie in the range of the reference. As written, 36 measures:

| text | in the range of B | in the range of A | B in its range | A in its range |
|---|---|---|---|---|
| A | 24 | | 25 | |
| hand 1 | 24 | 36 | 21 | 35 |
| hand 2 | 36 | 24 | 30 | 20 |
| hand 3 | 35 | 24 | 29 | 22 |
| scribe's guide | 26 | 15 | 20 | 10 |
| S5a | 17 | 18 | 15 | 13 |
| Naibbe | 16 | 18 | 8 | 10 |
| S1 | 14 | 18 | 10 | 11 |
| M7 A | 11 | 9 | 10 | 7 |
| Latin (two texts) | 7, 7 | 7, 9 | 6, 7 | 9, 8 |
| Italian (two texts) | 9, 8 | 9, 7 | 7, 4 | 8, 3 |
| Early New High German | 13 | 11 | 8 | 7 |
| Old Czech | 9 | 9 | 5 | 10 |
| Hebrew | 6 | 10 | 6 | 10 |
| Arabic | 5 | 9 | 5 | 6 |

- The machines are here one text each (the first text of a machine), so the numbers differ slightly from the medians above.
- **The nearest neighbours of the manuscript outside the manuscript:** for language B the scribe's guide (26 and 20), then S5a; for language A the machines S5a, S1 and Naibbe (18) and from languages Occitan (A in its range 12). No language is closer to B than 13.
- After the careful cut (languages glued and split): scribe's guide 28 and 28, languages 0 to 5.
- The machines S1, S5a and Naibbe are closer to language A than B, though their tables are read off B.
- The table is in the output `data/metrics/compare_run.txt`.

The ruler between real texts and what follows from it for A and B is in the [comparison](../distributed/korpusy/srovnani.md#a-ruler-between-languages): A and B have 24 and 25, two works in the same tongue 18 to 25, related languages 13 to 21, unrelated 8 to 12. A and B thus differ like two texts in one tongue by two authors about two things, not like two languages. Six pairs and measures tailored to the manuscript are a weak ruler; I read no more from it.

## Exclusion of ciphers in the new form

Three of four classes from [the exclusion after the cut](vylouceni_po_rezu.md) I ran on the form "into standalone words" (`scripts/archive/analysis/recheck_exclusions.py --forms standing`, outputs `data/results/2026-10-04_recheck/*_standing.txt`). The old scripts really read the split text: in form B they see 26,109 words instead of 23,188. None of them stores its results. The split to the end was not measured, it is not a corpus.

| class | measure | as written | careful | into standalone words | check |
|---|---|---|---|---|---|
| rearrangement of words | tie of words side by side / one below another (thousandths of a bit), B | 178 / 20 | 372 / 40 | 275 / 30 | Latin in lines 207 / 4, by columns 8 / 166 |
| rearrangement of words | tie in a line at distance 1 / 2 / 3 / 4, B | 138 / 23 / 10 / −1 | 283 / 38 / 3 / −3 | 204 / 23 / 2 / −9 | the same text shuffled in a line 8 to 17 |
| rearrangement of columns | word above → word below, all shifts | −0.009 to 0.008 | −0.015 to 0.012 | −0.014 to 0.015 | texts by columns at least 0.068 |
| filler | almost certain signs | 9.6% | 9.6% | 9.6% | languages 0 to 3% |
| key by pages | preference sides within a hand, endings moved | 0 / 0 / 0 | 2 / 5 / 2 | 0 to 2 in the output | planted turn of eight endings: from above +400 |

- **All three exclusions hold in this form too,** with the same weight as after the careful cut. Words link up side by side, not one below another; the share of almost certain signs does not change by the cut; a planted key the test sees and the manuscript does not have it.
- The numbers lie between written text and the careful cut, as they should: this form cuts less.
- **Passwords in short** I did not re-measure (about 500 extra cipher entries). Already after the careful cut that test had no power on the whole split text.
- The rows "shuffled in a line" in the output `line_order.txt` came out differently for the old forms than last time (one random generator for the whole output, a form was added); the real lines are the same.

## What is weak or unfinished

- **Languages:** one text per group measured (83), not all roughly 670; null forms for 147 of 166 texts.
- **Verification of stored runs** is only on one text of a machine: all 73 machines (the first text of each) written again and measured; every number came out the same as stored (`data/metrics/verify_run.txt`). The other texts of machines (749 runs) are not verified.
- **Comparison with the old count:** the function `similar` gives for 814 of 822 stored runs the same list of measures as the old computation; eight differ, probably by rounding the table to four digits. Not verified one by one.
- **The check `earn`:** two texts from each check; the third valid place I do not take seriously. A measure on the edge of the range may fall out with a different seed.
- **The search for spaces:** one model, one setting. Another model could do better on languages and the corpus could then be added; this one cannot.
- **Gluing a language by word length** is a substitute: the manuscript fuses by which piece it is and a language has no such pieces.
- **The cut of a language** uses a syllable instead of the pattern and returns 58% of boundaries against 85 to 90% for the manuscript; experiments 1 and 2 are therefore stricter to a language than to the manuscript, which helps the conclusion about linkage, not harms it.
- **Samples of interrupted text** take a line as it is in the transcription; a piece of writing as a separate line was not measured.
- **The cut into standalone words for a machine** takes the words standing standalone from the machine's text (20,000 words), for the manuscript from the whole paragraph text (34,000). That is why "the manuscript as a machine" has in that form 33 measures of 36, not 36.
