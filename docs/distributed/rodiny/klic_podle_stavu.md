# Key by state

## Idea

A word of the manuscript carries a state (the class of the word, the place in the line, the seam from the preceding word). If every state had its own simple key, glyph → letter, it could be deciphered state by state like a "sudoku": a different substitution in every cell, language altogether. The wheel is not needed for that; the state could be exactly what the wheel sets.

## How

- Text: 250 lines of hands 2 and 3. The cracker searches by annealing for a key separately for every state and measures bits per letter by the trigrams of the language; a complex key is paid for.
- States: word class × half or quarter of the line × preceding sign (64 or 144 states); place in the word (248 tables); state = page (12 whole pages); a different key in every state. A glyph gives 0 to 3 letters (cracker `lamac.py`), in the first version exactly one letter with the bench read as `e e` (`state_sudoku_fast.py`).
- Separately: word = letter (7,000 kinds of words, each one letter).
- **Nulls**: first states shuffled freely; then a null that shuffles states only inside the word class (or class × part of the word). The second is the right one: it holds what a state already reveals about a word by its content.

## Check

A text of the language enciphered by a key by states (a base key and 40 % of cells different); the cracker has to find it blind.

- Sudoku by states: passed on bits in 7 of 7 (gain +0.26 to +1.50); how many cells of the key returned was not measured.
- Key by states: gain +0.21 to +0.33, letters correct 20 to 49 % (64 states), 18 to 28 % (144), page 35 to 59 %, place in the word 17 to 18 %.
- Homophones (`--cap 6`) do not return the check (8 to 23 % of letters), those are without a verdict.
- Word = letter: Old French 79 % of letters, Latin 1 % of letters with the bits fine.

## What came out

| variant | above the free null | above the null holding the class |
|---|---|---|
| 64 states (ofr / latin / mhg) | +0.14 / +0.16 / +0.19 | −0.03 / +0.03 / +0.07 |
| 144 states | +0.20 / +0.14 / +0.19 | +0.06 / +0.06 / +0.05 |
| state = page (12 pages) | +0.05 / +0.02 / +0.02 | |
| place in the word (ofr / latin / oldczech) | | −0.02 / +0.03 / +0.02 (null class × part of the word) |
| a different key in every state (ofr / mhg) | +0.16 / +0.19 | +0.01 / +0.01 |
| word = letter (latin / ofr), null shuffled words | +0.05 / +0.03 | |

The range of the nulls up to 0.08. Sudoku by states with the bench `e e` gave +0.06 to +0.13 bits above random states in five languages, with the place in the word Latin +0.15 and Old French +0.24; the dictionary 0.22 to 0.52 collected junk from short words (`sssiii`, `iiii`). The earlier +0.33 for the place in the word was an error of the null (it shuffled the table of the beginning with the ending).

Verdict: **weak, being recomputed**: benches and `ee` as signs, without swapping two letters ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) l. 19). The gain above the free null disappears as soon as the null shuffles states only inside the word class: the table by states won only by adapting the letters to the signs frequent in its state.

## What follows for the machine

The state of a word (class, part of the line, preceding sign, place in the word, page) is not a switch between simple substitutions glyph → letter. A word as a whole is not a letter either. The content is either in a larger unit, or the state changes it otherwise than by swapping a table.

## Limits

- 250 lines; an exact key from three to eight occurrences per cell is not possible, so the check returns only part of the letters.
- Sudoku by states: the null from one shuffle, the bench read `e e` is an alternative, not the main reading.
- Homophones without a verdict (check failed).

## Files and codes

- Scripts: `scripts/archive/state_sudoku_fast.py`, `scripts/archive/lamac.py`, `scripts/archive/lamac_slovo.py`.
- Dumps: `data/state_sudoku_fast_ee_*_run.txt`, `data/pool/lamac_states*_run.txt`, `data/pool/lamac_position_*_nullclasspart_*_run.txt`, `data/pool/lamac_slovo_*_run.txt`, `data/pool/lamac_page_*_run.txt`.
- FAKTA: I113, I115, I117 in the [measurement tables](../../FACTS.md).
- Write-ups: [sudoku by states](../../archiv/EXPERIMENTY_do_2026-10-29.md#sudoku-po-stavech-volny-klic-glyf-pismeno-pro-kazdy-stav-lavice-ctena-e-e), [key by states against a null holding the class](../../archiv/EXPERIMENTY_do_2026-10-29.md#lamac-znak-0-az-3-pismena-klic-po-stavech-proti-nule-drzici-tridu-slova), [place in the word, page, word = letter](../../archiv/EXPERIMENTY_do_2026-10-29.md#misto-ve-slove-volny-klic-po-stavech-stranka-a-slovo-pismeno-proti-spravnym-nulam), table on the [page of the cracker](../../archiv/remotefox_bruteforcer_2026-10-18.md#co-vyslo-i115).

State: **done** (13 Oct).
