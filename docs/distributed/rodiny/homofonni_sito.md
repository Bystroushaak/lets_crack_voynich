# Homophonic sieve

## Idea

The [sieve of programs](sito.md) always enciphers every letter by the same item of the wheel. On the starting circle, however, the texts repeat (`l` stands 5×, `r`, `s`, `y` 3×), so the scribe could have had several items for one letter and alternated them. If that were the cipher, French enciphered with homophones has to resemble the manuscript more than without them. Choosing by the previous letter or by the place in the word is at the same time the smallest cipher with state: the wheel stands still, but what is written depends on what came before. The question was put by RemoteFox on 16 Oct.

## How

- A letter may have 2 (H2) or 3 (H3) items of the starting circle, chosen from the repeated texts of the circle.
- The item is chosen in three ways: round-robin (`cycle`), by the previous letter (`prev`), by the place in the word (`pos`).
- Programs: 29,298 programs of the first list of the sieve that came out above the null; cut 2/3, Old French. That is 6 variants × 29,298 programs.
- The measure, gate and null as in the sieve: 36 measures of the manuscript and the share of words of the book, the null is the same program on a wheel with shuffled ring texts.
- Rule in advance: a variant wins if the best gain of measures or of words of the book exceeds the sieve without homophones on the same programs and cut.

## Check

A planted cipher with homophones gives 28 to 31 of 36 measures (without homophones 23 in the same run). It is measured, however, against its own reference (thirds of the planted text), not against the manuscript: the check says that the sieve recognizes a homophonic cipher, not that it could fall within the range of the manuscript. The check on an unseen text (I127) passed for the sieve as a whole, not separately for homophones.

## What came out

| variant | above the null | best gain of measures | words of the book above the null |
|---|---|---|---|
| H2 `cycle` | 6,896 of 19,968 | +8 (9 of 36 against 1) | +16.8 b. (18.6 % against 1.8 %) |
| H2 `prev` | 5,900 of 19,187 | +7 (9 of 36 against 2) | +17.1 b. (20.2 % against 3.1 %) |
| H2 `pos` | 5,690 of 18,612 | +8 (10 of 36 against 2) | +16.4 b. (22.4 % against 5.9 %) |
| H3 `cycle` | 6,614 of 20,262 | +7 (7 of 36 against 0) | +17.8 b. (20.0 % against 2.2 %) |
| H3 `prev` | 6,005 of 19,586 | +7 (10 of 36 against 3) | +17.8 b. (20.0 % against 2.2 %) |
| H3 `pos` | 5,782 of 18,790 | +7 (11 of 36 against 4) | +21.6 b. (25.4 % against 3.8 %) |
| without homophones, v1, cut 2/3 | 9,499 of 31,853 | +8 (10 of 36 against 2) | +26.1 b. (28.2 % against 2.1 %) |

No variant beats the sieve without homophones: measures +7 to +8 against +8, words of the book 4.5 to 9.7 points lower. State (`prev`, `pos`) does not give more than plain alternation (`cycle`).

Verdict: **no** for the family "letter = one of 2 to 3 items, the wheel turned only to the page and line".

## What follows for the machine

Homophones on the starting circle, or the smallest state (choice by the previous letter or the place in the word), do not make a text of the shape of the manuscript out of French. So what the manuscript's shape lacks is not due to the wheel having only one item for a letter; the next step is a wheel that turns while writing ([sieve with state](sito_stavove.md)).

## Limits

- Only cut 2/3, only Old French, only programs of the first list above the null.
- Homophones only for letters whose text repeats on the starting circle.
- For 5,773 to 6,324 programs per variant the gate of their own null does not pass; those are without a verdict.
- 36 measures measure the shape of the text, not the mechanism (I128).

## Files and codes

- Script: `scripts/archive/lamac_sito.py` (`--homophones`, `--choose`, `--tag`), program list `data/wheel_programs_list_v1_nad_nulou.jsonl`.
- Dumps: `data/pool/lamac_sito_*of30_ofr_c23_h*_run.txt`.
- FAKTA: I124 in the [measurement tables](../../FACTS.md).
- Write-up: [homophonic sieve](../../archiv/EXPERIMENTY_do_2026-10-29.md#homofonni-sito-i124).

State: **done** (16 Oct).
