# Periods of wheels: is a wheel visible in the text?

> !! **A wheel is not visible in the text.** In no hand, in no part of the word (front piece, count of `e`, back piece) and in no group (words, first words of lines, lines with the same letter, sheets) did a period from 2 to 40 come out: the highest score is 4.1 at the threshold 5 and checks without a wheel give up to 4.5. The test would find a wheel stepped per word or per line that acts on at least half of the words, with P = 4, 6, 12 and 17 every time, and two wheels at once too; a wheel stepped per sheet or only on lines with one letter the test will not see, there are too few steps in the manuscript for that.

*Observation, 3 Oct 2026. RemoteFox's question: a wheel that turns by a step after each word, line or sheet leaves a period in the text; is it visible in the manuscript? Script `scripts/archive/analysis/wheel_periods.py`, output `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`. Measured on the paragraph text of [hands 1, 2 and 3](../../SCRIBES.md) in the transcription `data/ZL3b-n.txt`; a word split into front piece, count of `e` and back piece as in `docs/pozorovani/krouzky.md`. The test follows on from the [period test for the rotating grille](../archiv/hypotezy_agenti/mechanismus.md#period-test-can-a-grille-be-recognised) (`docs/archiv/hypotezy_agenti/mechanismus.md`, group (f)).*

## How it is looked for

A wheel with P positions that turns by a step after each word (line, sheet) is back after P steps. The word at place t and the word at place t + P are thus written from the same position of the wheel. I sum up what falls on the same place of the wheel: for each shift L I compute how often the word at place t has the same piece as the word L further on. With the correct number of positions the shifts P, 2P, 3P light up, at the others nothing rises.

**Series.** For hands 1, 2 and 3 separately, from paragraph text. A word is split into front piece, count of `e` and back piece (`cut` in `scripts/archive/analysis/slot_rings.py`; words that do not fall into the pattern, about a quarter, are left out but hold their place). From that come the series:

- **words:** each word in reading order (wheel stepped per word);
- **lines:** only the first word of each line, line after line (wheel stepped per line);
- **letter:** only the first words of lines that begin with the same sign (`y`, `d`, `s`, `o`, `q`, `ch`, `sh`), each sign separately (wheel stepped only on such a line);
- **sheets:** [each sheet](../archiv/EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu) as the shares of the fifteen most frequent pieces (wheel stepped per sheet).

The series of words, lines and letters begin anew on each sheet; pairs across the boundary of a sheet are not counted.

**Three ways of searching.**

1. *Folding.* For each shift L from 1 to 120: the share of pairs (t, t + L) inside a sheet with the same value. From it the mean of the neighbouring shifts L − 2, L − 1, L + 1, L + 2 is subtracted, so that the slow fading of the echo is not counted (the same core returns within three or four words). The result is expressed in standard deviations of the same quantity in text shuffled inside a sheet (20 shufflings). When the values over all shifts are more scattered than for shuffled text, it is further divided by that variance, so that a word that clusters in the text is not counted as a wheel. The score of the number of positions P is the sum over multiples of P up to 120 divided by the square root of their number. For sheets the same with the similarity of the shares of sheet s and sheet s + L against sheets in random order (300 orders).
2. *Spectrum.* Each value above 2% (at most twelve) as a series of 0 and 1, a periodogram (`numpy.fft`) by pieces of a sheet up to 512 words, a mean over values and pieces, against shuffled text. The score of P is the power at 1/P, 2/P and 3/P. Only for the series of words; the series of lines and letters are too short for it.
3. *Circle.* Like the test T6 in `docs/archiv/hypotezy_agenti/mechanismus.md`, only on neighbouring words: the eight most frequent values of a piece, all 5,040 circular orders, choose the one in which neighbouring words most often go one or two places further, on every second sheet, and measure on the others. It is for a wheel that does not move by a fixed step but by content.

**A finding** is when the highest score over P from 2 to 40 stands at the correct P and is at least 5. The threshold is above everything that the checks without a wheel gave (section below). It is the same construction as for the grille (`scripts/archive/analysis/grille_test.py`), only instead of the tie of neighbours agreement is counted and P is small.

**A planted wheel.** Into the text of a hand (or into a comparison text written by the cipher "syllables, two discs" from `scripts/archive/cipher_family.py`, lines of 10 words, sheets of 300 words) a wheel is inserted: the back piece of a word is shifted by as many places on the disc of the seventeen most frequent back pieces as the wheel shows; the wheel has P positions and turns by a step after each word, after each line, after each sheet, or after a line beginning with the most frequent letter of the hand. A weaker wheel acts only on part of the words (a half, a quarter, a tenth); the others stay as they are. Six comparison texts and three hands, each twice with a different starting position of the wheel.

## Checks without a wheel

The highest score over P from 2 to 40 in series where there is no wheel (output `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`, at the top):

| series | text shuffled inside a sheet (hands and cipher) | comparison texts written by cipher, as they are |
|---|---|---|
| words, folding | at most 3.7 (27 series) | at most 3.3 (18 series) |
| words, spectrum | at most 4.5 | at most 3.3 |
| first words of lines | at most 3.6 | at most 2.9 |
| sheets | at most 3.1 | at most 3.3 |
| lines with the same letter (hands only) | at most 3.8 (42 series) | |

The threshold 5 is above all of them. The cipher "syllables, two discs" has the disc turned once per sheet and the word linkage from the source text; neither produces a period.

## Power of the test: does it find a planted wheel?

A wheel planted into the back piece. The numbers: in what percentage of planted texts the highest score is at the correct P and at least 5. Nine texts (hands 1, 2, 3 and six comparison texts written by cipher), each twice; in brackets only hands. The share of words is on how many words the wheel acts.

**A step after every word** (series of words):

| P | folding: all words | half | quarter | tenth | spectrum: all | half | quarter | tenth |
|---|---|---|---|---|---|---|---|---|
| 4 | 100% (100%) | 100% (100%) | 50% (33%) | 0% | 100% | 100% | 61% (50%) | 0% |
| 6 | 100% (100%) | 100% (100%) | 50% (33%) | 0% | 100% | 100% | 67% (50%) | 0% |
| 12 | 100% (100%) | 100% (100%) | 17% (0%) | 0% | 89% (100%) | 83% (100%) | 11% (33%) | 0% |
| 17 | 100% (100%) | 100% (100%) | 0% | 0% | 100% | 100% | 6% (17%) | 0% |

**A step after a line** (series of first words of lines, folding):

| P | all lines | half | quarter |
|---|---|---|---|
| 4 | 78% (100%) | 6% (17%) | 0% |
| 6 | 67% (100%) | 6% (17%) | 0% |
| 12 | 67% (100%) | 0% | 0% |
| 17 | 61% (100%) | 0% | 0% |

In the comparison texts a sheet has only 30 lines, which is why the wheel per line comes out worse there than in the hands (a sheet of the hands has on average 38, 79 and 94 lines).

**A step per sheet** (series of sheets, folding): with the wheel on all words 11 to 22% (hands 33 to 67%), with a half 11% (33%). The manuscript has for the hands 28, 11 and 8 sheets; for hands 2 and 3 only P up to 8 and up to 5 can be tried, P = 12 and 17 not at all.

**A step only on a line that begins with the most frequent letter of the hand** (hands, letter `o` or `q`, 70 to 210 lines): with the wheel on all lines 0 to 33%, otherwise nothing. The series is too short for it.

**Two wheels at once** (step per word; front piece with P1, back with P2; both must come out correctly and at least 5):

| P1, P2 | all words | half | quarter |
|---|---|---|---|
| 4, 17 | both 100% | both 100% | both 6% |
| 6, 12 | both 100% | both 94% | 0% |
| 17, 6 | both 100% | both 56% (front 56%, back 100%) | 0% |

Two wheels in different parts of a word do not disturb each other: each is found in its part with its P.

**The weakest wheel that the test sees:** a wheel stepped per word that shifts the back (or front) piece for at least half of the words is always found; for a quarter of the words half the time (P = 4 and 6) or almost never (P = 12 and 17); for a tenth never. A wheel per line is found in the hands when it shifts the first word of each line; with half of the lines no more.

## The manuscript

The best P from 2 to 40 and its score (threshold 5). Words: folding, after the slash the spectrum. "Letter": the highest score over lines beginning with `y`, `d`, `s`, `o`, `q` (the series `ch` and `sh` have 18 to 71 lines and are not enough for a score, likewise `s` for hand 1).

| hand | series | front piece | count of `e` | back piece |
|---|---|---|---|---|
| 1 | words (8,152) | P 32: 2.2 / P 14: 1.4 | P 26: 2.0 / P 12: 3.0 | P 11: 2.1 / P 28: 1.1 |
| 1 | first words of lines (1,064) | P 32: 1.6 | P 34: 2.1 | P 6: 3.7 |
| 1 | sheets (28) | P 14: 0.9 | P 14: 0.1 | P 24: 0.9 |
| 1 | letter (4 series) | | | at most 2.8 (`d`, back piece, P 7) |
| 2 | words (8,086) | P 30: 2.0 / P 7: 1.2 | P 28: 2.1 / P 40: 0.8 | P 36: 1.8 / P 21: 3.0 |
| 2 | first words of lines (872) | P 16: 2.8 | P 32: 2.1 | P 15: 4.1 |
| 2 | sheets (11) | P 2: −0.1 | P 8: 1.4 | P 8: 0.6 |
| 2 | letter (5 series) | | | at most 4.1 (`o`, back piece, P 4; 72 lines) |
| 3 | words (8,096) | P 34: 2.3 / P 31: 3.4 | P 34: 2.2 / P 24: 2.9 | P 7: 2.0 / P 19: 3.2 |
| 3 | first words of lines (749) | P 26: 1.8 | P 38: 2.6 | P 18: 3.4 |
| 3 | sheets (8) | P 5: 0.4 | P 4: 0.7 | P 5: 1.0 |
| 3 | letter (5 series) | | | at most 2.4 (`d`, back piece, P 5) |

Nothing passes the threshold and the best P jumps without order (32, 26, 11, 30, 28, 36, 34, 7 for words). The same values are given by shuffled text (at most 3.7 by folding and 4.5 by the spectrum). The two highest numbers, 4.1 for the first words of lines of hand 2 and 4.1 for 72 lines in `o`, stand at different P (15 and 4) and are at the same height as the highest checks.

**Circle (a wheel moved by content).** The eight most frequent values of a piece, the circular order found on every second sheet, measured on the others; the measure is the share of transitions between neighbouring words by one or two places along the circle above what the frequencies give.

| | manuscript | shuffled inside a sheet | preferences of pairs without a circle, the same tie | planted step for 25% / 10% / 5% of words |
|---|---|---|---|---|
| hand 1, front piece | +0.055 | +0.011 ± 0.013 | +0.071 ± 0.021 (15 of 20 at least as the manuscript) | +0.196 / +0.084 / +0.073 |
| hand 1, back piece | +0.003 | +0.008 ± 0.008 | +0.060 ± 0.018 (20 of 20) | +0.198 / +0.085 / +0.030 |
| hand 2, front piece | +0.084 | +0.008 ± 0.010 | +0.080 ± 0.028 (10 of 20) | +0.218 / +0.103 / +0.090 |
| hand 2, back piece | +0.044 | +0.007 ± 0.008 | +0.049 ± 0.018 (11 of 20) | +0.189 / +0.077 / +0.047 |
| hand 3, front piece | +0.067 | +0.000 ± 0.012 | +0.089 ± 0.022 (14 of 20) | +0.204 / +0.106 / +0.071 |
| hand 3, back piece | +0.057 | +0.007 ± 0.007 | +0.075 ± 0.018 (17 of 20) | +0.201 / +0.077 / +0.074 |

The manuscript is above shuffled text, but exactly where the random preferences of pairs of neighbouring words get it without any circle (the tie of neighbours 0.04 to 0.15 bits, the front piece carries the [seam](../../PROPERTIES.md#seam-between-words)). It is the same result as the test T6 for line beginnings: the circle was not confirmed, the preference of pairs is enough. A wheel that would move by a step at least a quarter of the words would give +0.19 to +0.22, above all the preferences (at most +0.13); that is excluded.

## Graphs

![Folding: a planted wheel of 17 positions on half of the words, hand 2 and shuffled text](../../images/stroje/periody_01_skladani.svg)

At the top left the shifts 17, 34, 51 and further multiples light up, at the right P = 17 (13.6) and a weaker P = 34 jump out. For hand 2 as written, and for shuffled text, it is noise around zero.

![Spectrum: the same as a periodogram](../../images/stroje/periody_02_spektrum.svg)

A planted wheel makes lines at 1/17, 2/17, 3/17, 4/17; the manuscript and shuffled text are flat.

## What follows and the limits

- **A wheel stepped per word** with 4 to 17 positions that would drive the front or back piece for at least half of the words is not in the manuscript. The same for two such wheels at once. A weaker wheel (a quarter of the words and fewer) the test cannot exclude.
- **A wheel stepped per line** that would drive the first word of each line is not in the manuscript (in the hands it is always found). A wheel that drives only part of the lines the test does not exclude.
- **A wheel stepped per sheet** the test does not decide: there are 28, 11 and 8 sheets. Against turning the disc by sheets speak other measurements: the order of preference of endings between sheets holds (group (d) and test T1 in `docs/archiv/hypotezy_agenti/mechanismus.md`).
- **A wheel stepped only on lines with one letter** the test will not see: the series are 70 to 210 lines and even a planted full wheel is found only in 0 to 33%.
- **A wheel moved by content** (circle) was not confirmed: the step along the circle is the same as for preferences of pairs without a circle.
- Limits: P only from 2 to 40 (a wheel with more positions would show up as slow oscillation and the test does not look for it); words that do not fall into the word pattern are left out (about a quarter); the order of sheets is the order in the transcription, not necessarily the order of writing; the planted wheel shifts a piece along the disc of the seventeen most frequent values by as many places as the wheel shows, other kinds of wheel (random order on the disc, a wheel with a change of disc) were not tried.
