# A rotating grille changed by sheets: a period test assembled from the beginning of a sheet

*5 and 6 Oct 2026. A test requested by the [third review](recenze_2026-10-06.md) (finding 1): it had not yet been run on the manuscript. Script `scripts/archive/analysis/sheet_period.py`, outputs `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_power/sheet_period_power_run.txt` (power), `data/results/2026-10-06_sheet_period/sheet_period_run.txt` (manuscript), `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt` (a second look at what stood out), `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_example/sheet_period_example.txt` (example). The stored lines of the runs are in `data/sheet_period/`. The shared chapters (`EXPERIMENTY.md`, `docs/FACTS.md`, `CHANGELOG.md`, `SIFRA.md`, `HYPOTHESES.md`, `docs/archiv/KARTA_2026-10-29.md`) I did not change; proposals of lines and sentences are at the end.*

## In brief

- **Verdict: with this test and with so many sheets it cannot be decided.** A grille changed by sheets the test does not see under the conditions of the manuscript, even when I plant it there myself and leave the word count exact. A negative result on the manuscript therefore does not exclude the grille.
- **Why.** The review saw the grille of machine S1 because it knew which sheet has which size and summed sheets of the same size. In the manuscript nobody knows that. When the test has to find the size of a sheet itself, it hits it for text written over the list S1 on 4 to 8% of sheets (chance 2.7%) and against a shuffled text it comes out positive as often as the same text without a grille.
- **One narrow thing can be excluded, weakly:** for hand 3 (eight large sheets) a grille over text where the written word is a word of a language one to one and not a single word was lost in copying. The test found it for all six texts (4.4 to 21 deviations), the manuscript has at most 2.0. One lost word per sheet is enough and the certainty is gone (1.7 to 11.5).
- **The manuscript itself:** in the main tests (unit sheet, 36 combinations of hand, form of text and view of the word) nothing that would survive: of 108 values three are at 3.4 and above (4.1; 3.4; 3.6) and at the second look with 150 shufflings of them 2.2 to 2.4 remained against the stricter null and 0.4 to 1.7 against shuffled lines. Sizes 9, 16, 25 and 36 stand out nowhere (at most 2.8).
- **What came out in addition:** the first null did not hold the first line of a paragraph and the test from the beginning of a paragraph fell for that for hand 3 (9.0 deviations, after the correction 2.3 and 0.7). It is a known trap (the first line of a paragraph has `p` and `f` instead of `k` and `t`).
- **What would be needed** for a grille by sheets to be excluded: to know from elsewhere which sheets belong together, to have several thousand words per size and to count words with an error of at most about one in 300. Fused words (17.9% of written words) give after the cut about ten errors per 300 words.

## What the grille does

A rotating grille is a square with cut-out windows. It is laid on a sheet, the first words of the text are written into the windows line by line, the grille is turned by a quarter turn, writing continues, and after four positions the square is full. Then the square is copied line by line into the book. The words stay the same, only their order changes, and in each square in the same way.

An example on the Latin sentence *aqua vitae bis in die recipe radicem et folia (salviae)* and a grille of 3 × 3 (nine cells, the tenth word already belongs to the next square). The windows are cut out in the first line in the middle, in the second in the middle and in the third on the left (`data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_example/sheet_period_example.txt`):

| position | first line | second line | third line |
|---|---|---|---|
| 1 | · *aqua* · | · *vitae* · | *bis* · · |
| 2 | *in* aqua · | · vitae *die* | bis · · |
| 3 | in aqua *recipe* | · vitae die | bis *radicem* · |
| 4 | in aqua recipe | *et* vitae die | bis radicem *folia* |

Into the book is copied: **in aqua recipe et vitae die bis radicem folia**. The words *aqua* and *vitae*, which in speech stand side by side, are now three places apart, *radicem et folia* is scattered over the eighth, fourth and ninth place. Whoever reads line after line does not see that the words link up. Exactly this is what the manuscript does: neighbouring words in it do not link up (`docs/FACTS.md` C12 to C14, P46).

But the grille leaves a trace. In each square the first word of the text lies on the second place and the second word on the fifth. Words that belong together in speech thus always stand in the written text at the same places of the square and at the same distance. The period test looks for exactly this.

## What the test measures

I did not invent the measure, it is the one from `scripts/archive/analysis/grille_test.py` and the script calls its functions:

1. For each pair of words it is computed how much more often the second word stands one to 24 places after the first than their frequencies would give.
2. The text is split into blocks of N words. For each place in a block it is summed how much the word at that place and the words after it belong together.
3. When N corresponds to the size of the grille, some places of the block stand out (where the grille places side by side words that belong together). When N does not fit, everything is blurred. The measure says how bumpy that profile is, that is, how much the place of a word in the block says about which words stand around it.

Every N from 4 to 40 is tried. The number is read against shuffled forms of the same text and given in their standard deviations. Because the best N of 37 is chosen, every shuffling goes through the same selection; the selection is thereby accounted for.

Three forms of the test:

- **common size:** all sheets of a hand are assembled with the same N. A grille on a quarter of the sheets shows more weakly.
- **by sheets:** each sheet separately, for each its best N is taken and the values are averaged. That is "the size of the sheet is unknown".
- **shared size:** for each N a quarter of the sheets that have it highest is summed. It corresponds to the idea that there are several groups of sheets and each has its size.

Each once more only with the sizes of a square grille (9, 16, 25, 36).

## Why the old test was blind

The old test assembled a whole hand with one N from the first word to the last. A sheet of machine S1 has 300 words and 300 is not a multiple of 9, 16 or 36, so the squares of each next sheet began elsewhere and the trace cancelled itself. It tried only N = 8, 12, 16 and further by fours, so not 9 and 25 at all. And it had no check that would hold the place of a word in a line.

Here it is counted from the beginning of each unit anew, every N is tried and the check on the place in a line holds.

## What a unit is

A scribe who writes through a grille begins filling it anew somewhere from the first window. Where, we do not know. I try six possibilities:

| unit | what it is | what it assumes |
|---|---|---|
| sheet | a large piece of parchment folded in half; quire and sheet by the transcription, pages in the order of the book | the scribe wrote sheet by sheet; **the main test** |
| side of a sheet | two pages that lie side by side on an unfolded sheet, the left first | he wrote on the unfolded sheet, one side after the other |
| page | | the grille begins with each page |
| paragraph | | it begins with each paragraph |
| block from the beginning of a line | the next block begins at the first beginning of a line after the preceding block | a square is always finished and a new one begins with a line |
| page by columns | the first words of all lines, then the second words… | the text was read from top to bottom |

Each unit is also counted from the end ("backwards"). The size N is either one per hand, or free for each sheet. A square copied by columns instead of by lines the test sees the same (the measure does not care how the words inside a block are shuffled); verified by planting.

Sheets for hand 1 number 27 (146 to 913 words, median 344), for hand 2 eleven (396 to 1,665, median 1,048), for hand 3 eight (535 to 2,267, median 1,576).

## Forms of the text and what each assumes

The test needs to know which word from the beginning of a unit is which. That is its weak point: the manuscript has fused words and uncertain spaces. That is why it runs on six forms of the text (line f34v.6, `|` is a cell boundary):

| form | words (hands 1 / 2 / 3) | what it assumes | example |
|---|---|---|---|
| as written | 10,584 / 10,847 / 11,765 | a cell is a word as the scribe wrote it; every space of the transcription is counted, even an uncertain one | `pchedar \| chear \| … \| lr \| ar \| chedain` |
| certain spaces only | 9,837 / 10,109 / 10,895 | an uncertain space of the transcription is not a space | `… \| chedy \| lrar \| chedain` |
| cleaned | 10,584 / 10,847 / 11,765 | as written, only without the extra sign before the first word of a line | `chedar \| chear \| …` |
| carefully split | 11,968 / 12,829 / 14,334 | a cell is a word of the pattern; a fused word is two cells | `ched \| ar \| chear \| … \| l \| r \| ar \| ched \| ain` |
| freely split | 12,491 / 13,262 / 14,948 | the same, the upper limit of the cut | `che \| dar \| chear \| …` |
| into standalone words | 11,835 / 11,985 / 13,410 | a cell is a word that the manuscript also writes alone | `chedar \| chear \| …` |

In all of them the free variants of signs are merged (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`). An unreadable word and a word excluded as noise stay in the count as an empty cell; if it dropped out, it would shift the counting. The form "certain spaces only" the corpus system does not have, I built it in the script from the column of spaces.

A word is taken in two views: whole, and without the beginning (`qo`, `o`, `d`, `y`, `s`). Machine S1 namely adds the beginning only at copying according to the preceding word, so only the remainder belongs in a window.

## Checks

**A null that holds the place in a line** (main). Words are shuffled inside a page, but only between places of the same class: which word from the beginning of a piece of writing (a line, or part of a line beside a drawing) it is, whether it is last in the piece, and whether it is the first word of a paragraph. It thus holds what makes the line margins special (`docs/FACTS.md` A21, A26, A35, E23), and the preference of the page too. It moves 75 to 97% of words.

**A null that holds only the sheet.** Words are shuffled freely inside a sheet. It shows how much of the result is made by the place in a line itself.

Both thirty times.

**Two stricter nulls for the second look** (150 shufflings, only for values that stood out): the first null supplemented by the first-paragraph-line words staying in the first lines; and whole lines shuffled among lines of the same length on the page, which also holds what the words of one line have in common.

## Prediction before measuring the manuscript

Written down on the evening of 5 Oct 2026, after writing the script and after a trial run with three shufflings on one hand and one form (hand 3, carefully split text; three shufflings are not enough for any number, they only verified that the script finishes). The power run was at that moment still computing, the run on the manuscript had not begun.

**What I expect.**

1. Against the null that holds the place of a word in a line, nothing comes out in the main tests (unit sheet, reading forward, whole hand; 3 hands × 6 forms of text × 2 views of the word, that is, 36 tests of common size and 36 tests by sheets): deviations between −2 and +2, values with p up to 0.05 about as many as chance gives (around two of 36), none above 3.4. The best sizes will be scattered between 4 and 40 and will not converge on 9, 16, 25 and 36.
2. Against the looser null (words shuffled freely inside a sheet) a positive signal comes out where blocks are counted from the beginning of a line, where a page is read by columns and where a unit is counted from the end (the last words of lines and paragraphs are special). Most for hands 2 and 3 and for the split forms of text, at small sizes. It is the place of a word in a line (FAKTA E23) and against the first null it disappears.
3. Power: a planted grille the test will see best for hand 3 (eight large sheets, 500 to 2,300 words), worst for hand 1 (27 sheets of about 340 words). Three lost words per sheet will hide it for hand 1. Gluing a sixth of the spaces will hide it for all hands, even after the cut, because the cut returns only 85 to 90% of boundaries and over tens of words the counting drifts apart.

**What follows in advance.** The verdict will most likely be twofold: for the reading "window = word as written" a grille by sheets can be excluded at least for hand 3, for the reading "window = word of the pattern and the scribe fused words when copying" this test cannot decide it.

**What would surprise me.**

- A deviation above 3.4 in some main test against the null holding the place in a line.
- A test by sheets positive for hand 3 and the best sizes of sheets on two to four numbers (for a planted grille this happens).
- A signal that is in the text as written and disappears after the cut (that would speak for window = written word), or the other way round, and that holds in both views of the word.
- A positive test by sheets without a favourite size: that would not mean a grille, but some order of words that the manuscript by the measurements so far does not have.

**What changed after the prediction was written, before the run on the manuscript.** The first lines of the power run showed that for hand 1 the test does not see even a clean grille. I therefore added two forms of the test (shared size; only sizes 9, 16, 25, 36) and ran the power again from the start. I did not change the prediction.

**How the prediction turned out.**

- Point 1 came out roughly: medians +0.1 (common size), +0.5 (by sheets) and 0.0 (shared); p up to 0.05 are had by 2, 3 and 1 tests of 36. "None above 3.4" did not come out: two are above (4.1 and 3.6) and one exactly on the edge (3.40); the second look knocked them down to 2.2 to 2.4.
- Point 2 came out for blocks from the beginning of a line (counted from the end: 17 tests of 36 with p up to 0.05 against the looser null, 4 against the main) and for a paragraph. It did not come out for a page read by columns (0 and 3 of 36).
- Point 3 I overshot. I expected the test to see a clean grille for all hands and that only errors would hide it. For hand 1 it does not see it at all and for text written over the list S1 for no hand.
- "What follows" came out only in a small part: for hand 3 only a grille over words of a language one to one can be excluded, not a grille of machine S1.
- The fourth surprise partly happened: tests by sheets are mildly positive against the main null more often than chance gives (34 of 432 instead of 14), and they do not have a favourite size. See below.

## Power: does the test see a planted grille under the conditions of the manuscript?

I planted a grille into text where I know the answer, and laid the text out into the real sheets, pages and lines of each hand (the same number of words per sheet, the same line lengths). The size of the grille alternates by sheets: 9, 16, 25, 36. The last square of a sheet stays unfinished as for S1.

- **Text L:** words of a real text as they are (six texts: a Latin herbal, Tagalog, Albanian, Italian, Old Czech, Early New High German). The best possible case: the written word is a word of the language.
- **Text S:** the same text written over the list of machine S1 (frequent words on the cells of the table, the others shortened), with the word beginnings and copying rules of S1. That is the machine for whose sake the test arose. It is read in the view "without the beginning".
- **Text M:** the words of the hand itself, shuffled inside a sheet and pulled through a grille. Here the test must show nothing.

Each trial is measured against 20 shufflings that hold the place in a line. "Beats all shufflings" happens by chance in one trial of 21. The chance that a sheet hits its size is 1 in 37, that is 2.7%.

### Hand 3 (8 sheets, median 1,576 words)

| text and condition | by sheets: beats all shufflings | by sheets: deviation (median) | sheets that hit their size | shared size: beats all | sizes known: value at the correct size, median (range) |
|---|---|---|---|---|---|
| L, grille, count exact | **6 of 6** | +6.8 (4.4 to 21.0) | 31% | 5 of 6 | +7.8 (+2.2 to +36.7) |
| L, 1 word per sheet lost or added | 5 of 6 | +4.9 (1.7 to 11.5) | 21% | 4 of 6 | +4.0 |
| L, 2 words | 6 of 6 | +4.6 (2.5 to 11.1) | 27% | 5 of 6 | +3.9 |
| L, 3 words | 3 of 6 | +3.1 (0.6 to 26.0) | 15% | 2 of 6 | +3.7 |
| L, **without a grille**, in speech order | 3 of 6 | +2.5 (0.2 to 7.5) | 0% | 3 of 6 | |
| S, grille, count exact | 3 of 6 | +2.1 (−0.9 to 5.9) | 8% | 3 of 6 | +2.0 (−1.0 to +13.2) |
| S, 1 word | 1 of 6 | +1.3 | 2% | 2 of 6 | +1.6 |
| S, 2 words | 2 of 6 | +1.9 | 6% | 2 of 6 | +1.2 |
| S, 3 words | 1 of 6 | +1.9 | 12% | 1 of 6 | +1.4 |
| S, **without a grille** | 3 of 6 | +2.3 (−0.9 to 4.2) | 0% | 3 of 6 | |
| S, glued, as written | 1 of 6 | +1.5 | 6% | 1 of 6 | +0.8 |
| S, glued and split as the careful cut | 2 of 6 | +0.7 | 4% | 1 of 6 | +0.3 |
| S, glued and split as the free cut | 1 of 6 | +0.7 | 0% | 0 of 6 | +0.1 |
| M (shuffled words of the hand) | 0 of 4 | +0.2 | 12% | 0 of 4 | +0.9 |

### Hand 2 (11 sheets, median 1,048 words)

| text and condition | by sheets: beats all shufflings | by sheets: deviation (median) | sheets that hit their size | shared size: beats all | sizes known |
|---|---|---|---|---|---|
| L, grille, count exact | 4 of 6 | +3.9 (−1.0 to 35.4) | 27% | 3 of 6 | +8.6 (+2.0 to +40.1) |
| L, 1 word | 2 of 6 | +1.3 | 17% | 1 of 6 | +4.5 |
| L, 2 words | 3 of 6 | +2.0 | 18% | 1 of 6 | +3.4 |
| L, 3 words | 3 of 6 | +2.4 | 18% | 3 of 6 | +3.5 |
| L, without a grille | 2 of 6 | +1.5 | 0% | 3 of 6 | |
| S, grille, count exact | 2 of 6 | +1.7 (0.1 to 8.5) | 5% | 2 of 6 | +3.3 (0.0 to +12.0) |
| S, 1 word | 3 of 6 | +2.4 | 5% | 3 of 6 | +1.9 |
| S, 2 words | 3 of 6 | +1.9 | 9% | 2 of 6 | +1.6 |
| S, 3 words | 1 of 6 | +0.2 | 3% | 1 of 6 | +0.7 |
| S, without a grille | 4 of 6 | +3.0 | 0% | 0 of 6 | |
| S, glued, as written | 2 of 6 | +0.8 | 3% | 1 of 6 | +0.4 |
| S, glued, careful cut | 2 of 6 | +1.7 | 2% | 2 of 6 | +0.6 |
| S, glued, free cut | 1 of 6 | +0.6 | 0% | 2 of 6 | +0.4 |
| M | 0 of 4 | −1.0 | 7% | 0 of 4 | +1.2 |

### Hand 1 (27 sheets, median 344 words)

| text and condition | by sheets: beats all shufflings | by sheets: deviation (median) | sheets that hit their size | shared size: beats all | sizes known |
|---|---|---|---|---|---|
| L, grille, count exact | 1 of 6 | +0.5 (−1.5 to 9.8) | 13% | 1 of 6 | +6.1 (+1.6 to +35.0) |
| L, 1 word | 1 of 6 | +0.2 | 7% | 1 of 6 | +2.7 |
| L, 2 words | 2 of 6 | +1.0 | 9% | 2 of 6 | +1.8 |
| L, 3 words | 1 of 6 | +0.1 | 9% | 2 of 6 | +2.4 |
| L, without a grille | 1 of 6 | +0.6 | 0% | 1 of 6 | |
| S, grille, count exact | 2 of 6 | +0.9 (0.0 to 3.8) | 4% | 1 of 6 | +2.3 (−0.5 to +9.8) |
| S, 1 word | 3 of 6 | +1.6 | 4% | 1 of 6 | +2.6 |
| S, 2 words | 2 of 6 | +0.9 | 6% | 1 of 6 | +1.2 |
| S, 3 words | 1 of 6 | +0.4 | 1% | 1 of 6 | +1.4 |
| S, without a grille | 2 of 6 | +1.3 | 0% | 3 of 6 | |
| S, glued, as written | 0 of 6 | +0.5 | 3% | 1 of 6 | +0.4 |
| S, glued, careful cut | 0 of 6 | +0.6 | 2% | 1 of 6 | +0.9 |
| S, glued, free cut | 0 of 6 | +0.5 | 2% | 1 of 6 | +1.1 |
| M | 0 of 4 | −0.4 | 4% | 0 of 4 | +0.4 |

The test of common size (one N for all sheets) is weaker still: the best N is the correct size for text L in 1, 2 and 4 trials of 6 (hands 1, 2, 3) and for text S in 0, 1 and 2. Other sizes (12, 15, 20, 28), a new cut-out of the grille on each sheet and a square copied by columns turned out for text S the same as the basic grille; only a few sheets (4, 8, 16) worse. Everything is in the output.

### What the tables say

1. **When I know the sizes of the sheets, the grille is visible** (the last column): for words of a language +6 to +9 by the median, for the list S1 +2 to +3. That is the number of the review, lower under the conditions of the manuscript.
2. **When I do not know them, I see it only for hand 3 and only for words of a language.** There the test found it in all six texts and a third of the sheets hit their size. For hand 2 in four texts of six, for hand 1 in one.
3. **For the list S1 I do not see it for any hand.** The test comes out positive for 2 to 3 texts of 6, but just as often it comes out positive also for **the same text without a grille** (2, 4 and 3 of 6). The test by sheets namely reacts to any order of words, not only to a grille; a grille is told from a mere order only by the sheet hitting its size, and for S1 this happens on 4 to 8% of sheets. The list S1 fuses rare words into a few hundred cells and draws word beginnings by lot, so little of the ties between words remains.
4. **Gluing and the cut hide the grille completely.** When 13.6% of spaces are omitted, the counting is off at 41 places of 300 words; after the cut with the errors of the careful rule at 9.5 places, after the free one at 27. Already three errors per sheet the test does not survive.
5. **Shuffled words of the manuscript showed nothing** (0 of 4 for all hands), so the test does not invent a grille.

**Conclusion on power, before it is the manuscript's turn:** a null result on the manuscript will not mean that there is no grille by sheets. It will mean only what is in point 2.

Two notes on how the power was measured:

- On the planted text I did not run the real cut, but imitated its measured errors (careful: returns 87.5% of glued places and cuts 1.8% of whole words wrongly; free 88.5% and 8.9%). The real rules of the cut are read off the manuscript and on a foreign text they cut something else: for S1 they cut its shortened words with a prefix. I tried it on one text and the counting was off at 17 to 47 places per sheet.
- I built the test again according to the description of the review (its auxiliary scripts have not survived). On the same 64 sheets of 300 words my test gives at the correct size 2.1 to 17.0 (Tagalog 2.1 / 5.5 / 17.0 / 7.8; Albanian 6.6 / 12.1 / 12.9 / 13.7; Latin herbal 5.8 / 8.8 / 8.9 / 7.0), the review states 10.5 to 33. The order of magnitude fits, the numbers are about a third to a half lower and why I did not trace (a different layout into lines, merged variants of signs, a different cut of the word beginning, a different cut-out of the grille). This comparison is only a marginal trial, it is not in the outputs.

## The manuscript

### Main tests: unit sheet, reading forward, whole hand, null holding the place in a line

Deviations from shuffling. In each cell "whole words / without the beginning".

| hand | form of text | common size | by sheets | shared size |
|---|---|---|---|---|
| 1 | as written | +0.8 / −1.3 | −0.9 / +2.4 | −0.1 / +1.4 |
| 1 | certain spaces only | 0.0 / +2.7 | 0.0 / +1.1 | −1.5 / +0.1 |
| 1 | cleaned | +0.3 / +0.2 | +0.9 / **+3.4** | +0.7 / **+3.6** |
| 1 | carefully split | −1.1 / +0.4 | −1.5 / +0.5 | −1.4 / −0.8 |
| 1 | freely split | +2.1 / +2.3 | −0.9 / +1.0 | −0.4 / +2.3 |
| 1 | into standalone words | +0.2 / +0.3 | +0.9 / +0.5 | −1.1 / +1.7 |
| 2 | as written | −0.1 / +0.6 | +0.9 / +1.4 | +0.7 / +0.9 |
| 2 | certain spaces only | +1.5 / +0.9 | 0.0 / +1.2 | +1.0 / +0.7 |
| 2 | cleaned | −0.8 / −0.1 | 0.0 / +1.4 | −0.8 / 0.0 |
| 2 | carefully split | −0.4 / −0.5 | +0.1 / +0.6 | −0.2 / +0.1 |
| 2 | freely split | +1.5 / −0.9 | +1.9 / +1.9 | +0.6 / −0.3 |
| 2 | into standalone words | −1.6 / +0.1 | +0.5 / +0.1 | −1.4 / −0.7 |
| 3 | as written | +0.5 / −0.5 | +2.0 / +1.5 | −0.1 / −0.9 |
| 3 | certain spaces only | **+4.1** / +0.7 | +0.2 / −0.1 | +1.2 / −0.6 |
| 3 | cleaned | −0.5 / −0.6 | +1.0 / −0.1 | +1.5 / −1.1 |
| 3 | carefully split | −1.8 / −0.9 | −0.2 / −0.1 | +0.3 / −0.1 |
| 3 | freely split | −0.7 / −0.3 | −0.1 / −0.5 | +0.7 / +0.5 |
| 3 | into standalone words | +1.5 / +0.1 | −1.3 / −0.2 | −0.3 / +1.2 |

- Medians of 36 tests: +0.1, +0.5 and 0.0. With thirty shufflings the smallest possible p is 1/31; chance gives it for 1.2 tests of 36, it came out for 2, 3 and 1.
- Only sizes 9, 16, 25 and 36: at most +2.8 (common), +1.2 (by sheets), +1.7 (shared); p up to 0.05 for 2, 0 and 0 tests.
- The best N of the common test: 5 and 26 four times, 30 three times, the others scattered. Size 16 twice, 9, 25 and 36 at most once.
- Three bold values I re-measured with 150 shufflings and stricter nulls:
  - hand 3, certain spaces only, whole words: +4.1 at N = 15 → +2.2 (p 0.040), this time at N = 5, and +0.7 against shuffled lines. The size changed between runs, it is noise.
  - hand 1, cleaned, without the beginning: by sheets +3.4 → +2.4 (p 0.020) and +1.7; shared size 7 has +3.6 → +2.2 (p 0.033) and +0.4. Seven words is for hand 1 an ordinary line length, so I read it as a line, not a grille; it is not verified.

### Other units

Each row is 36 tests (3 hands × 6 forms × 2 views), the null holding the place in a line. Deviation: median (lowest to highest); after it the number of tests with p up to 0.05 (chance 1.2).

| unit | common size | by sheets | shared size |
|---|---|---|---|
| sheet | +0.1 (−1.8 to +4.1); 2 | +0.5 (−1.5 to +3.4); 3 | 0.0 (−1.5 to +3.6); 1 |
| sheet backwards | −0.1 (−2.5 to +2.9); 2 | +0.5 (−1.4 to +3.8); 2 | +0.2 (−1.3 to +4.6); 1 |
| side of a sheet | +0.4 (−1.8 to +4.6); 5 | +0.3 (−2.1 to +4.1); 3 | +0.2 (−1.3 to +4.3); 1 |
| side of a sheet backwards | +0.4 (−2.6 to +4.1); 1 | +0.4 (−1.8 to +4.0); 4 | −0.1 (−1.7 to +3.8); 2 |
| page | +0.2 (−2.2 to +3.7); 4 | +0.4 (−1.2 to +2.9); 3 | +0.1 (−1.2 to +1.9); 0 |
| page backwards | +0.2 (−1.7 to +5.6); 1 | +0.4 (−1.8 to +3.3); 2 | +0.1 (−1.3 to +1.8); 1 |
| paragraph | +0.3 (−1.2 to **+9.0**); 6 | +0.4 (−1.4 to +5.2); 4 | +0.1 (−1.4 to +3.2); 1 |
| paragraph backwards | +0.1 (−2.2 to +3.1); 1 | +0.4 (−1.6 to +4.4); 3 | +0.4 (−1.9 to +2.8); 1 |
| block from the beginning of a line | +0.2 (−2.1 to +2.7); 0 | +0.6 (−1.4 to +2.8); 4 | +0.4 (−2.1 to +3.3); 3 |
| block from the end of a line | +0.1 (−2.7 to +4.6); 4 | +0.7 (−3.5 to +3.9); 4 | +0.3 (−2.2 to +4.3); 4 |
| page by columns | −0.3 (−1.5 to +2.5); 1 | +0.1 (−2.0 to +1.6); 0 | 0.0 (−1.9 to +2.7); 2 |
| page by columns backwards | 0.0 (−2.0 to +2.0); 0 | −0.5 (−2.3 to +2.8); 2 | −0.4 (−2.1 to +3.5); 1 |

Altogether against this null: common size has p up to 0.05 for 66 tests of 1,152 (5.7%, chance 3.2%; I count sections too), by sheets for 34 of 432 (7.9%), shared size for 18 of 432 (4.2%). Tests by sheets are thus positive about twice as often as chance gives. They do not have a favourite size, however: the best N of the sheets are scattered from 4 to 40.

Against the looser null (sheet only) it is as predicted: blocks from the end of a line 17 tests of 36 with p up to 0.05 and the highest deviation 16.4, paragraph 9 of 36 and 11.3. That is the place of a word in a line and the first line of a paragraph.

### A second look at what stood out

Eleven values of several thousand that were highest, again with 150 shufflings against two stricter nulls (`data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt`). The first number is the original, the second against the null with the first line of the paragraph, the third against shuffled whole lines.

| what | originally | first line held | whole lines shuffled |
|---|---|---|---|
| hand 3, freely split, without the beginning, from a paragraph, common size | +9.0 (N 38) | +2.3 (N 19) | +0.7 |
| hand 3, carefully split, without the beginning, from a paragraph | +5.1 | +0.6 | −0.6 |
| hand 2, carefully split, whole words, baths, from a paragraph | +5.6 (N 15) | +3.3 (p 0.013) | +2.7 (p 0.020) |
| hand 2, freely split, whole words, herbs, side of a sheet | +7.8 (N 4) | +3.9 (p 0.007) | +2.0 (N 14) |
| hand 1, freely split, without the beginning, pharmacy, sheet | +6.6 (N 5) | +3.2 (p 0.020) | +1.3 |
| hand 3, certain spaces only, whole words, block from the end of a line | +5.7 (N 12) | +4.0 (p 0.007) | +2.1 (p 0.040) |
| the same, by sheets | +3.8 | +4.0 (p 0.007) | +3.7 (p 0.007) |
| hand 2, freely split, without the beginning, page backwards | +5.6 (N 36) | +3.4 (p 0.007) | +2.0 (p 0.053) |
| hand 1, as written, whole words, side of a sheet, by sheets | +4.1 | +1.6 | +1.2 |
| hand 1, certain spaces only, pharmacy, page | +5.1 (N 16) | +2.0 (p 0.020) | +3.1 (p 0.013) |

- **The paragraph for hand 3 was an error of the null.** The first line of a paragraph has different words (with `p` and `f`) and my first null scattered them over the page. When they stay in the first lines, 9.0 becomes 2.3.
- **Nothing holds above 4 against both stricter nulls.** Closest is hand 3, certain spaces only, blocks from the end of a line: by sheets +4.0 and +3.7 (p 0.007, that is, below all 150 shufflings), common size 12 has +4.0 and +2.1. Twelve words is for hand 3 the line length, so a block counted from the end of a line is the line itself and the test measures the place of a word from the end of a line. My nulls do not hold that entirely (they hold the place from the beginning and whether the word is last). The best N of the sheets are scattered (6, 12, 21, 22, 24, 26, 37, 38) and the shared size does not stand out (+1.6 and +1.4).
- These values are chosen as the highest of several thousand tests. With 150 shufflings the smallest possible p is 0.007 and that is not enough for a correction for so many trials; I read them as "not refuted, but nothing that would point to one size".

### Why tests by sheets are mildly positive

This is my reading, not a measurement. The test by sheets reacts to any order of words, not only to a grille: text without a grille in speech order raises it to +0.6 to +3.0 (medians of the six rows "without a grille" in the power tables). The manuscript has by the median around +0.4 and at most around +4 to +5. A null that shuffles words by page also removes things that are known to be in the manuscript and unrelated to a grille: words of one line share an ending, the same core returns within three or four words, frequent words come in clusters. Against a null that holds whole lines, positive values decrease, but not for all. What of this is a line and what a paragraph I did not measure.

## What this excludes and what not

**Excludes, weakly** (six texts, one hand, twenty shufflings per trial):

- For hand 3 a grille changed by sheets over text in which the written word corresponds to a word of a language one to one and the number of words between the beginning of a sheet and the word has not changed. The planted one gave 4.4 to 21.0 deviations for all six texts; the manuscript has in twelve combinations of form and view −1.3 to +2.0.

**Does not exclude:**

- A grille over text written over a list (machine S1) for no hand. The test does not see it even planted, even without a single error.
- A grille for hands 1 and 2 at all (for hand 2 found in 4 texts of 6 even in the best case, for hand 1 in one).
- A grille at whose copying a word per sheet or more was lost or added, and thus no grille if the scribe fused words and the cut returns them with today's error (about ten places per 300 words).
- A grille larger than 40 cells and a grille where words that belong together lie farther than 24 places apart.
- A grille laid on a page so that a square takes several lines one below another and only a few words in a line (the cells of one square then do not follow one another in the transcription). The test did not look for that at all. Reading a page by columns is only a coarse substitute.

**What would be needed:**

1. To know from elsewhere which sheets have the same size (a mark on the sheet, the order in a quire). With that knowledge even the grille of S1 is visible, if there is enough text per size: the review had 4,800 words per size, the hands have 2,600 to 3,400.
2. To count words with an error of at most about one in 300. The cut of fused words cannot do that.
3. Or a measure that does not need counting: whether words belong together up to distance N, wherever they stand. That, however, would not tell a grille from a free order of words.

## Limits

- The power is from six texts and 20 shufflings per trial; "beats all shufflings" has itself 4.8% false findings and fractions by sixths are coarse.
- The manuscript has 30 shufflings for the null, so p does not fall below 0.032 and the deviation of the highest value of 37 sizes is not from a normal distribution. That is why the second look with 150.
- The main run has the first null without the first line of a paragraph. It is corrected only for the eleven values of the second look; the rows "paragraph" in the main table are thereby overstated.
- The order of pages in a sheet I take from the book, the side of a sheet by whether the folio is in the first or second half of the quire and whether it is recto or verso. For foldouts (f85 to f90, f95, f102) it is an estimate.
- The section of a sheet is the kind of page on which the sheet has the most words.
- The form "certain spaces only" and the imitated cut I introduced here; they do not have a check as layers of the corpus.
- Text S uses the tables of machine S1 read off the manuscript, as S1 itself.

## Proposals for the shared chapters

### Lines for `docs/FACTS.md` (codes will be assigned by the main session)

| status | fact | numbers | check / script |
|---|---|---|---|
| ⚠ | The period test assembled from the beginning of a sheet does not see a grille changed by sheets under the conditions of the manuscript when it does not know the size of the sheet | planted grille 9/16/25/36 by sheets, 6 texts, layout of hand 1 / 2 / 3: over words of a language found (by sheets, beats 20 shufflings) 1 / 4 / 6 of 6, a sheet hits its size 13 / 27 / 31%; over the list S1 2 / 2 / 3 of 6 and 4 / 5 / 8%, the same text without a grille 2 / 4 / 3 of 6; with known sizes the value at the correct size by the median +6.1 / +8.6 / +7.8 (words) and +2.3 / +3.3 / +2.0 (S1) | `sheet_period.py power`, `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_power/sheet_period_power_run.txt`; shuffled words of a hand 0 of 4; chance of a hit 2.7% |
| ⚠ | A lost word and gluing hide a grille by sheets from the test | hand 3, words of a language, by sheets deviation by the median: exact +6.8 (4.4 to 21.0), 1 / 2 / 3 words per sheet +4.9 / +4.6 / +3.1; glued 13.6% of spaces: counting off at 41 places of 300 words, after the cut with errors of the careful rule 9.5, the free 27; found 0 to 2 of 6 | `sheet_period.py power`; the cut imitated with measured errors (87.5% and 1.8%; 88.5% and 8.9%), not run |
| ✔ | The manuscript has in the period test by sheets nothing that would point to one or several sizes | unit sheet, 36 combinations of hand, form and view, null holding the place in a line: medians +0.1 (common size) / +0.5 (by sheets) / 0.0 (shared), p up to 0.05 for 2 / 3 / 1 (chance 1.2); only 9, 16, 25, 36 at most +2.8; the three highest values (4.1; 3.4; 3.6) after 150 shufflings 2.2 to 2.4 and against shuffled lines 0.4 to 1.7 | `sheet_period.py manuscript`, `look`; `data/results/2026-10-06_sheet_period/sheet_period_run.txt`, `data/results/2026-10-06_sheet_period/2026-10-06_sheet_period_look/sheet_period_look_run.txt`; power see the line above: a null result does not exclude |
| ⚠ | For hand 3 a grille by sheets over text word for word with an exact number of words is excluded (weakly) | planted 4.4 to 21.0 deviations for 6 texts of 6; the manuscript of hand 3 in 12 combinations −1.3 to +2.0 | `sheet_period.py`; 6 texts, 20 shufflings; with one lost word per sheet 1.7 to 11.5 |
| ✔ | The period test from the beginning of a paragraph shows a signal that is the first line of a paragraph | hand 3, freely split, without the beginning: 9.0 deviations against the null holding the place in a line; when the words of the first line stay in the first lines 2.3, against shuffled whole lines 0.7 | `sheet_period.py look`, 150 shufflings |
| ⚠ | Tests by sheets are positive against the null holding the place in a line about twice as often as chance gives, without a favourite size | p up to 0.05 for 34 tests of 432 (chance 14); highest hand 3, certain spaces only, blocks from the end of a line: +4.0 and +3.7 against the stricter nulls (p 0.007); text in speech order without a grille gives by the median +0.6 to +3.0 | `sheet_period.py manuscript`, `look`; what causes it (line, paragraph) not measured |

### `SIFRA.md`

- **Summary at the top ("There is no key"):** "… and a grille whose size changes by sheets, the test as it ran could not see."
  → "… and a grille whose size changes by sheets, the test does not decide: assembled from the beginning of a sheet it found nothing on the manuscript, but it does not see a planted grille in the layout of the manuscript either unless it knows which sheet has which size (`docs/pozorovani/perioda_po_arsich.md`)."
- **The table of keys, the row "grille changed by sheets":** replace entirely:
  → "| grille changed by sheets | open, undecidable by this test. The test assembled from the beginning of a sheet (every N from 4 to 40, size free for each sheet, null holding the place in a line) found nothing on the manuscript: medians of the 36 main tests +0.1 / +0.5 / 0.0, sizes 9, 16, 25, 36 at most +2.8. But it has no power: a grille planted into the layout of the manuscript over the list S1 it finds for 2 to 3 texts of 6, as often as the same text without a grille, and a sheet hits its size for 4 to 8% of sheets. Weakly excluded is only for hand 3 a grille over text word for word with an exact number of words (planted 4.4 to 21 deviations, manuscript at most 2.0) ([write-up](docs/pozorovani/perioda_po_arsich.md)) |"
- **"Where the tests do not see", the bullet "A grille changed by sheets":**
  → "**A grille changed by sheets:** the period test assembled from the beginning of a sheet ran on the manuscript and found nothing, but under the conditions of the manuscript it does not see even a planted grille if it does not know the size of the sheet; one lost word per sheet or fused words hide it completely. Missing is knowledge of which sheets belong together, and counting words with an error up to one in 300."

### `HYPOTHESES.md`

- **The paragraph after "A rotating grille of fixed size is excluded only weakly…":** "… a grille whose size changes by sheets (the period test could not see it as it ran) …"
  → "… a grille whose size changes by sheets (the period test assembled from the beginning of a sheet found nothing on the manuscript, but it does not see a planted grille in the layout of the manuscript either) …"
- **Appendix, the row "grille whose size changes by sheets; wheel stepped only by sheets":**
  → "| grille whose size changes by sheets; wheel stepped only by sheets | ○ | the [period test assembled from the beginning of a sheet](docs/pozorovani/perioda_po_arsich.md) found nothing on the manuscript (36 main tests: medians +0.1 / +0.5 / 0.0), but has no power: the grille S1 planted into the sheets of the manuscript it finds as often as the same text without a grille (2 to 3 of 6 against 2 to 4 of 6). Weakly excluded only for hand 3 a grille over text word for word with an exact number of words. It would be decided only by knowing which sheets belong together and a reliable number of words. A wheel stepped only by sheets the test does not decide |"
- **"What was added to this on 3 Oct" and the mention at the third review ("a grille changed by sheets the period test as it ran could not see"):** add the sentence "The test in its corrected form ran on 5 Oct: the manuscript has nothing in it, but the test has no power (`docs/pozorovani/perioda_po_arsich.md`)."

### `docs/archiv/KARTA_2026-10-29.md`

- **The sentence about the test of the rotating grille after the cut** ("The signal that the test of the rotating grille showed after the cut for hands 2 and 3 is the place of a word in a line, not a grille … The power of the test against such a null is small, however, so a grille of fixed size …"): add after it "A grille whose size changes by sheets the test does not decide: it found nothing on the manuscript, but does not see it even planted."
- The picture otherwise does not change: "what stays in play" stays as it is.

### `EXPERIMENTY.md`, `CHANGELOG.md`, `TODO.md`

- An entry in the section on the rotating grille: "Is there in the manuscript a grille whose size changes by sheets?" with the result **open (the test has no power)**.
- To `TODO.md`: (1) a test by sheets with a null that also holds the place of a word from the end of a line; (2) what causes the mild surplus of positive tests by sheets (line, paragraph); (3) a grille laid on a page across several lines (a square in two dimensions), which this test does not look for.
