# Owed tests from the text: seven things that were proposed and nobody computed

*Observation, 3 Oct 2026. The assignment from RemoteFox: compute the tests that remained in the project only as a proposal, and for each say what follows for the aid. Transcription `data/ZL3b-n.txt`. Script `scripts/archive/analysis/owed_tests.py` (one function per test, `t1` to `t7`), output `data/results/2026-10-03_owed_tests/owed_tests_run.txt`.*

Run from the directory `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/owed_tests.py` (the whole thing about 15 minutes; a single test: add `t1` to `t7`).

## Summary

- **The margin of f49v does not play the role of the end of the previous word.** The row of the seam table for a mark does not predict the beginning of the line under it better than the row for another mark (p 0.80 to 0.91). A planted signal would be recognized by the test in 59 to 93% of runs. On f76r and f66r it is undecided (7 to 8 lines, or an unknown pairing).
- **The [extra letter](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) at the beginning of a line behaves as the end of the previous word only for `s` and `o`.** For `y` and `d`, which make 51 to 65% of cases, it does not hold: after a word on `-y` comes `q-` (33%), after the letter `y` stand `k`, `t`, `ch` and `q` never.
- **The [seam](../../PROPERTIES.md#seam-between-words) across the end of a line is really interrupted and the extra letter does not replace it.** The last sign of a line says about the beginning of the next line 0 ± 0.01 bit in all forms of the target; inside a line 0.09 to 0.26 bit.
- **The direction in the alternation of the first sign of a line is real, but it is not a cycle.** It survives the control that holds the composition by position in the paragraph (131 against 74 ± 10), is there for hands 1 and 2 and deep in the paragraph. Two lines lower, however, the step does not continue, no length of cycle stands out and the direction does not belong separately to the base or to the extra letter, only to what is visible at the beginning of the line.
- **The checks of T2 and T4 failed because of the cipher, not because of the tests.** The cipher M2 in `scripts/archive/keyword_cipher.py` has no fixed marks (one mark has on average 9.6 forms) and no rare cores (14 and 41 pieces). After the correction: T4 recognizes the classes where a rare core is one keyword (agreement 0.57 and 0.87), and the conclusion of T4 narrows: only this form of M2 is excluded. T2 finds only 13 of 48 fixed marks, so it remains undecided.
- **Neighbouring lines do not differ mainly in one part of a word.** They differ little and where they differ, the parts change together, not one at the expense of the others. The gallows changes most between lines (hands 2 and 3), the beginning of a word least.
- **A single sign between words is not a seam written separately.** Mostly it is a torn-off first sign of the next word (`s aiin` = `saiin`, `l chedy` = `lchedy`). After a lone `y` comes `q-` in 12 to 13%, after a word on `-y` in 32 to 34%. The sign `n`, the second most frequent word ending, stands alone nowhere: 3 of 1086 in the text and 0 of 197 in columns and rings.
- **For the aid it follows:** nothing of what was tested shows a state that would be carried from the end of a line, from the margin or from a lone sign to the next word. It is carried only inside a line, from word to word. The beginning of a line is governed by what is visible above it, and a letter before a word is a detachable front piece of the word, not a setting.

## Common terms

**[The seam table](../../PROPERTIES.md#seam-between-words).** For every pair of neighbouring words inside a line: the last sign of the first word and the beginning of the second. The beginning is taken twice: the first sign and the first two signs. The row of the table for the sign `y` is the distribution of beginnings after words ending in `y`. A row is computed only for signs with which at least 30 words end.

**Bits from a row of the table.** By how much a row of the table predicts a given beginning better than the distribution of all beginnings together (the binary logarithm of the ratio, the row drawn toward the common distribution). A positive number means that the row fits, a negative one that it fits worse than knowing nothing.

**The extra letter.** The criterion from `scripts/archive/analysis/extra_letter.py`: the first word of a line is read as a letter and a base when the base is more frequent inside lines than the whole word and stands there at least three times. Here only the letters `y`, `d`, `s`, `o`.

**Shuffling and a planted signal.** For each test there is next to the manuscript a control where zero should come out (shuffled marks, letters or lines), and a text with a planted signal, where it should come out clearly. Without the second it cannot be said whether zero means "it is not there" or "the test would not see it".

## 1. The margin of f49v as the previous word

**The question.** Does a mark before a line set the beginning of the first word of the line as the last sign of the word before it would set it?

**How it was measured.** The column and lines are read by `scripts/archive/analysis/column_f49v.py`. The seam table is from the paragraph text of [hand 1](../../SCRIBES.md#who-wrote-what) and the second time from the whole [form A](../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b), each time without the page f49v. For each line under a mark that has a row in the table, the bits from the row of its own mark are computed and summed. Controls: the marks shuffled among the lines (5000 times) and each mark read by the row of a random other mark (5000 times). Power: into the lines beginnings drawn from the row of the table for their mark are planted and it is counted in how many of 300 runs p comes out below 0.05. On f76r the mark stands before a block of lines; the line right under it is taken and the second time the whole block; the table from hand 2 and from form B. On f66r the transcription does not pair marks with lines (34 marks, 32 lines), so the best pairing that holds the order is searched for, and the same search runs on shuffled marks.

![f76r, a column of marks to the left of the lines](../../images/cisla/f76r_okraj.jpg)

![f66r, the left margin: a column of words, a column of signs, text](../../images/cisla/f66r_sloupec.jpg)

Of the 26 marks of the column of f49v six have a row of the table: `y`, `e`, `o`, `r`, `s`, `d` (17 lines). On `p` and `k` fewer than 30 words end in hand 1, so the test cannot judge these marks.

![f49v, 26 marks of the column at the margin, cutouts from the scan](../../images/cisla/f49v_sloupec_26.jpg)

**Numbers.** The sum of bits over lines.

| page, table, beginning | lines | own mark | marks shuffled | p | another row of the table | planted signal | recognized in |
|---|---|---|---|---|---|---|---|
| f49v, hand 1, first sign | 17 | −5.59 | −2.65 ± 3.33 | 0.81 | −2.03 ± 3.05 | +4.91 ± 3.93 | 61% |
| f49v, hand 1, first two signs | 17 | −7.98 | −3.71 ± 3.17 | 0.91 | −3.65 ± 3.19 | +8.56 ± 4.05 | 93% |
| f49v, form A, first sign | 17 | −5.94 | −3.10 ± 3.30 | 0.80 | −2.14 ± 2.93 | +4.84 ± 3.78 | 59% |
| f49v, form A, first two signs | 17 | −8.10 | −4.06 ± 3.24 | 0.89 | −3.33 ± 3.05 | +7.91 ± 3.83 | 92% |
| f76r, line under a mark, hand 2, first sign | 7 | −0.93 | −5.93 ± 2.04 | 0.005 | | +5.50 ± 3.84 | 81% |
| f76r, line under a mark, hand 2, first two signs | 7 | −2.06 | −4.50 ± 1.84 | 0.085 | | +6.42 ± 3.27 | 94% |
| f76r, line under a mark, form B, first sign | 8 | −0.71 | −5.88 ± 2.07 | 0.008 | | +4.77 ± 3.74 | 76% |
| f76r, line under a mark, form B, first two signs | 8 | −1.06 | −5.48 ± 1.72 | 0.003 | | +6.53 ± 3.45 | 85% |
| f76r, whole block, hand 2, first sign | 20 | −11.38 | −19.86 ± 3.65 | 0.013 | | +14.00 ± 5.53 | 100% |
| f76r, whole block, hand 2, first two signs | 20 | −11.24 | −14.68 ± 3.09 | 0.143 | | +17.31 ± 5.17 | 100% |
| f76r, whole block, form B, first sign | 23 | −12.55 | −19.23 ± 3.87 | 0.049 | | +12.98 ± 5.95 | 98% |
| f76r, whole block, form B, first two signs | 23 | −13.74 | −17.98 ± 3.41 | 0.117 | | +17.27 ± 5.59 | 100% |
| f66r, best pairing, form B, first sign | 32 | +6.16 | +1.20 ± 2.84 | 0.040 | | +10.05 ± 3.75 | 82% |
| f66r, best pairing, form B, first two signs | 32 | +0.27 | −1.27 ± 3.37 | 0.326 | | +12.73 ± 4.30 | 93% |

On f49v by marks (hand 1, first sign): under `y` five lines start with `o o ch o y`, the sum −1.41 and the own row of the table is the eighth best of nine; under `o` three lines on `q q sh` (−1.10, seventh); under `r` three lines on `ch d q` (−1.11, seventh); under `e` four lines on `sh q o q` (−0.08, fifth); under `s` one line on `q` (−1.84, ninth).

**Result: does not hold on f49v; undecided on f76r and f66r.**

- On f49v the own row of the table comes out worse than shuffling and than foreign rows, in all four forms. The test at the same time sees a planted signal in 59 to 93% of runs, so it is not a zero from lack of data.
- On f76r p is low for the line right under a mark (0.003 to 0.008, only hand 2 with the first two signs 0.085), weaker for the whole block (0.013 to 0.143). The sum is, however, negative everywhere: the row of the table does not predict the beginnings, shuffling is just still worse. That is done by two lines starting with `q`, which stand under the marks `d` and `q`. Seven to eight lines cannot bear more.
- On f66r 0.040 comes out for the first sign and 0.33 for the first two signs, with a pairing that is not known and is searched for.
- Of the 14 p computed by this test six are below 0.05, all on f76r and f66r. In both forms of the beginning at once only f76r with the table of form B (0.008 and 0.003), and that with a negative sum.

**What this says about the aid.** The column on f49v is not a written-down end of the previous word and the seam is not carried by it across the beginning of a line. It is a [row](rada_znacek.md#three-places) with its own order (the six three times), which does not show at the beginning of the line under it in any of the ways tried so far: neither by the content of the line (`docs/archiv/hypotezy_agenti/mechanismus.md`, T5), nor by the seam.

## 2. The letter before a line as the previous word in the whole manuscript

**The question.** Does the base of the first word of a line (without the [extra letter](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)) behave like a word that follows a word ending in this letter?

**How it was measured.** Lines from the second in a paragraph whose first word is read as a letter `y`, `d`, `s` or `o` and a base. The seam table from pairs inside lines of the same hand. The measure: bits from the row of the table for the letter, on the beginning of the base, average per line. Controls: the letters shuffled among the lines (1000 times) and all 24 ways to assign four rows of the table to four letters (the own assignment should be the best). A planted signal: the beginning of a base drawn from the row of the table for its letter. Two variations of the table: without beginnings on `q` (an extra letter never stands before `q`, so the row `-y` would lose already for that reason) and only from words of three or more signs (a lone `s` or `o` inside a line may itself be a torn-off letter, see test 7).

**Numbers.** The first sign of the base, bits per line.

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| lines with a letter (`y` / `d` / `s` / `o`) | 434 (161 / 123 / 75 / 75) | 377 (96 / 97 / 146 / 38) | 344 (118 / 74 / 111 / 41) |
| own row of the table | +0.296 | +0.334 | +0.371 |
| letters shuffled | −0.249 ± 0.056 | −0.425 ± 0.073 | −0.487 ± 0.064 |
| at least as high when shuffled | 0 of 1000 | 0 of 1000 | 0 of 1000 |
| planted signal | +0.302 ± 0.045 | +0.678 ± 0.069 | +0.430 ± 0.057 |
| rank of the own assignment of 24 | 1st | 2nd (better comes out with `y` and `o` swapped) | 1st |
| the same seam inside a line, on the held-out half | +0.166 | +0.201 | +0.228 |

By letters: bits from the own row, in brackets how much a planted signal would give, after a semicolon the row of the table that fits best.

| letter | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| `y` | +0.04 (+0.10); own | −0.27 (+0.17); `-l` +0.60 | −0.43 (+0.17); `-l` +0.56 |
| `d` | +0.25 (+0.33); `-s` +0.53 | −0.38 (+0.36); `-r` +0.73 | −0.20 (+0.12); `-n` +0.42 |
| `s` | +0.98 (+0.45); own | +1.12 (+1.18); own | +1.46 (+0.77); own |
| `o` | +0.23 (+0.58); own | +0.68 (+0.86); own | +0.77 (+0.90); own |

- Without beginnings on `q` in the table: `y` +0.13 / −0.01 / −0.17. The letter `y` thus does not fit even when `q` is forgiven it.
- A table only from words of three or more signs: `s` +0.79 / +1.25 / +1.47; `o` −0.01 / +0.41 / +0.82. The agreement holds for `s`, for `o` in hand 1 it disappears.
- What stands where (hand 2): after a word on `-y` the next word starts with `q` 33%, `o` 19%, `d` 10%; after the letter `y` the base starts with `k` 29%, `t` 24%, `ch` 20%, `sh` 19%. After a word on `-s`: `a` 46%, `o` 23%; after the letter `s`: `o` 51%, `a` 40%. After a word on `-o`: `l` 22%; after the letter `o`: `l` 37%. After a word on `-d`: `q` 26%, `o` 24%; after the letter `d`: `sh` 38%, `ch` 30%, `a` 23%.
- Words inside a line that end in `s` are 38 / 27 / 13% the sign `s` alone; for `o` 11 / 31 / 13%; for `y` 1 to 2%.

**Result: holds for `s` and `o`, does not hold for `y` and `d`; as a whole it does not hold.**

- The summary number comes out (the own row above shuffling, 0 of 1000) and misleads. It is held up by `s` and `o`. For `y` and `d`, which make 65, 51 and 56% of lines, the own row of the table is negative in hands 2 and 3 and rows of other signs fit better.
- The test sees a planted signal in 100 of 100 runs. If `y` behaved like a word end, it would give +0.10 to +0.17 bit and a positive sign; it gives −0.27 and −0.43.
- The main rule of the seam (after `-y` comes `qo-`) does not carry to the beginning of a line at all.

**What this says about the aid.** The letter before the first word of a line is not "the last sign of a non-existent word". The agreement for `s` and `o` can be read the other way round: pairs such as `s` + `aiin` and `o` + `l…` are one piece (a word with a detachable first sign) and appear in the seam table because the same first sign is occasionally written with a space also inside a line. Test 7 confirms this. The aid thus needs a front piece of a word that can be written separately, not a state carried from the end of a line.

## 3. The end of a line and the beginning of the next line

**The question.** Is the [seam](../../PROPERTIES.md#seam-between-words) across the end of a line really interrupted (`docs/FACTS.md`, D5 to D7 and E1), or does the extra letter replace it?

**How it was measured.** Pairs "the last word of a line, the first word of the next line of the same paragraph". How many bits the last sign of the first word says about four things at the second: about the extra letter (or about there being none), about the first sign of the base, about the first two signs of the base and about the first sign of the whole word. The measure is the mutual information above the average of the same after shuffling the targets inside a page (40 times; the deviation of the shuffling is after the sign ±). The same for pairs of neighbouring words inside a line, with the same criterion of the extra letter, and the second time reduced to the same number of pairs. A planted signal: the first word of the next line replaced by a word that follows inside a line after the same last sign.

**Numbers.** In thousandths of a bit.

| hand, target | across the line end | inside a line | inside, the same number of pairs |
|---|---|---|---|
| hand 1 (1250 line ends), extra letter | −2 ± 7 | +8 | +10 ± 5 |
| hand 1, first sign of the base | +1 ± 10 | +91 | +88 ± 10 |
| hand 1, first two signs of the base | −27 ± 14 | +116 | +94 ± 15 |
| hand 1, first sign of the whole word | −13 ± 9 | +135 | +130 ± 9 |
| hand 2 (1067), extra letter | −7 ± 6 | +8 | +3 ± 5 |
| hand 2, first sign of the base | −5 ± 12 | +185 | +185 ± 10 |
| hand 2, first two signs of the base | −2 ± 16 | +215 | +210 ± 14 |
| hand 2, first sign of the whole word | −6 ± 12 | +261 | +250 ± 10 |
| hand 3 (892), extra letter | −2 ± 7 | +4 | +2 ± 5 |
| hand 3, first sign of the base | +10 ± 12 | +201 | +201 ± 11 |
| hand 3, first two signs of the base | −26 ± 18 | +227 | +210 ± 18 |
| hand 3, first sign of the whole word | +0 ± 13 | +241 | +231 ± 10 |

- A planted seam across the end of a line would give +123 ± 10, +263 ± 11 and +303 ± 10 (hands 1, 2, 3). So the test would see it with the same power as inside a line.
- The same on one number: the next word starts with `q` after a word on `-y` inside a line in 14 / 33 / 31% and after another sign in 7 / 7 / 8%; across the line end in 15 / 22 / 8% against 16 / 20 / 7%.
- The first word of the next line has an extra letter after `-y` in 33 / 36 / 37%, after another sign in 36 / 35 / 39%.

**Result: the seam across the end of a line is interrupted completely and the extra letter does not replace it.**

All twelve numbers across the line end lie within two deviations of zero, most within one. The last sign of a line says nothing about whether the next line will get an extra letter, or which, or how the base under it starts.

**What this says about the aid.** At the end of a line the state of the seam is discarded and the first word of a line is set from elsewhere: by the word to which the letter sticks (E14) and by the beginning of the line above it (test 4). A machine that carried the last sign of a line across the margin in any form does not correspond to this measurement.

## 4. Stepping of the first sign of a line in detail

**The question.** Is the direction in the alternation of the first sign of a line (`docs/pozorovani/znacky_nastaveni.md`: `q` above `ch` 37:12) a cycle by which one steps, and to whom does it belong: the whole first sign, the base, or the extra letter?

**How it was measured.** The steps are pairs of lines one under another in one paragraph with a different value. Four measures:

1. *One-sidedness:* the sum of (a above b − b above a)² / both over all pairs of values. Against two controls: each pair turned randomly (1000 times) and the values shuffled only among lines of the same hand, the same position in the paragraph (first to sixth line, further together) and the same nature "last line of a paragraph" (300 times). The second control holds the composition by position, so a direction that is made only by position remains in it.
2. *Circle:* the eight most frequent values, all 5040 orders on a circle. The best order is found on every second page and on the others the share of steps that go one place forward is measured; then the other way round and the average. Against all other orders on the same pages and against shuffling by position. A planted signal: a disc that steps in 15 and in 30% of lines.
3. *Continuation:* does a step two lines lower go two places forward on the same circle? A disc does so, favourite pairs do not.
4. *Length of the cycle:* the best cycle of 3 to 8 values, on held-out pages (forward − back) / (forward + back). And return: how often the same value stands 1 to 8 lines lower.

All three times: for the first sign of a line (`f` is read as `p`), for the first sign of the base after the extra letter is torn off and for the extra letter itself (including the value "none").

**Numbers: the direction of the first sign of a line.**

| selection | steps | one-sidedness | pairs turned | position in the paragraph held | `q` above `ch` | `q` above `y` | `y` above `d` |
|---|---|---|---|---|---|---|---|
| all, lines 4+ | 1366 | 131 | 78 ± 10 (0 of 1000) | 74 ± 10 (0 of 300) | 37:12 | 40:18 | 58:33 |
| hand 1, lines 4+ | 565 | 72 | 50 ± 7 (2) | 50 ± 7 (1) | 16:3 | 21:6 | 17:14 |
| hand 2, lines 4+ | 553 | 73 | 57 ± 8 (27) | 51 ± 7 (2) | 17:8 | 14:9 | 26:13 |
| hand 3, lines 4+ | 200 | 45 | 44 ± 7 (409) | 38 ± 6 (36) | 3:0 | 3:3 | 10:4 |
| hand 3, lines 2+ | 524 | 72 | 53 ± 8 (21) | 56 ± 7 (4) | 6:1 | 8:6 | 35:27 |
| herbal, lines 2+ | 1050 | 102 | 64 ± 9 (2) | 66 ± 9 (0) | 30:14 | 28:15 | 42:27 |
| recipes, lines 2+ | 504 | 74 | 52 ± 8 (5) | 56 ± 7 (3) | 7:1 | 8:6 | 34:28 |
| baths, lines 2+ | 520 | 59 | 49 ± 7 (104) | 47 ± 7 (14) | 15:8 | 23:12 | 14:5 |
| first line above the second | 720 | 614 | 60 ± 8 (0) | 620 ± 8 (231) | 7:0 | 4:0 | 4:4 |
| second above the third | 600 | 155 | 57 ± 8 (0) | 154 ± 8 (130) | 8:7 | 7:13 | 35:29 |
| third above the fourth | 459 | 65 | 54 ± 8 (96) | 61 ± 7 (77) | 12:6 | 24:4 | 23:16 |
| fourth to sixth above the next | 726 | 89 | 67 ± 8 (5) | 64 ± 8 (1) | 18:6 | 24:15 | 34:18 |
| seventh and further above the next | 640 | 90 | 58 ± 9 (1) | 54 ± 8 (0) | 19:6 | 16:3 | 24:15 |

In brackets is how many times the control gave at least as much as the manuscript. The other sections have under 150 steps.

**Numbers: the circle, continuation, length (the first sign of a line, lines 2+).**

| | all | hand 1 | hand 2 | hand 3 |
|---|---|---|---|---|
| steps one place forward, held-out pages | 0.192 | 0.252 | 0.217 | 0.234 |
| one place back on the same circle | 0.166 | 0.145 | 0.162 | 0.182 |
| average of all orders | 0.143 | 0.143 | 0.143 | 0.167 |
| orders equally good or better | 373 of 10,080 | 5 of 10,080 | 262 of 10,080 | 159 of 1440 |
| position in the paragraph held | 0.161 ± 0.013 | 0.164 ± 0.016 | 0.173 ± 0.018 | 0.185 ± 0.021 |
| planted disc, a step in 15% of lines | 0.299 ± 0.011 | 0.288 ± 0.022 | 0.293 ± 0.029 | 0.311 ± 0.036 |
| planted disc, a step in 30% of lines | 0.440 ± 0.009 | 0.434 ± 0.013 | 0.441 ± 0.021 | 0.458 ± 0.029 |
| two lines lower two places forward | 0.143 | 0.148 | 0.157 | 0.173 |
| the same with the position held | 0.143 ± 0.008 | 0.145 ± 0.015 | 0.148 ± 0.016 | 0.171 ± 0.026 |
| the same for a planted disc 15% / 30% | 0.160 / 0.234 | 0.165 / 0.236 | 0.164 / 0.234 | 0.184 / 0.261 |

- The order found: hand 1 on both halves of pages the same, `o q ch d sh s t y`. For all hands together the halves do not agree (`q s y d t ch sh o` and `q ch sh t s d y o`), for hand 2 neither.
- The length of the cycle, all: (forward − back) / (forward + back) is for 3 to 8 values +0.27, +0.20, +0.21, +0.24, +0.22, +0.21; with the position held 0.00 to +0.02 ± 0.05 to 0.08. No length stands out. The best triple is `q y d`.
- The return of the same value 1 to 8 lines lower, all: 0.085, 0.193, 0.170, 0.176, 0.160, 0.183, 0.164, 0.143; with the position held 0.140 to 0.143. In deviations: −8.8, +6.6, +3.3, +3.9, +2.0, +3.1, +1.6, +0.2.

**Numbers: the base and the extra letter.**

| | first sign of the line | first sign of the base | extra letter |
|---|---|---|---|
| one-sidedness, lines 4+ | 131 | 101 | 10 |
| pairs turned | 78 ± 10 (0 of 1000) | 90 ± 11 (141) | 10 ± 4 (406) |
| position in the paragraph held | 74 ± 10 (0 of 300) | 86 ± 10 (27) | 7 ± 3 (46) |
| by hands 1 / 2 / 3, at least as high of 300 | 1 / 2 / 36 | 66 / 145 / 270 | 64 / 66 / few steps |
| circle, one place forward | 0.192 | 0.202 | 0.278 |
| circle with the position held | 0.161 ± 0.013 (0 of 60) | 0.152 ± 0.011 (0 of 60) | 0.286 ± 0.012 (44 of 60) |
| two lines lower two places | 0.143 (0.143 ± 0.008) | 0.141 (0.144 ± 0.011) | 0.220 (0.218 ± 0.012) |
| the same value one line lower | 0.085 against 0.140 | 0.084 against 0.117 | 0.450 against 0.463 |

`q` above `ch` is for the base 59:39 (for the first sign of a line 37:12): after tearing off the letters, lines are added where `ch` stands only after the letter, and the ratio is diluted.

**Result: the direction holds, the cycle does not hold.**

- **The direction is not a shadow of position in the paragraph.** The control that holds the composition by position gives 74 ± 10 against 131 in the manuscript, 0 of 300. In the first three lines of a paragraph, on the contrary, the whole direction is the work of position (614 against 620, 155 against 154, 65 against 61); the direction that position does not explain starts at the fourth line and holds from the seventh on (90 against 54 ± 8).
- **By hands and sections:** hand 1 and hand 2 yes (1 and 2 of 300), hand 3 weakly (36 of 300 from the fourth line, 4 of 300 from the second). The herbal yes (0 of 300), recipes yes (3 of 300), baths weakly (14 of 300).
- **The circle is found, but it does not step.** The share of steps one place forward is above the control (0.192 against 0.161 ± 0.013; hand 1 0.252 against 0.164 ± 0.016), but deep below a disc with a step in 15% of lines (0.29 to 0.31). By direct proportion between the control and the disc that makes a step in about 3% of lines for all hands and in about 11% for hand 1. And two lines lower the step does not continue: 0.143 against 0.143 ± 0.008, a disc would give 0.160 to 0.234.
- **No length of cycle.** The predominance of "forward" is the same for three and for eight values and the same value does not return after a certain number of lines, but two to six lines lower still slightly more often and most right every other line. That is an alternation of two or three favourite beginnings in a paragraph, not rotation.
- **The direction belongs mainly to what is visible.** From the fourth line on, after tearing off the extra letter, the direction for the base disappears (27 of 300, by hands 66 to 270 of 300) and for the letter itself too (46 of 300). For the base a weak direction remains between the third and fourth line (93 against 78 ± 8, 12 of 300) and the circle above the control only for all hands together (0.202 against 0.152 ± 0.011), not by hands (433, 1130 and 3244 orders of 10,080 equally good). Deep in a paragraph the direction is carried by pairs where one member is a base without a letter and the other a letter (`q` above `y`, `q` above `ch`, `y` above `d`). That agrees with E14: the vertical avoidance concerns what is visible at the beginning of a line.

**What this says about the aid.** A disc turned by a line that would determine the first sign does not correspond to the text: the step would have to be in units of percent of lines and it does not continue. What corresponds to it is a scribe who, in choosing the beginning of a line, looks at the beginning of the line above, does not repeat the same sign and after some signs reaches rather for a certain other (`q` → `ch` or `y`, `y` → `d`, for hand 1 `o` → `q`). It is a rule of the eye on a finished page, not a state of the aid. The result of T6 in `docs/archiv/hypotezy_agenti/mechanismus.md` (the same step is given by random favourites of pairs) is thereby confirmed from the other side.

## 5. Checks that failed for the mechanism tests (T2 and T4)

**The question.** Why did the tests T2 and T4 not find the planted marks and classes in the shortcut M2, and does their conclusion change after the check is corrected?

**How it was measured.** The core `write` from `scripts/archive/keyword_cipher.py` is copied in `scripts/archive/analysis/owed_tests.py` so that for each written word it returns what it arose from (the input word, the chosen core, the chosen ending, the class, whether it is a mark). The copy writes the same text as the original, word by word (verified for Latin and Italian). The functions of the tests (`uneven`, `class_test`, `kappa`) are imported from `scripts/archive/analysis/todo_mechanism.py` unchanged.

### T4: classes of endings

**Why the check failed.** The suspicion that `t4` computes the "known" classes differently from how the cipher uses them was not confirmed: both are the order of endings in template B modulo 5 and the classes come out the same (`ain dy ol`, `edy al l`, `y ey r`, `ar eey or`, none + `eedy am`). The causes are two other ones.

| | Latin | Italian |
|---|---|---|
| rare cores (2 to 6 occurrences), as `t4` sees them | 14 | 41 |
| pairs on different sheets | 111 | 171 |
| input words per rare core | 2.43 | 2.76 |
| pairs with the same real class | 77% | 39% |
| a re-cut word has the core / ending as the cipher chose it | 88% / 90% | 92% / 94% |
| the same search when instead of the core the input word is taken: pairs | 5314 | 3312 |
| agreement of known classes / found classes on the held-out half | 1.00 / 1.00 | 1.00 / 1.00 |

1. **The cipher almost has no rare cores.** The core in it is the first two letters of the word over a stock of 60 cores, so every core is frequent. T4 works only with cores of 2 to 6 occurrences and there are 14 and 41 of those; the manuscript has them in 317 to 768 pairs.
2. **A rare core there is not one keyword.** It stands for 2.4 to 2.8 different input words, which have a different last letter, so a different class. The assumption of T4 ("the same core on another sheet has the same class") does not hold in this cipher, even though it has classes.

The search itself works: when it is given the input word instead of the core, it returns the classes of the cipher exactly except for two merged (the cipher has five and never writes the ending `n`, so a search for five classes uses one on `n`).

**The corrected check.** Three ciphers in which a rare core arises honestly, without marks, and the written word is cut again in the same way as for the manuscript: "mixed" and "skeleton+vowel" from `scripts/archive/keyword_cipher.py` (the core from the consonants of the word, the class from the last vowel) and a new "keyword" (every input word has its own core, the class from the last letter). Read in mode (b) as in the original T4: 12 full endings, classes of at least two, four classes.

| | pairs | without merging | 4 classes, held-out half | 95% of random divisions | known classes | found against known |
|---|---|---|---|---|---|---|
| hand 1 | 454 | 0.30 | 0.49 | 0.38 | | |
| hand 2 | 317 | 0.23 | 0.38 | 0.29 | | |
| hand 3 | 436 | 0.23 | 0.43 | 0.30 | | |
| keyword, Latin | 5058 | 0.23 | 0.57 | 0.31 | 0.57 | 0.78 |
| keyword, Italian | 2495 | 0.35 | 0.86 | 0.47 | 0.87 | 0.78 |
| skeleton+vowel, Latin | 1292 | 0.17 | 0.32 | 0.22 | 0.34 | 0.67 |
| skeleton+vowel, Italian | 1132 | 0.13 | 0.23 | 0.18 | 0.25 | 0.24 |
| mixed, Latin | 1628 | 0.05 | 0.12 | 0.10 | 0.12 | 0.20 |
| mixed, Italian | 1520 | 0.06 | 0.13 | 0.10 | 0.13 | 0.24 |

The last column is the adjusted Rand index (1 = the same partition). In mode (a) with all 16 endings the search returns for the cipher "keyword" over Latin the classes exactly (index 1.00).

**Result of T4: the check passes after the correction and the conclusion narrows.**

- Where a rare core is one keyword, the search finds the classes and the agreement jumps from 0.23 and 0.35 to 0.57 and 0.86, so exactly to what the known classes give. The manuscript has 0.38 to 0.49. A jump of this size is not in it. That confirms the original conclusion, now with a check that holds.
- What is new is that a cipher where the core carries only the consonants of an inflected word has classes and the test sees little of them: 0.23 to 0.32 against 0.13 to 0.17 without merging. The same keywords in different cases have the same core and a different last vowel. The manuscript with 0.38 to 0.49 against 0.23 to 0.30 lies between this cipher and the cipher "keyword".
- The original sentence "the ending carries nothing about the keyword and M2 shrinks to the core" is thus stronger than the numbers can bear. It holds only: **the form of M2 where the core is the whole keyword in one form and the ending its class is excluded.** The form where the core is the beginning of an inflected word and the ending the class of its end T4 does not decide.
- The second argument of the original conclusion remains: the found classes of the manuscript (`al ar am ain`, `ey edy`, `eey eedy`) group endings with the same beginning, not interchangeable forms of one class, as M2 draws them.

### T2: marks for ordinary words

**Why the check failed.** T2 looks for words that do not follow the fashion of their ending. The marks in `scripts/archive/keyword_cipher.py`, however, are not fixed words: a mark goes through the cipher like any other word and its ending is chosen by the fashion of the sheet and the seam.

| | Latin | Italian |
|---|---|---|
| share of marks in words | 48% | 64% |
| different written forms of one mark | 9.6 | 9.5 |
| the most frequent form covers | 24% | 23% |
| forms from marks among the 60 most frequent words | 55 | 59 |
| correlation of the form with the other words of the same ending, marks / others | +0.29 / +0.12 | +0.29 / +0.23 |
| marked by the test | 3 | 3 |

The mark `§a` is written in Latin `qokkdy` 502 times, `okkdy` 332 times, `qokkol` 329 times, `qokkain` 242 times. The forms go with the fashion of their ending more than other words. The test thus cannot find them, and that from the construction of the cipher: the assignment of the check ("the test must find exactly the marks") asked of T2 something that this cipher does not contain.

**The corrected check.** Each mark is one fixed word (the most frequent words of the template by order: `chedy`, `ain`, `qokain`, `okain`…), the rest goes through the cipher as before, the text stays in the order of speech. Four densities of marks over Latin and Italian.

| marks | Latin: found / fixed words | Italian | falsely marked |
|---|---|---|---|
| the 200 most frequent words as 8 marks (47 and 61% of words) | 3 / 8 | 2 / 8 | 0, 0 |
| the 50 most frequent as 4 marks (32 and 42%) | 0 / 4 | 2 / 4 | 0, 0 |
| the 8 most frequent as 8 marks (19 and 22%) | 1 / 8 | 1 / 8 | 0, 0 |
| the 4 most frequent as 4 marks (14 and 16%) | 2 / 4 | 2 / 4 | 0, 0 |
| no marks | 0 | 0 | 0, 0 |

Altogether the test finds 13 of 48 fixed marks (27%). Of them 25 of 48 are even: the ordinary words of speech from which the marks arise do not themselves stand evenly.

**Result of T2: the conclusion does not change, it remains undecided; it is known why, however.**

- The test has low power even for marks in the most favourable form: it finds a fixed word in one case of four. That hand 2 has no marked word thus does not speak against marks.
- It marks falsely almost never: 0 words in ten cipher texts. The five marked words in hand 3 (`chedy`, `ol`, `chckhy`, `air`, `okair`) are a number that a text with four to eight fixed marks gives (0 to 3 found). Against that stands the original finding that `gen_d` without content marks two words, of them `ol` and `chckhy`.
- Marks that are written with a variable ending as in `scripts/archive/keyword_cipher.py` T2 does not see at all. This form of M2 remains unverifiable by this test.

**What this says about the aid.** T4: an aid where the core of a word is the whole keyword and the ending its class is excluded; an aid that takes the beginning from the keyword and the class from the end is not excluded. T2: the question whether `chedy` and `ol` in hand 3 are marks for ordinary words this test cannot close. It would need a measure that finds fixed marks in at least three cases of four.

## 6. A place in a word named by a mark, in the whole manuscript

**The question.** Do neighbouring lines of the same paragraph differ mainly in one part of a word, that is, does the distribution of one part change between lines while the others stay?

**How it was measured.** Five parts, read off each word: the beginning (`qo`, `o`, `q`, `d`, `y`, `s` or nothing), the final sign (`n`, `r`, `l`, `m`, `s` or nothing, before a possible last `y`), the last place (`y` or nothing), the number of `e` (0 to 3) and the gallows (the first of `k`, `t`, `p`, `f` and their forms with a bench, or nothing). Only words inside a line are taken, without the first and last, and lines that have at least three of them. For each pair of neighbouring lines and each part: the distance of the distribution of the part between the two lines (half the sum of the differences of shares) against the same distance when the words of both lines are dealt anew (200 times). From that three numbers:

- how many the distance of the given part over all pairs is above dealing, in deviations;
- for each pair of lines the part that changed most, and the second in order, in deviations of its own dealing: when one part moves, only the first number grows, when the whole line, both grow;
- the correlation of the changes of two different parts over pairs of lines: when always only one part moves, it falls, when the whole line, it rises.

Control: the words of two lines dealt anew and measured like the manuscript (10 times). Planted signals: ONE randomly selected part of the upper line rewritten with values from another line of the same hand, in half of the words and in all words (5 runs each); and the WHOLE upper line taken from elsewhere of the same hand (5 runs).

**Numbers.** The distance above dealing, in deviations.

| | beginning | final sign | last `y` | number of `e` | gallows |
|---|---|---|---|---|---|
| hand 1, neighbouring lines (935 pairs) | +1.2 | +2.6 | +1.7 | +3.1 | +2.3 |
| hand 1, every other line (719) | 0.0 | +4.3 | +3.0 | +2.8 | +3.6 |
| hand 2, neighbouring (970) | −1.6 | −0.6 | +0.7 | −0.8 | +3.2 |
| hand 2, every other (819) | −2.3 | −0.2 | −0.6 | +1.2 | +2.9 |
| hand 3, neighbouring (843) | +1.4 | −0.4 | +2.6 | +1.4 | +7.7 |
| hand 3, every other (554) | +0.3 | +0.8 | +2.2 | +2.9 | +5.8 |
| control, dealt anew | 0 ± 1 | 0 ± 1 | 0 ± 1 | 0 ± 1 | 0 ± 1 |
| one part in all words | +4.5 to +5.9 | +5.1 to +5.7 | +3.1 to +3.8 | +4.5 to +5.8 | +4.4 to +5.5 |
| the whole line from elsewhere | +7.4 to +9.8 | +7.7 to +10.1 | +6.0 to +8.1 | +10.4 to +14.4 | +7.1 to +10.9 |

Per pair of lines, in deviations of its own dealing.

| | the most changed part | the second | average of all parts | correlation of the changes of two parts |
|---|---|---|---|---|
| hand 1, manuscript | +1.251 | +0.516 | +0.070 | +0.078 |
| hand 1, control | +1.143 ± 0.024 | +0.418 ± 0.015 | −0.003 ± 0.012 | +0.075 ± 0.015 |
| hand 1, one part in half of the words | +1.220 ± 0.032 | +0.456 ± 0.025 | +0.032 ± 0.013 | +0.055 ± 0.007 |
| hand 1, one part in all words | +1.540 ± 0.033 | +0.614 ± 0.029 | +0.169 ± 0.017 | +0.017 ± 0.015 |
| hand 1, the whole line from elsewhere | +1.654 ± 0.026 | +0.822 ± 0.021 | +0.312 ± 0.020 | +0.088 ± 0.016 |
| hand 2, manuscript | +1.134 | +0.420 | +0.018 | +0.179 |
| hand 2, control | +1.106 ± 0.033 | +0.429 ± 0.022 | −0.001 ± 0.014 | +0.162 ± 0.014 |
| hand 2, one part in half of the words | +1.210 ± 0.042 | +0.475 ± 0.023 | +0.038 ± 0.022 | +0.122 ± 0.011 |
| hand 2, one part in all words | +1.502 ± 0.016 | +0.597 ± 0.030 | +0.150 ± 0.011 | +0.073 ± 0.012 |
| hand 2, the whole line from elsewhere | +1.513 ± 0.041 | +0.747 ± 0.031 | +0.273 ± 0.026 | +0.176 ± 0.020 |
| hand 3, manuscript | +1.281 | +0.547 | +0.092 | +0.179 |
| hand 3, control | +1.143 ± 0.034 | +0.445 ± 0.023 | +0.002 ± 0.018 | +0.128 ± 0.014 |
| hand 3, one part in half of the words | +1.270 ± 0.035 | +0.504 ± 0.035 | +0.055 ± 0.020 | +0.089 ± 0.020 |
| hand 3, one part in all words | +1.587 ± 0.019 | +0.633 ± 0.033 | +0.176 ± 0.017 | +0.046 ± 0.008 |
| hand 3, the whole line from elsewhere | +1.651 ± 0.029 | +0.858 ± 0.018 | +0.345 ± 0.013 | +0.161 ± 0.016 |

**Result: does not hold.**

- **Lines differ little from each other.** The average change of a part is +0.07, +0.02 and +0.09 deviations; rewriting one part in all words gives +0.15 to +0.18 and a foreign line +0.27 to +0.35. Hand 2 hardly differs from the dealt text.
- **Where they differ, one part does not move.** For hand 1 the most changed part rose by 0.108 and the second by 0.098 above the control; for hand 3 by 0.138 and 0.102. When one part changes, the first rises about twice as much as the second (by 0.40 and 0.20), when the whole line is exchanged, almost equally (by 0.51 and 0.40). The manuscript behaves as the second case. The correlation of the changes of two parts is in hand 1 the same as in the control (0.078 against 0.075 ± 0.015), in hand 3 higher (0.179 against 0.128 ± 0.014); a planted one part lowers it (to 0.017 and 0.046).
- **Which part changes most and least.** Most the gallows: +7.7 deviations in hand 3, +3.2 in hand 2, +2.3 in hand 1. In hand 1 also the number of `e` (+3.1) and the final sign (+2.6). Least the beginning of a word (+1.2, −1.6, +1.4) and in hands 2 and 3 the final sign (−0.6 and −0.4).
- **Power.** One part rewritten in all words of a line is clearly visible (average +0.15 to +0.18, the correlation 4 to 6 deviations lower). Rewritten in half of the words it is visible only by half (the correlation 1 to 3 deviations lower). A weaker phenomenon of this kind the test does not exclude.

**What this says about the aid.** Between lines one place of the aid is not rebuilt. A line has a small colour of its own that goes through several parts at once and sits most on the gallows (in one line `k` predominates, in the next `t`). That is the known [echo](../archiv/EXPERIMENTY_do_2026-10-29.md#ozvena-vraci-se-stejne-jadro) (the same core returns in three or four words), not a mark that says which part moved. The five marks `o r y e p` as names of five parts of a word have no support in ordinary text.

## 7. A single sign between words as a seam written separately

**The question.** Does a single sign standing between words (in the text, in columns, in the rings of f57v) play the role of the last sign of the previous word, so an end or a setting without a word?

### (a) The word after a one-sign word, in the whole text

**How it was measured.** Places where inside a line a word of a single sign X stands between two longer words. Three readings, each gets bits against ordinary beginnings and ends of words:

- **an end without a word:** the next word starts as after a word ending in X (a row of the seam table);
- **the first sign of the next:** the next word starts as words starting with X continue (the second sign), and X is after the word before it a probable beginning;
- **the last sign of the word before it:** the word before X ends as words end just before a final X (the penultimate sign), and the next word starts as after X.

The tables are from pairs of longer words of the same hand, one-sign words are not in them. Control: the tag X given to random places (200 times). Planted signals: the same number of places made by each reading (a word torn after the first sign; a word torn before the last sign; a word drawn from those that stand after `-X`). In addition a plain count: how often X + the next word, or the word before + X, is a word attested in the text at least twice, against a random pair.

**Numbers.** Bits per place.

| hand, sign | places | end | first sign of the next | last sign of the previous | best reading (lead in standard errors) | X + next is a word (chance) | previous + X is a word (chance) |
|---|---|---|---|---|---|---|---|
| 1, `s` | 146 | +0.63 | +0.47 | −2.13 | end (0.8) | 51% (13%) | 12% (11%) |
| 1, `y` | 51 | +0.22 | +1.20 | −2.64 | first sign (3.2) | 61% (32%) | 35% (29%) |
| 1, `r` | 46 | +0.39 | +2.27 | +1.55 | first sign (1.8) | 30% (7%) | 57% (7%) |
| 1, `o` | 35 | +0.90 | +1.60 | −2.47 | first sign (1.9) | 66% (32%) | 3% (7%) |
| 1, `d` | 21 | +0.25 | +0.99 | −1.43 | first sign (1.0) | 67% (24%) | 10% (7%) |
| 1, `l` | 16 | +0.03 | +1.47 | +1.54 | last sign (0.1) | 38% (32%) | 75% (6%) |
| 2, `s` | 49 | +2.31 | +2.12 | +0.69 | end (0.7) | 84% (22%) | 18% (7%) |
| 2, `y` | 45 | +0.01 | −0.30 | −3.46 | end (0.6) | 49% (28%) | 56% (23%) |
| 2, `r` | 34 | +1.22 | +1.87 | −3.26 | first sign (2.6) | 74% (18%) | 18% (5%) |
| 2, `o` | 27 | +0.83 | +0.05 | −0.21 | end (1.2) | 67% (31%) | 7% (6%) |
| 2, `l` | 22 | +0.50 | +1.58 | −3.17 | first sign (5.0) | 77% (31%) | 18% (5%) |
| 3, `l` | 86 | +0.70 | +1.93 | −1.31 | first sign (5.4) | 60% (26%) | 33% (5%) |
| 3, `y` | 43 | −0.03 | −1.07 | −4.94 | end (2.2) | 42% (23%) | 30% (19%) |
| 3, `r` | 29 | +1.20 | +2.75 | −1.21 | first sign (5.7) | 66% (14%) | 31% (4%) |
| 3, `o` | 26 | +0.20 | +0.37 | −2.95 | first sign (0.3) | 62% (27%) | 0% (4%) |
| 3, `s` | 25 | +1.53 | +1.80 | +0.10 | first sign (1.2) | 80% (20%) | 20% (8%) |

- The tag on random places gives numbers around zero or negative (end −1.0 to +0.2; first sign −2.8 to +0.1; last sign −6.2 to −1.2).
- Planted signals: each of the three readings is recognized for every sign in 98 to 100 runs of 100. What their triple of numbers looks like (hand 2, `s`): a planted end +0.87 / +0.07 / −1.96; a planted first sign +1.65 / +2.39 / −1.15; a planted last sign +0.85 / −3.34 / +7.02. The manuscript has +2.31 / +2.12 / +0.69.
- After a lone `y` the next word starts: hand 1 `k` 47%, `t` 18%, `ch` 14%; hand 2 `k` 18%, `ch` 13%, `t` 13%, `q` 13%; hand 3 `ch` 21%, `o` 14%, `q` 12%. After a longer word on `-y`: `q` 15% (hand 1), 34% (hand 2), 32% (hand 3). The second sign of words starting with `y`: `k` 33 to 38%, `t` 27 to 36%.
- After a lone `s` the next word starts with `a` in 86% (hand 2) and 76% (hand 3); after a longer word on `-s` in 35 and 41%; the second sign of words on `s-` is `a` in 52 and 66%.

### (b) Which signs stand alone

**How it was measured.** The distribution of signs in nine places against the distribution of last signs, first signs and all signs of longer words of paragraph text (hands 1 to 3) and against the distribution of lone signs in the text. The distance is half the sum of the differences of shares (0 = the same, 1 = nothing in common). With a small number of signs the distance comes out large even when they are really drawn from the given distribution; that value is in brackets.

The last sign of a longer word: `y` 41%, `n` 17%, `l` 16%, `r` 15%, `o` 3%, `m` 3%, `s` 2%, `d` 2%. The first sign: `o` 21%, `ch` 17%, `q` 16%, `d` 10%, `sh` 9%.

| place | signs | to last signs | to first signs | to all signs | to the lone in the text | `n`: is (expected from the ends) | `q`: is (expected from the beginnings) | most frequent |
|---|---|---|---|---|---|---|---|---|
| one-sign words in the text | 1086 | 0.42 (0.03) | 0.66 (0.04) | 0.55 (0.05) | | 3 (188.5) | 0 (172.2) | `s` 27%, `y` 22%, `l` 15%, `o` 13%, `r` 12%, `d` 4% |
| the extra letter of the first word of a line | 1735 | 0.67 (0.02) | 0.49 (0.03) | 0.52 (0.04) | 0.39 (0.03) | 0 (301.2) | 137 (275.1) | `y` 22%, `s` 19%, `d` 17%, `t` 9%, `o` 9%, `q` 8% |
| the column of f49v | 26 | 0.62 (0.19) | 0.71 (0.27) | 0.50 (0.31) | 0.49 (0.22) | 0 (4.5) | 0 (4.1) | `y`, `e`, `p`, `o`, `r`, `@140;` |
| the column of f66r | 34 | 0.75 (0.17) | 0.54 (0.23) | 0.53 (0.27) | 0.57 (0.20) | 0 (5.9) | 0 (5.4) | `o`, `p`, `y`, `d`, `x` |
| the column of f76r | 9 | 0.71 (0.30) | 0.57 (0.45) | 0.60 (0.52) | 0.35 (0.33) | 0 (1.6) | 1 (1.4) | `s` three times, `d`, `q`, `o`, `l`, `k`, `r` |
| f57v, ring 1 | 21 | 0.64 (0.21) | 0.45 (0.30) | 0.43 (0.35) | 0.41 (0.24) | 0 (3.6) | 0 (3.3) | `o` 4, `v`, `y`, `d`, `l`, `s`, `r` 2 each |
| f57v, ring 3 | 11 | 0.75 (0.28) | 0.49 (0.40) | 0.48 (0.48) | 0.54 (0.31) | 0 (1.9) | 0 (1.7) | `o` 2, the others 1 each |
| f57v, ring 4 | 28 | 0.56 (0.18) | 0.62 (0.27) | 0.55 (0.29) | 0.43 (0.21) | 0 (4.9) | 0 (4.4) | `l` 5, `r`, `s` 3 each |
| f57v, ring 2 (row) | 68 | 0.69 (0.12) | 0.71 (0.17) | 0.61 (0.20) | 0.65 (0.14) | 0 (11.8) | 0 (10.8) | 17 marks four times each |

In the row "the extra letter" the criterion is without the limitation to four letters, which is why `t` and `q` are in it too.

### (c) f57v: a group of signs and a word

**How it was measured.** Twenty items from `data/f57v_polozky.tsv` (one to three signs and a word after them). The last sign of the group against the first sign of the word, by the same procedure as in test 1: bits from the row of the seam table, words shuffled among the items, a planted signal. A row of the table is available for only 11 items (the table from hand 1) or 13 (hands 1 to 3); the rest end in a rare sign (`v`, `x`, `g`, `@172;`).

![f57v, circles; the second ring from the outside is a row of single signs](../../images/cisla/f57v_kruhy.jpg)

| table | items | own sign | shuffled | p | another row of the table | planted signal | recognized in |
|---|---|---|---|---|---|---|---|
| hand 1 | 11 | +6.07 | −3.68 ± 3.75 | 0.004 | −5.09 ± 2.92 (0 of 5000) | +2.11 ± 2.50 | 47% |
| hands 1 to 3 | 13 | +9.23 | −3.84 ± 3.44 | 0.0002 | −4.64 ± 3.95 (0 of 5000) | +3.82 ± 3.20 | 81% |

By signs (hand 1): `o` before `rkedam` and `lkeeol` +6.29; `s` before `aiin` +2.12; `r` before `opaiin` and `okeey` +0.65; `y` before `daiir`, `chedaiin`, `soeos` +0.22; `l` before `shkeal` +0.11; `d` before `soefchees` and `okeeod` −3.33. In the table from hands 1 to 3 in addition `k` before `eeety` and `sher` +2.79.

### (d) f57v: a pair of signs before a word

**How it was measured.** Neighbouring signs in groups (`o d` twice, `s y` twice, `d o`, `o l`, `o k`, `l o`; `p o`, `a r`, `l g`, `v r` have a first sign with which fewer than 100 words end and are not counted). For each pair: how many times it stands as the last sign of a word and the first sign of the next (a boundary), how many times as neighbours inside a word, and the lift (how many times more than if the two signs met randomly). Control: the second signs shuffled among the pairs (2000 times).

| pair | as a word boundary | lift | rank among 268 kinds of boundary | share of all boundaries | inside a word | lift | words starting with this pair | words ending with it |
|---|---|---|---|---|---|---|---|---|
| `o d` | 108 of 761 words on `-o` | 1.61 | 38th | 0.40% | 1802 | 1.24 | 0.69% | 0.57% |
| `s y` | 33 of 623 | 1.74 | 68th | 0.12% | 92 | 0.70 | 0.02% | 0.18% |
| `d o` | 77 of 374 | 0.93 | 47th | 0.28% | 417 | 0.30 | 0.94% | 0.04% |
| `o l` | 102 of 761 | 3.34 | 40th | 0.37% | 4926 | 3.51 | 3.23% | 9.01% |
| `o k` | 76 of 761 | 3.01 | 48th | 0.28% | 5298 | 3.83 | 6.65% | 0.09% |
| `l o` | 870 of 4446 | 0.88 | 10th | 3.20% | 476 | 0.95 | 0.50% | 0.09% |

- The average binary logarithm of the lift of the eight pairs as a boundary: +0.75; second signs shuffled −0.04 ± 0.36; at least as much in 13 of 2000. Inside a word: +0.19 against −1.54 ± 0.95; in 76 of 2000.
- Six different pairs together make 4.7% of all boundaries between longer words. The six most frequent kinds of boundary make 39.3%; six randomly selected kinds 2.2% ± 2.9%.
- Among the 32 signs of all groups there is no `n`; if they were word ends, 5.6 would be expected.

**Result: does not hold. A single sign is not an end without a word; mostly it is a torn-off first sign of the next word.**

- **(a) By signs.** `r` and `l` in hands 2 and 3: the first sign of the next word, with a lead of 2.6 to 5.7 standard errors (`l chedy` = `lchedy`, `r aiin` = `raiin`); joining with the next word gives an attested word in 60 to 77% against 14 to 31% for a random pair. `y`, `o`, `d` in hand 1: the first sign of the next word (lead 3.2, 1.9 and 1.0). `r` and `l` in hand 1: rather a torn-off end of the word before it (`cho l` = `chol`); a word arises in 57 and 75% against 7 and 6%. `s`: the readings "end" and "first sign" cannot be separated (lead 0.7 to 1.2), because after `s` comes `a` or `o` in both tables; joining `s` with the next word, however, gives a word in 51, 84 and 80% against 13 to 22%, which speaks for the first sign. `y` in hands 2 and 3: no reading fits (all numbers around zero or negative).
- **The decisive number for the hypothesis:** after a lone `y` comes `q-` in 12 to 13% (hands 2 and 3), after a word ending in `-y` in 32 to 34%. So a lone `y` does not trigger the seam.
- **(b) Which signs.** `s`, `y`, `l`, `o`, `r`, `d` stand alone. It is not a sample of word ends: `y` has 22% instead of 41% and `n` is missing (3 of 1086, 188 would be expected). Nor is it a sample of beginnings: `q` and `ch` are missing. All places (the extra letter, columns, rings) are closer to the lone signs in the text or to all signs than to word ends; the column of f76r is indistinguishable from the lone signs in the text (0.35 against 0.33 expected). `n` does not stand in columns and rings even once of 197 signs.
- **(c) [The items of f57v](rada_znacek.md#f57v-marks-in-twos-and-a-word-after-them).** There is a link between the last sign of a group and the beginning of a word (p 0.004 and 0.0002), but it is stronger than the seam alone would give (+6.07 against +2.11 ± 2.50), and it is carried by `o` before `l…` and `r…`, `s` before `aiin`, `k` before `eeety`: the sign and the word are read as one word. `y`, the main sign of the seam, gives +0.22 from three items and `q-` does not stand after it even once. The power of the test is only 47 and 81%.
- **(d) Pairs.** They are signs that go together (lift above shuffling, 13 of 2000), but just as much inside a word (`ol`, `ok`, `od`) as across a space. As word boundaries they are sparse: except `l o` (the tenth most frequent kind of boundary) they stand at the 38th to 68th place and the most frequent seams of the text (`-y` and `q-`, `-n` and `o-`) are not among them at all.

**What this says about the aid.** A single sign is not a setting that would govern the next word as the end of the word before it. It is a piece of a word written with a space, most often its first sign. The set of signs that stand so (`s`, `y`, `l`, `o`, `r`, `d`) is the same in the text, at the beginning of a line and at the margins and it is not a set of word ends, because `n` is missing in it. For the construction of a machine one thing follows: a word has at the front a detachable piece of one sign that can be written separately, omitted or exchanged, and the rest is still an ordinary word. A machine that wrote the seam as a separate mark would have to occasionally write `n` too, and the manuscript does not do that.

## What I am not sure about

- **Test 1, f76r.** The low p (0.003 to 0.049) stands on seven to eight lines and on where three lines starting with `q` fell. I count it as undecided, not as nothing. When reading the scan it would be worth verifying to which line the marks on f76r belong.
- **Test 1, the marks `p` and `k`.** Nine of 26 lines of f49v the test cannot judge, because no words end in `p`, `k` and the small arc. The hypothesis "a mark as a word end" is empty for them, not refuted.
- **Test 2.** The division into "`s` and `o` fit, `y` and `d` do not" I read as a torn-off first sign, not as a seam. It was decided only by test 7; from test 2 alone it does not follow.
- **Test 3.** The measure is mutual information above shuffling inside a page, not a held-out gain as in `docs/FACTS.md`. The numbers inside a line (0.09 to 0.26 bit) are therefore not directly comparable with the lines D and E; for hand 1 it comes out more than "almost nothing".
- **Test 4.** The conversion to "a step in 3% and 11% of lines" is a direct proportion between two controls, not a measurement. For hand 1 the same order `o q ch d sh s t y` was found on both halves of pages and 5 of 10,080 orders are equally good; that is the strongest number for the circle in the whole test and it is refuted only by the fact that two lines lower the step does not continue (0.148 against 0.145 ± 0.015).
- **Test 4, the control by position.** It shuffles among lines of the same hand, not the same page. A favourite of a certain beginning on a page or in a paragraph is not held in it; that is why the return of the same value two to six lines lower is above the control.
- **Test 5, T4.** The cipher "keyword" is mine, not from the project, and its cores after gluing two pieces occasionally coincide for different words (that is why the known classes give for Latin 0.57, not 1). As a ceiling for "core = keyword" it is thus rather low. Ciphers over inflected text I tried only two and only over two texts.
- **Test 5, T2.** The power of 13 of 48 is from eight texts. I took the marks as the most frequent words of the template; with other fixed words it may come out differently.
- **Test 6.** The parts are read off by a simple rule at each word, not by the cut from `scripts/archive/analysis/slot_rings.py`, which does not fit a part of the words. In the first version of the script with that cut the same came out (the gallows in hand 3 most), only on fewer pairs; that version is not in the output. A weak change of one part (in half of the words of a line) the test does not see reliably.
- **Test 7 (a).** The readings "first sign" and "last sign" borrow the same evidence for `r` and `l` in hand 1 (the word before ends in `o`). For `s` I do not separate the readings at all. I take certain and uncertain spaces equally; a large part of the lone signs stands exactly at uncertain spaces, and there "a torn-off piece of a word" is almost the same as "the transcriber was not sure about the space".
- **Test 7 (c), (d).** Twenty items and eight pairs. The result of (c) is conclusive, its interpretation as "the sign and the word are one word" stands on five items.
