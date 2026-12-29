# Word core as a letter or syllable

## Idea

A word of the manuscript has a frame (beginning and ending) and a core (the gallows and the run of `e` between them). The frame is largely key, the content is in the core. Then the sequence of cores should be language: one core = one letter, or one core = a syllable of 1 to 3 letters. The wheel is not needed for that.

## How

- From every word of hands 2 and 3 the core is taken (`word_parts`, free forms merged).
- The cracker searches for a key core → 0 to 1 letters, or core → 0 to 3 letters; one letter may have several cores. The measure is bits per letter by the trigrams of the language, a complex key is paid for.
- **Null**: the cores shuffled across the whole text (the same frequencies, no order), three nulls.
- Ten languages × letter and syllable = 20 runs.

## Check

A text of the language written one letter (syllable) per word, the cores assigned by frequencies; the cracker has to give at least 0.10 above the null and return the cores to the letters. It passed in 15 of 20 runs (gain +0.20 to +0.69). In five (letter: Middle French, Castilian; syllable: Castilian, Middle English, Early New High German) the check gave a gain, but the key did not return to the letters; those runs are weak.

## What came out

The manuscript gives −0.01 to +0.05 bits above the null, within the range of the nulls (0.002 to 0.018) or just above it, below the threshold 0.10. The deciphered text has 3 to 16 % of words in the dictionary of the language.

Verdict: **weak, being recomputed**: the core from `lines.GLYPHS` and `word_parts` over EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) l. 20). In the wheel alphabet with a null that holds the frames, [the frame is state](ram_stav.md) tries the same: `cap1` no.

## What follows for the machine

The core by itself is neither a letter nor a syllable with a fixed key. The content is probably in the core as a whole together with what the frame or the line sets, or in another unit.

## Limits

- The null holds only the frequencies of the cores, not the page or the seam.
- The key is one for the whole text; a core whose meaning changes with the state (the page, the frame) did not pass this test.

## Files and codes

- Script: `scripts/archive/lamac_jadro.py`.
- Dumps: `data/lamac_jadro_<jednotka>_<jazyk>_run.txt`.
- FAKTA: I121 in the [measurement tables](../../FACTS.md).
- Write-up with a table of all 20 runs: [word core](../../archiv/EXPERIMENTY_do_2026-10-29.md#jadro-slova-jako-pismeno-nebo-slabika-i121).

State: **done** (14 and 15 Oct).
