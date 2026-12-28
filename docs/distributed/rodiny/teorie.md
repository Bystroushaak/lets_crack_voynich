# Machine by the theory

## The idea

The [theory page](../../../remotefox/remotefox_teorie.md#latin-script-on-the-row-the-encryption-procedure) describes a concrete machine: Latin lies on a row of seventeen places (the plaintext side), a letter is converted through the wheel into the script of the book on ring 1, or on rings 1 and 3, and the wheel is turned to the page, possibly also to the line. If this is it, the manuscript must look like a language under the right key and turn.

## How

The cracker goes backwards: it takes the manuscript (6 pages), builds the machine by the theory and by annealing searches for the turn of the wheel and the key under which the text reads most like a language. The measure is bits per piece by the trigrams of the language: the fewer, the more it looks like a language.

- Variants: written ring 1 (`v1`) or 1 and 3 (`v13`), turn per page (`page`) or page and line (`pageline`).
- Languages: Old French and Latin, then eight more (Middle High German, Old Czech, Middle French, Early New High German, Middle English, Castilian, Occitan, medieval Italian).
- **Null**: the same search on a wheel with shuffled items. Verdict = the manuscript's gain over the null; "yes" would be only from 0.10 bits and above twice the spread of the nulls.
- Plus a comparison with a single fixed key without the wheel.

## Check

A text of a language enciphered by the same machine with a known key and turn; the cracker must find it blind. Passed in 18 of 20 runs: gain +0.16 to +0.67 above the null, turn 6 of 6 (per page) and 248 of 248 (per page and line), key back 13 to 17 of 17 letters. Failed for Middle English in both variants.

## What came out

The manuscript comes out only −0.02 to +0.04 bits above the shuffled wheel; the planted cipher meanwhile gives +0.16 to +0.67. The wheel moreover reads worse everywhere than a single fixed key without the wheel (3.23 to 3.54 against 3.03 to 3.40 bits).

- **No**: 17 runs.
- **Undecided**: Middle French with turn per page (+0.06 at a null spread of 0.03, 12 seeds): above the nulls, but under the 0.10 that the planted key gives.
- **Weak**: Middle English in both variants (check failed).

Verdict: **weak, being recomputed**: the manuscript read through `lamac.lines_of` and `lines.GLYPHS` over EVA (`ee` and benches as glyphs, family `a` cut; [audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) line 14).

## What follows for the machine

In this form (letter = item, turn only with the page and line) the wheel does not carry content. The cracker would find the cipher if it were one.

## Limits

- Only 6 pages, only the plaintext side of the row of seventeen (`o2`).
- The wheel does not turn within a line; walking the quadrants by sign or word is outside these runs.
- The older runs of 14 and 15 Oct went through a bug in the search (counting of discarded signs, a missing swap of two letters) and are withdrawn; only these after the fix hold.

## Files and codes

- Script: `scripts/archive/lamac_teorie.py`.
- Printouts: `data/pool/lamac_teorie_*_run.txt`.
- FAKTA: I123 in the [measurement tables](../../FACTS.md).
- Write-ups: [machine by the theory](../../archiv/EXPERIMENTY_do_2026-10-29.md#stroj-podle-teorie-s-proslou-kontrolou-i123), table by runs on the [cracker page](../bruteforcer.md#machine-by-the-theory-first-verdicts-with-a-passed-check).

Status: **done** (14 to 16 Oct; the runs after the cracker fix of 15 Oct hold).
