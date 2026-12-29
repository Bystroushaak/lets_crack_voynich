# The line as a unit

> !! **The part about the line end has been superseded since the afternoon of 5 Oct** ([Line end: `m`, `ly`, `ry`](konec_radku_m.md)). The checks described here were wrong according to the review and are fixed: "correctable" last words are 17.7 % and second-to-last 4.7 % (here 15.7 and 3.5). Whether a sign is added or substituted at the end of a line cannot be decided from the counts.

Three questions that were left after 4 Oct 2026: what the place of a word in the line says about the word itself, whether something is done to a word at the end of a line (as an extra sign is added at the start), and whether the signal in the grille test on the split text is anything more than the place of a word in the line. Measured 4 and 5 Oct 2026, script `scripts/archive/analysis/line_unit.py`, output `data/results/2026-10-05_line_unit/line_unit_run.txt`. Four corpora according to the [page about corpora](../distributed/korpusy/korpusy.md) (as written, cleaned, carefully split, freely split), paragraph text, hands 1, 2 and 3.

## In brief

- **The edges of the line are special, the interior almost not.** The place in the line says about the start of a word 0.02 to 0.11 bit, about the core 0.04 to 0.09 and about the ending 0.06 to 0.09. Without the first and last word a tenth to under a half of that remains (0.003 to 0.026 bit). About the length of a word, about words written once and about fused words the place says something only at the edges.
- **The second word of a line has fewer starts and the first word is not to blame, except for hand 2.** For hands 1 and 3 the second word has a start in 33 and 37 % of cases (inside a line 48 and 49 %), whether the first word has a start or not. For hand 2 the second word is poorer only where the first word has its own start (44 % against 57 %). It cannot be predicted from the first word: by its last sign the second word should have a start in 47 to 55 %.
- **At the end of a line something is done to a word in a sixth of the lines.** The last sign is either added (`ol` → `oly`, `ar` → `ary`, `dal` → `daly`), or substituted (`okal` or `okar` → `okam`). The rule hits in 15.7 % of last words, in second-to-last (false hits) in 3.5 %. A shortened last word is not visible (1.3 % against 1.4 %).
- **What `m` replaces at the end of a line cannot be told back.** `okam` can be `okal` and `okar`; a planted substitution is recognised by the rule in half of the cases and the correct word is returned in a third. As a layer of the corpus, an added `y` and a mark "line end" at `m` are therefore suitable, not a correction of the word.
- **The excess of words written once at the end of a line does not vanish with the rule.** The last word is written once in 17.3 % of cases, a word inside in 7.1 %. After the rule 15.9 %, with the loosest reading 14.1 %; word length explains nothing. After the careful cut 8.4 % against 3.8 % remain, after the free one 6.7 % against 2.1 %.
- **The last word of a line is fused twice as often.** The careful cut divides 29 % of last words, 17 % of second-to-last and 15 % of words inside; for hands 2 and 3 it is 34 and 38 % against 15 and 18 %.
- **The signal in the grille test is the place of the word in the line.** As soon as the shuffle keeps the place of the word from the start of the line, whether the word is last, and the first line of a paragraph, the manuscript lies inside the spread of the shuffled text (−1.2 to +1.0 deviations for sizes 8 to 12, in all three forms of the text and for all hands). What remained above the shuffle keeping only the place from the start (for the free cut of hand 3 over 5 deviations) is done by the last word of the line.
- **The exclusion of the grille did not get stronger by it.** Against a null that keeps the place, the test sees only a grille over all blocks, and even that in four cases of six and weakly (3 to 5 deviations). A grille in a quarter or a half of the blocks it does not see.

## 1. The place of a word in the line

Lines of at least six words, without the first lines of paragraphs (those have `p` and `f` and belong elsewhere). Places: first, second, third, inside, third from the end, second-to-last, last. A word is divided into a start (`qo o q d y s`), core and ending as everywhere (`word_parts`). Free variants are merged. The table is from the cleaned corpus (without noise and without the extra sign before the first word of a line), the three numbers are hands 1 / 2 / 3.

| place | with a start | bare `ch`, `sh` at the head | with a gallows | length (signs) | written once | fused |
|---|---|---|---|---|---|---|
| first | 65 / 64 / 64 % | 27 / 22 / 25 % | 41 / 37 / 28 % | 4.03 / 4.46 / 4.42 | 9.0 / 7.6 / 12.6 % | 10 / 17 / 18 % |
| second | 33 / 48 / 37 % | 43 / 34 / 39 % | 41 / 45 / 39 % | 3.66 / 4.21 / 4.31 | 6.5 / 3.6 / 6.8 % | 10 / 13 / 19 % |
| third | 40 / 55 / 48 % | 36 / 29 / 30 % | 47 / 53 / 53 % | 3.80 / 4.45 / 4.58 | 6.3 / 4.7 / 5.2 % | 11 / 16 / 20 % |
| inside | 48 / 56 / 49 % | 30 / 26 / 27 % | 42 / 49 / 55 % | 3.80 / 4.18 / 4.49 | 7.6 / 3.7 / 6.3 % | 9 / 15 / 18 % |
| third from the end | 50 / 60 / 50 % | 27 / 23 / 24 % | 43 / 54 / 56 % | 3.74 / 4.30 / 4.43 | 7.8 / 4.6 / 4.9 % | 11 / 15 / 21 % |
| second-to-last | 48 / 55 / 49 % | 29 / 24 / 22 % | 43 / 54 / 55 % | 3.80 / 4.35 / 4.37 | 7.7 / 4.1 / 6.5 % | 12 / 18 / 20 % |
| last | 58 / 59 / 46 % | 18 / 13 / 18 % | 36 / 37 / 42 % | 3.87 / 4.07 / 4.40 | 16.1 / 11.4 / 18.9 % | 18 / 34 / 38 % |

There are 797 / 910 / 800 lines. In the corpus as written the first word has a start in 75 / 74 / 78 % of cases; the difference against the table is made by the extra sign that the cleaned corpus removes.

What can be seen:

- **First word:** a start 9 to 17 points more often than inside, even after removing the extra sign, fewer gallows.
- **Second word:** the fewest starts and the most bare `ch`, `sh` of all places. The third word lies between the second and the interior, so it is rather a ramp over the first three words than one special place.
- **Last word:** bare `ch`, `sh` the rarest, fewer gallows, words written once and fused twice as many. For hand 1 the last word begins with `d` in 30 % of cases (inside 14 %): `dain`, `dy`, `dar`, `dal`, `dam`.
- **Endings of the last word:** for hand 2 `-y` 23 % (inside 12 %) and `-edy` 8 % (16 %); for hand 3 `-y` 16 % (7 %) and `-ain` 12 % (20 %).

### How many bits

Mutual information between the place (seven places) and a part of the word, from which the same measure on lines with words shuffled inside the line is subtracted (60 shuffles). Cleaned corpus, hands 1 / 2 / 3; in parentheses deviations from the shuffled.

| part of the word | all places | without first and last |
|---|---|---|
| start | 0.044 / 0.024 / 0.064 (29 to 68) | 0.017 / 0.006 / 0.006 (6 to 18) |
| core | 0.067 / 0.067 / 0.089 (18 to 34) | 0.016 / 0.008 / 0.023 (3 to 8) |
| ending | 0.064 / 0.060 / 0.090 (39 to 82) | 0.007 / 0.006 / 0.016 (3 to 11) |
| length | 0.006 / 0.009 / 0.008 (5 to 8) | 0.001 / 0.002 / 0.000 (below 2) |
| written once | 0.006 / 0.007 / 0.013 (17 to 34) | 0.000 (below 1) |
| fused | 0.003 / 0.013 / 0.012 (8 to 43) | 0.000 (below 1) |
| gallows | 0.001 / 0.010 / 0.024 (2 to 73) | 0.000 / 0.002 / 0.007 (0 / 6 / 27) |

In the four corpora the same picture. Start across all places: as written 0.062 / 0.061 / 0.114, cleaned 0.044 / 0.024 / 0.064, carefully split 0.045 / 0.025 / 0.050, freely 0.035 / 0.022 / 0.044; the extra sign thus carries a third to a half of what the place says about the start. Core 0.044 to 0.091, ending 0.059 to 0.094 in all four. Without the edges: start 0.003 to 0.017, core 0.008 to 0.026, ending 0.006 to 0.022.

In the split corpora also the length of the word comes out inside the line (hands 2 and 3: 0.004 to 0.008 bit, 5 to 11 deviations) and "fused" (0.003 to 0.008). That is because a piece after the cut stands right next to its other piece; it says nothing about the line.

**Check.** Into the shuffled text a word with a start was moved to the third place in a tenth, in three tenths and in six tenths of the lines. A shift of 4 to 5 points the test does not reliably see (−1.2 to +5.6 deviations), a shift of 11 to 18 points it sees (5 to 16 deviations, 0.006 to 0.012 bit), a shift of 24 to 35 points it always sees (28 to 65 deviations). The difference between the second word and the interior of the line is 8 to 15 points, that is within reach.

### Why the second word has fewer starts

Three possible explanations and what the numbers say about them (cleaned corpus, hands 1 / 2 / 3):

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| second word with a start | 33.2 % | 48.4 % | 37.1 % |
| word inside the line with a start | 48.3 % | 56.4 % | 49.0 % |
| prediction from the last sign of the first word (seam) | 46.7 % | 55.1 % | 46.8 % |
| prediction from whether the first word has a start | 50.2 % | 56.0 % | 49.6 % |
| first word has a start → second | 34.6 % | 43.7 % | 36.5 % |
| first word has no start → second | 30.7 % | 56.6 % | 38.2 % |
| difference (deviations against second words dealt to other lines) | +3.9 (+1.2) | −12.8 (−3.7) | −1.7 (−0.4) |
| the first word had an extra sign removed → second | 35.5 % | 54.9 % | 41.5 % |
| not removed → second | 32.6 % | 45.9 % | 35.8 % |
| difference | +2.8 (+0.7) | +9.0 (+2.4) | +5.7 (+1.4) |

- **It is not the seam.** If the second word followed the last sign of the first word the way words inside the line follow the word before them, it would have a start in 47 to 55 % of cases.
- **"The first word got a start, the second one lost one" holds only for hand 2.** There the second word is poorer only after a first word with its own start (43.7 %); after a first word without a start it is as inside the line (56.6 %). On lines where none of the first two words is fused the difference is even larger (40.1 % against 59.8 %, −5.2 deviations). Inside the line hand 2 also alternates, but more weakly (54 % after a word with a start, 60 % after a word without).
- **For hands 1 and 3 the second word is poor always.** It does not depend on the first word (+1.2 and −0.4 deviations) nor on the extra sign.
- **The extra sign goes the opposite way than "taking away" would expect.** Where it was removed from the first word, the second word has rather more starts (for hand 2 +9 points, 2.4 deviations). That agrees with the previous: a word with a removed sign is a word without its own start.

For hand 2 it holds in all four corpora (on lines without fused words: as written −9 points and −2.0 deviations, cleaned −20 and −5.2, carefully split −20 and −5.2, freely −19 and −4.4). For hands 1 and 3 the negative dependence appears only in the freely split corpus (−14 and −17 points) and is largely artificial: the second "word" there is often the rear half of a cut first one. On lines without fused words −6 points (−1.7 deviations) and −11 points (−2.6) remain of it.

## 2. The line end as a layer

The rule is a twin of the rule for the extra sign at the start of a line (`corpus.py`, `mark_letters`) and is written in the script as the functions `end_tails`, `marked`, `inside_words`, `final_glyphs` and `restored`, which can be transferred. `corpus.py` was not touched.

1. **Marked endings.** A word ending of one or two signs is marked when the last word of a line ends in it at least 1.5 times more often than the word before the end of the line (and at least twenty times). In the cleaned corpus: `am` 20 times more often, `m` 18 times, `ry` 12 times, `im` 12 times, `om` 10 times, `ly` 5 times, `ls` 5 times, `an` 4 times, `ty`, `ky` and `d` under twice.
2. **Three kinds of hit** on a word with a marked ending: *removal* of the last sign (`oly` → `ol`), *substitution* of the last sign by another (`okam` → `okal`), and regardless of the ending *completion* of an ending (`lched` → `lchedy`), if the last word were shortened.
3. **The condition** is the same as for the extra sign: the resulting word stands before the end of lines at least five times and at least ten times more often than the word as written.

Paragraph text of all hands, lines of at least four words, words as in the transcription.

| corpus | removal: last / second-to-last | substitution: last / second-to-last | completion: last / second-to-last | all: last / second-to-last |
|---|---|---|---|---|
| as written | 8.0 / 1.2 % | 9.8 / 1.4 % | 1.3 / 1.3 % | 16.7 / 3.3 % |
| cleaned | 7.6 / 1.4 % | 8.9 / 1.4 % | 1.3 / 1.4 % | 15.7 / 3.5 % |
| carefully split | 6.8 / 0.9 % | 10.6 / 0.5 % | 0.4 / 0.7 % | 16.4 / 2.1 % |
| freely split | 7.6 / 1.0 % | 11.0 / 0.5 % | 0.8 / 2.0 % | 17.7 / 3.4 % |

- **Removal** is almost entirely `y` after `l` or `r` (198 of 295 in the cleaned corpus): `oly` → `ol` 39 times, `ary` → `ar` 16 times, `daly` → `dal` 13 times, `dary` → `dar` 10 times, `aly` → `al` 10 times, `ory` → `or` 9 times. The rest `m` (`om` → `o`), `d` and `s` (`ols` → `ol`). Hands 1 / 2 / 3: 6.7 / 9.6 / 6.3 %.
- **Substitution** is almost entirely `m`: `m` → `r` 146 times, `m` → `l` 115 times, `m` → `n` 18 times; `am` → `ar` 57 times, `qokam` → `qokal` 20 times, `okam` → `okal` 20 times. Hands 1 / 2 / 3: 8.1 / 7.1 / 11.6 %.
- **Completion** hits as often on the second-to-last word as on the last. A shortened last word is thus not visible.
- **The last line of a paragraph** has fewer hits (removal 5.1 %, substitution 5.3 %).

**Check.** The changes that the rule found were made in reverse on a tenth of the second-to-last words (where a marked ending arose) and the rule, learned anew, was supposed to return them. Cleaned corpus:

| kind | planted | the rule hit | returned the correct word | for words written at least five times | returned another word | hits on unchanged |
|---|---|---|---|---|---|---|
| removal | 186 | 69 % | 69 % | 91 % | 0 | 1.5 % |
| substitution | 66 | 52 % | 32 % | 43 % | 13 | 1.4 % |
| completion | 78 | 77 % | 54 % | 63 % | 18 | 1.4 % |

Removal is reliable. Substitution recognises a half and returns the correct word in a third, because `okam` can be read as `okal` and `okar` and the rule takes the more frequent. The rule cannot hit for rare words (the result must stand elsewhere at least five times), so 15.7 % is a lower estimate: a marked ending is had by 30.8 % of last words and 6.6 % of words inside the line.

### Words written once

The share of words written once (free variants merged, counted over the whole paragraph text) by place and after a hit of the rule. "Freely" is the upper bound: removal or substitution without a lower limit, whenever a more frequent word comes out.

| corpus | inside | second-to-last | last | last after the rule | last "freely" | second-to-last after the rule / "freely" |
|---|---|---|---|---|---|---|
| as written | 7.6 % | 8.7 % | 19.2 % | 17.2 % | 15.0 % | 8.3 / 8.2 % |
| cleaned | 7.1 % | 8.2 % | 17.3 % | 15.9 % | 14.1 % | 7.8 / 7.7 % |
| carefully split | 3.8 % | 3.7 % | 8.4 % | 7.8 % | 7.3 % | 3.5 / 3.6 % |
| freely split | 2.1 % | 2.2 % | 6.7 % | 6.2 % | 5.8 % | 2.1 / 2.1 % |

- **The excess is real:** last minus inside +10.2 points in the cleaned corpus, 18.5 deviations against words shuffled inside the line; in the split ones +4.5 points (10.5 and 14.6 deviations).
- **Word length does not explain it:** words inside the line of the same length as last words are written once in 7.1 % of cases.
- **The line-end rule takes 1.4 points of ten,** the loosest reading 3.2 points.
- **The cut takes more, but the ratio holds:** the last word is written once 2.2 to 3.2 times more often than a word inside in all four corpora.
- **Even last words without a marked ending** are written once twice as often (14.6 % against 6.4 % inside).
- **The first word of a line** after removing the extra sign still has 14.7 % (as written 17.2 %).

The numbers are different from `docs/FACTS.md` A20 (12.3 % and 5.7 %): there it was counted in the whole manuscript after the careful cut without merging variants, here only in the paragraph text and with merging.

What those remaining words are: in the cleaned corpus among the last words written once and without a marked ending, 61 % are fused (inside the line 40 %) and 88 % of them do not fit the word pattern (inside 81 %): `ctholdar`, `lchiody`, `ckholsy`, `daiildy`, `dolody`. They look like conglomerates of three pieces that the cut does not divide fully.

## 3. A check for the grille test

The period test (`scripts/archive/analysis/grille_test.py`) looks for the block size N at which the coupling between the front piece of one word and the rear piece of a word 1 to 12 places away repeats at the same places of the block. On the split text it showed for hands 2 and 3 a signal of 9 to 17 deviations with the best size 8 to 9, when the blocks start from the second word of a line (`data/results/2026-10-04_recheck/grille_test_*.txt`). A line has about ten words, so a block of that size is almost a line and the place in the block is almost the place in the line.

Here the same statistic (the same functions, N from 8 to 100) is measured against five shuffles that keep more and more. Words are dealt only among places with the same key; 30 shuffles for each. The cache `data/grille_test_*.jsonl` is neither read nor written, everything is computed anew from the text (`unglued.read_as_manuscript`). The numbers of the manuscript agree with `data/results/2026-10-04_recheck/` (hand 2 carefully: N 71, 15.1; freely: N 9, 12.6; hand 3 freely: N 8, 17.1).

Blocks from the second word of a line, the highest value over N 8 to 12. For every shuffle the mean ± spread and in parentheses by how many deviations the manuscript stands above it:

| text | manuscript | whole page | place from start, first line of paragraph (page) | and last or not (page) | place, line length, first line (hand) | place, last, first line, seam (hand) |
|---|---|---|---|---|---|---|
| as written, hand 1 | 4.1 | 2.5 ± 1.5 (+1.0) | 4.6 ± 1.6 (−0.3) | 6.0 ± 1.5 (−1.2) | 6.4 ± 2.1 (−1.0) | 6.7 ± 1.5 (−1.7) |
| as written, hand 2 | 9.9 | 2.9 ± 1.4 (+4.9) | 7.4 ± 1.9 (+1.3) | 12.8 ± 2.4 (−1.2) | 12.0 ± 1.5 (−1.4) | 15.7 ± 2.0 (−2.9) |
| as written, hand 3 | 6.0 | 1.8 ± 1.2 (+3.4) | 4.6 ± 1.5 (+0.9) | 6.4 ± 2.1 (−0.2) | 8.7 ± 2.0 (−1.3) | 7.8 ± 1.3 (−1.4) |
| carefully, hand 1 | 7.0 | 2.2 ± 1.3 (+3.7) | 3.7 ± 1.2 (+2.7) | 5.7 ± 1.5 (+0.9) | 6.8 ± 1.7 (+0.1) | 8.0 ± 1.7 (−0.6) |
| carefully, hand 2 | 10.4 | 2.0 ± 1.2 (+7.0) | 5.4 ± 1.7 (+3.0) | 8.4 ± 2.1 (+1.0) | 10.1 ± 1.8 (+0.2) | 13.0 ± 2.0 (−1.3) |
| carefully, hand 3 | 6.4 | 1.9 ± 1.3 (+3.5) | 4.5 ± 2.0 (+1.0) | 8.4 ± 1.7 (−1.1) | 12.2 ± 1.9 (−3.1) | 9.4 ± 1.6 (−1.9) |
| freely, hand 1 | 6.3 | 2.0 ± 1.3 (+3.5) | 3.0 ± 1.2 (+2.9) | 6.6 ± 1.6 (−0.2) | 9.7 ± 2.4 (−1.4) | 11.9 ± 1.8 (−3.1) |
| freely, hand 2 | 12.6 | 1.9 ± 1.1 (+9.7) | 7.7 ± 1.6 (+3.2) | 13.9 ± 2.3 (−0.5) | 17.3 ± 2.2 (−2.1) | 18.3 ± 2.7 (−2.1) |
| freely, hand 3 | 17.1 | 1.6 ± 1.3 (+11.8) | 7.2 ± 1.9 (+5.3) | 18.2 ± 2.2 (−0.5) | 20.1 ± 2.1 (−1.4) | 20.8 ± 2.0 (−1.9) |

- **Against a shuffled page** (the way it was measured so far) there is a signal: up to +11.8 deviations.
- **When the shuffle keeps the place from the start of the line,** it falls to −0.3 to +5.3. The remainder is largest for the free cut of hands 2 and 3.
- **When it keeps also whether the word is last,** nothing remains: −1.2 to +1.0. The remainder from the previous line was thus made by the last word of the line (section 2).
- **Stricter shuffles across the hand** (the same line length; first and last sign of the word, that is the seam) give the same or more than the manuscript (−3.1 to +0.2).
- **Blocks from the first word of a line** (where the test had up to 26.8): against the shuffle keeping the place −2.4 to +1.1.
- **The highest value over all N** (8 to 100) gives at most +3.2 (careful cut, hand 1, N 76) and +2.6 (careful cut, hand 2, N 71) above the shuffle inside the page; it is the highest of 93 tried sizes against the highest of the same number, and the strictest shuffle (with the seam) gives +0.6 and +1.1.

The shuffles that keep the place have 6 to 30 deviations themselves: the period test thus reports a "period" in a text with lines every time that words at different places of the line differ, and it has nothing to do with the order of words.

**Check.** The manuscript itself written across a grille of nine windows: in blocks of nine words from the second word of a line the words are rearranged by a fixed order (in a quarter, a half and in all blocks). What the text has between neighbouring words (the seam) then lies at fixed places of the block, as after a grille. The value at N 9 against the planted text dealt by place (last or not; first line; inside the page), in deviations:

| text | without a grille | a quarter of blocks | a half | all blocks |
|---|---|---|---|---|
| carefully, hand 1 | +2.4 | +2.2 | +1.0 | +3.2 |
| carefully, hand 2 | +0.2 | +1.0 | +1.5 | +5.4 |
| carefully, hand 3 | −2.3 | −1.4 | −0.9 | −0.1 |
| freely, hand 1 | −0.7 | +0.5 | −0.9 | +2.6 |
| freely, hand 2 | −0.1 | +0.8 | −0.1 | +4.0 |
| freely, hand 3 | +0.6 | +0.2 | +0.1 | +3.7 |

The test against this null sees only a full grille (four times of six above 3 deviations, for hand 3 after the careful cut not at all) and a partial one it does not see. The reason is in the text: between words there is only the seam, and that is weak. A grille over a text where words follow each other as in a language gives in the original test 29 to 36 deviations; but the manuscript is not such a text.

**What follows for the table of excluded classes.** "Uncertain" for a rotating grille of fixed size stood on a signal of 9 to 17 deviations after the cut. That signal is the place of the word in the line and has nothing to do with a grille. The exclusion itself stays as strong as it was on the text as written: a grille over a text with word linkage would be visible, a grille over a text without linkage (only with a seam) would not have been visible even before.

## What the test does not see

- **Small shifts inside the line.** A shift of a share by 4 to 5 points at one place is below the threshold; "the interior of the line almost nothing" means "nothing above 0.005 bit".
- **What `m` replaces.** The rule returns the more frequent of the possible words; which word the scribe meant it cannot tell from the text.
- **Hits for rare words.** The rule wants the result at least five times elsewhere. A word written once that is altered at the end of a line, and whose base is also rare, remains.
- **Shortening other than of an ending.** Only the completion of one of the endings of the pattern was tried. An abbreviation in the middle of a word or a dropped core would not be visible.
- **Why the last word is fused.** It is measured that the cut divides it more often; whether the scribe at the end of the line pulls words together, or other words stand there, is not distinguished.
- **A grille over a text without word linkage.** Against a null that keeps the place in the line only a grille across all blocks is visible, and weakly. A partial grille, a grille of a size other than 9 and a grille whose blocks do not start at a line were not tried.
- **The spread of the nulls is from 30 shuffles,** so the deviations in parentheses are uncertain by half a deviation.

## What next

1. **An `end` layer into the corpus:** remove `y` after `l`, `r` (reliable, 91 % for common words) and only mark `m`, not correct it. The check of false hits is done (second-to-last word), the column in the table and the line in `STACKS` remain.
2. **A repeated cut on the last word.** The remaining words written once at the end of a line look like conglomerates of three pieces; run the cut repeatedly on the last word only and see whether the excess vanishes.
3. **Is `y` after `l`, `r` only at the end of a line?** Inside the line `oly` and `ary` stand as well (a marked ending is had by 6.6 % of words inside). Find out whether they stand before an uncertain space or before a drawing, that is before a "small end".
4. **Hand 2 and the second word.** Only for it does the second word follow the first. Try the same on pairs of words after a drawing in the middle of a line: does it start anew there?
5. **Hand 1 and `d` at the end of a line** (30 % of last words against 14 %): is it the same habit as `m` for hands 2 and 3, only with a different sign?
