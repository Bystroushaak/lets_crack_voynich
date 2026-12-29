# Row as an alphabet with turning

## Idea

The row of seventeen marks on the wheel (ring 2) could be an alphabet in order: place 1 = one letter, place 2 the next and so on. The wheel turns before a word and a turn by k steps shifts the letter read by k places in the alphabet. If we read the glyphs of the text through their place in the row and the right turn, language must come out. The brief from RemoteFox, 12 Oct: take the text and go through it with all the ways of turning the wheel, with language detectors at the end.

## How

Every hypothesis is a product of small choices; the text is the paragraph block of f66r (32 lines, 294 words), separately also hand 1.

- **Alphabet**: Latin of 23 letters or Italian of 21; which letter stands at place 1 (start) and whether it goes with the row or against it (direction).
- **Turn before a word**: none; by the place of the last glyph of the preceding word (seam); by the place of the word in the line (step after a word, again at the start of a line); by the quarter of the line; by the extra letter at the start of a line.
- **Unit**: all glyphs of the word, only those with a place in the row, only the ending, only the core.
- **Reading**: as written; bench as `e e`; gallows in a bench as gallows + `e e`; family `a` as one sign.

7,040 hypotheses in all. Measure: bits per letter by a language model, the best of eight languages, and the share of words in the dictionary. The **null** is the field itself: thousands of bad hypotheses give a distribution of scores and the true one must stick out of it (the distance from the median of the field in sd).

## Check

Old French (273 words) enciphered by one hypothesis of the field (Latin 23, start 5, along the row, turn by the seam). In the same field (5,280 hypotheses) the planted hypothesis is 4th and above it stand only the same hypotheses with another reading of benches, which give the same on this text; score 4.14 bits, +12.4 sd above the field. **Passed.**

## What came out

On f66r the best is 3.80 bits (+6.4 sd above the median of the field 5.41): the wheel stands still, only the ending is read, Italian alphabet from place 18 backward. All 15 best hypotheses are without turning and from endings; the output is a salad (`dert sese dsee sese`), that is a renaming of the endings `y` / `dy`. Hand 1: 3.76 bits. Language would have 3.0 to 3.3 bits.

Verdict: **weak, being recomputed**: reading `lines.GLYPHS` over EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) l. 17).

## What follows for the machine

The row of seventeen is not an alphabet in order that the wheel would shift before a word, neither by the seam, the place in the line, the quarter nor the extra letter. The wheel does not write a text in such a way that turning merely shifts the alphabet.

## Limits

- Only the block of f66r and the beginning of hand 1; only two alphabets and a turn before a word, not inside a word.
- Glyphs without a place in the row are discarded.

## Files and codes

- Script: `scripts/archive/wheel_brute.py`.
- Dumps: `data/results/2026-10-12_wheel_brute/wheel_brute_run.txt`, `data/results/2026-10-12_wheel_brute_ruka1/wheel_brute_ruka1_run.txt`.
- FAKTA: I109 in the [measurement tables](../../FACTS.md).
- Write-up: [row as an alphabet with turning](../../../remotefox/remotefox_analyza_kola_pokusy.md#does-the-row-as-an-alphabet-in-order-with-some-turning-read-folio-f66r).

State: **done** (12 Oct).
