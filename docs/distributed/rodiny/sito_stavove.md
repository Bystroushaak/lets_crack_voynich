# Sieve with a state and fingerprints of the mechanism

## The idea

The sieve without a state showed that a wheel that stands still does not produce the text of the manuscript from French ([sieve](sito.md)). The next step: the wheel turns during writing. If it does, the enciphered French must get the shape of the manuscript and above all carry the traces that stand in the manuscript and that a machine with turning would leave behind.

## How

- 201 programs × **145 turning rules** (by sign, word, quadrant, item, glyph, length of piece, letter) × three units of plaintext per manuscript word: word, syllable, piece of 2 to 3 letters.
- Five transcriptions of word endings: none; three taken from the wheel (pairs of marks on rings 1 and 3, I90: "after this mark goes this beginning", and marks as a transcription of the word end in both directions); a free table as an upper bound.
- **Null**: the same program, rule and transcription on a wheel with shuffled rings.
- Measured in two ways: **36 measures** as in the sieve without a state, and **fingerprints of the mechanism**.

**Fingerprints of the mechanism** are numbers that the encryption aid leaves in the text, whatever language is under it. The manuscript (form B, eight groups of pages):

- **seam**: the last sign of a word tells 0.347 bits about the first sign of the next;
- **`q` after `-y`**: 0.261 more often than after another ending;
- **gallows after `-y` and `-n`** against `-l`: +0.156;
- **drift along the line**: the class `a` grows towards the end of the line by 0.057, `t` against `k` by 0.071;
- **colour of the paragraph**: the paragraph holds the share of the class `a` (0.195) and the count of `e` (0.181);
- **seam across the end of the line**: 0.008, that is none.

The distance of the cipher from the manuscript is counted in units of the manuscript's spread between groups of pages.

## Check

- **With the 36 measures it failed**: the planted cipher `k2 below whole` with the turning `char+17` gives 27 of 36 and its null on a shuffled wheel also 27 of 36; the planted program is first of 117, but the planted turning rule 126th of 145. The 36 measures find the program, they do not see the turning.
- **With fingerprints, fixed line start** (every line starts in the same position of the wheel): the planted rule `word+2` (two clicks after every word) is **first of 43**, 0.57 ahead of the second, 3.38 against its null 4.98 and against the same program without turning 6.41. **Passed.**
- **With fingerprints, start by paragraph** (random position at the start of the paragraph): the planted `char+17` 54th of 145, gain over the null +0.01. **Failed.**
- The planted cipher without turning cannot be told apart from the rules that leave no fingerprint (6th of 42, `char+45` closer by 0.20).

## What came out

What produces the fingerprints is shown by the planted ciphers:

- **Turning alone** (without a fixed line start) leaves nothing the fingerprints could see.
- **A step per word with a reset at the start of the line** produces the drift along the line: the planted `word+2` has a drift of the class `a` +0.240 and of `t` +0.169 (manuscript +0.057 and +0.071); the same program without turning −0.018 and −0.023.
- **The seam** is hardly produced by the wheel without a transcription of endings: the planted cipher without turning 0.007 bits, with `word+2` 0.078, manuscript 0.347.

Against the manuscript with the 36 measures: the planted cipher in all 30 combinations (without a state and with a state × word, syllable, piece × five transcriptions) 1 to 6 of 36; a trial sample of 15 configurations best 10 of 36 at a null of 5 (`quarter/word`, transcription from the wheel reversed).

**Against the manuscript with fingerprints, fixed line start**, the whole run: 29,145 configurations in eight pieces, 14,639 with a measure (the others degenerate). Yardstick: a piece of the manuscript (a group of pages) has a distance from the rest with a median of 1.25 and at most 2.00; the planted cipher `word+2` is 3.38 from itself (null 4.98, without turning 6.41, first of 145 rules).

- The nearest configuration with a state without a free table: 3.79 (null 4.78, without turning 7.06; `k1 opposite below proj_above + prev prev whole`, turning `quarter/word`, transcription from the wheel reversed). None gets into the range of the manuscript.
- The free table of endings gives the nearest 2.19, but it is fitted to the seam of the even pages and the reference contains those pages, so it is not a result on held-out text.
- Turning does not help: closer than its own null are 56% of the configurations with a state, the wheel without a state has 56 to 70%; closer than the same program without turning 44 to 46%; the median of the gain over the wheel without a state is positive in 20 to 26 of 54 programs (sign test from −1.9 to −0.3).

Verdict: **weak**. With fingerprints and a fixed start the manuscript does not separate from the nulls and turning does not bring it closer more than a wheel without a state; but the check passed only with a fixed start, the start by paragraph is not seen by the fingerprints.

## What follows for the machine

The drift along the line that the manuscript has can be produced by a wheel that moves along the words and returns to the initial position at the start of each line. The seam must be added by something other than turning alone, most likely a transcription of endings. The search is to be narrowed down to these two properties.

## Limits

- The check with fingerprints passed only with a fixed line start; with a start by paragraph the fingerprints do not see the turning.
- That the transcription of endings from the wheel produces the seam and that both the drift and the seam arise also on a shuffled wheel came out during tuning; a printout with the numbers is not yet in the repo.
- The whole run with fingerprints has no write-up in `EXPERIMENTY.md` and no FAKTA line yet; the numbers are from the printout `data/results/2026-10-16_fingerprints_report/fingerprints_report_run.txt`.
- Only Old French, only cut 2/3, unit word for the fingerprints.

## Files and codes

- Scripts: `scripts/archive/sito_stateful.py` (`--measure fingerprints`, `--fixed-start`), `scripts/archive/fingerprints.py`, `scripts/archive/fingerprints_report.py` (the total of the whole run).
- Printouts: `data/results/2026-10-16_sito_stateful/sito_stateful_run.txt` (36 measures), `data/results/2026-10-16_sito_stateful/2026-10-16_fingerprints/fingerprints_run.txt` (fingerprints of the manuscript, check, trial piece), `data/results/2026-10-16_fingerprints_report/fingerprints_report_run.txt` (the whole run with a fixed start).
- FAKTA: I128 in the [measurement tables](../../FACTS.md); the fingerprints stand on lines D1, D2, D18, E1, I95, I96, I101, I112.
- Write-up: [sieve with a state](../../archiv/EXPERIMENTY_do_2026-10-29.md#sito-se-stavem-i128).

Status: **done** for the 36 measures and for fingerprints with a fixed start (16 Oct); the measure from fingerprints as a judge without a fixed start is being built.
