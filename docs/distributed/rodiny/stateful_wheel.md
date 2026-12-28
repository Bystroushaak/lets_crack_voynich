# Stateful Wheel on f66r

## The idea

The wheel turns during writing: after every letter, word, quadrant or by what has just been written. A stateless wheel is already ruled out for the Latin inscription on f66r by reasoning alone ([study a](../../studie/f66r_a_latinsky_napis.md)): if `uen mue clef` enciphers `otcheo daiin chty` letter by item, the `e` at the end of `mue` must give the end of `daiin`, and that would have to stand in `otcheo` and `chty` too; it does not. A wheel with a state allows it. The page f66r is the best touchstone for this because it has Latin script and the script of the book side by side.

## How

Space: programs of ring 2 and ring 4 with paths of up to 5 steps (370,678 different tables) × 77 turning rules by letters or 145 by words × 68 starts of the wheel. Three tests:

- **Rosetta**: Latin `u en mue clef` → `otcheodaiin chty ykeeschem` / `ykeischem` (two readings of the last word). It looks for a configuration and key under which the Latin gives exactly this text.
- **Parallel Line**: 13 pairs of lines of the f66r block that differ by at most one word, as the same sequence of items from two starts of the wheel.
- **Page Key**: one program and key for the whole page, judged by a language model.

**Nulls**: three shuffled wheels, five random targets instead of the inscription, shuffled pairs of lines.

## Check

- Rosetta: the check found the planted configuration (`k2 below whole`, turning `char+17`, start 5) among 89 configurations that compose the inscription. **Passed.**
- Parallel Line: **passed.**
- Page Key: **failed.** The language judge does not find the planted key (5.95 bits per letter against 3.06 of the plaintext, 9 letters right of 120).

## What came out

- Rosetta, sample of every 2000th program: **0 hits** on the manuscript, on shuffled wheels and on random targets.
- Rosetta, full run over all programs (715 pieces of 715: ring 2 625, ring 4 90): **0 composing configurations** of the manuscript out of 3,881,740,016 tried joined and 7,309,770,160 by words (both targets together); shuffled wheels 0 of 11,645,220,048 / 21,929,310,480, random targets 0 of 9,704,350,040 / 18,274,425,400.
- Parallel Line, sample (44 pairs program × rule): 0 pairs on the manuscript, 0 on the null.
- Page Key: without a passed check, without a verdict.

Verdict: **Rosetta no** (check passed, full run 0 hits); Parallel Line only a sample, Page Key without a verdict.

## What follows for the machine

A wheel with a state in this family (one path along the wheel of up to 5 moves, one printout, key letter → one item, cut 2/3) does not encipher `u en mue clef` into the inscription at any turning rule and start. Together with the skeleton of the wheel (I130, I131), other families remain for the inscription: a substitution table from rings 1 and 3, homophones, two paths along the wheel, other cuts.

## Limits

- Rosetta only cut 2/3 and one reading of the Latin; the pieces of the full run do not carry the check (the check is the `plant` run); Parallel Line only a sample; two-branch programs (about 1.4·10¹¹) are not enumerated.
- Page Key has no judge that would pass the check.
- The inscription is read in two ways (`ykeeschem` / `ykeischem`); Rosetta tries only the reading `u en mue clef`. The other 299 readings of the Latin and the letter-by-letter reading are tried by the [skeleton of the wheel](kostra.md) (0 of 2,950,272 and 0 of 11,801,088 configurations).

## Files and codes

- Scripts: `scripts/archive/analysis/f66r_stateful_wheel.py`, `scripts/archive/lamac_f66r.py` (full run by pieces).
- Printouts: `data/f66r_stateful_wheel_run.txt` (checks and sample), `data/results/2026-10-17_f66r_rosetta_summary/f66r_rosetta_summary_run.txt` (total of the full run, `scripts/archive/f66r_rosetta_summary.py`), `data/pool/lamac_f66r_k*_c23_*_run.txt` (pieces of the full run, line `SUMMARY`).
- FAKTA: I129 in the [measurement tables](../../FACTS.md).
- Write-up: [Stateful Wheel on f66r](../../archiv/EXPERIMENTY_do_2026-10-29.md#stateful-wheel-na-f66r-i129); studies [a the inscription](../../studie/f66r_a_latinsky_napis.md), [b the same text twice](../../studie/f66r_b_stejny_text_dvakrat.md), [c turn per line](../../studie/f66r_c_rotace_per_radek.md).

Status: **done** (Rosetta 17 Oct, full run 715 pieces, 0 hits).
