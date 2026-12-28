# Set the wheel by a sign and read

## Idea

In several places the manuscript gives a pair "a sign and the word next to it": the sign before a line on f49v and f76r and the first word of the line, the column sign of f66r and the word next to it, the last mark of a group on rings 1 and 3 of the wheel and the word after it, the extra letter at the start of a line and the word under it. If the sign said how to set the wheel, then a wheel set by sign A would show an item from which word B can be read. The brief from RemoteFox, 12 Oct: run a constraint solver on the setting of the wheel, which eliminates theories.

## How

A theory is one choice from every row:

- where sign A stands: the row of seventeen (ring 2), its copies 1 to 4, or ring 4;
- against what it turns: the pointer `v` of ring 4, `vo` of ring 3, the drawn start line (309°), or no turn;
- what turns: rings 3 and 4 together;
- where it is read: the fixed ring 1 under the pointer of the turned rings, or the turned ring 3 under a fixed mark;
- geometry: the nearest item, every item in a window, every item of the quadrant;
- the feature of the word that is compared: first glyph, last glyph, beginning, ending, first glyph of the core.

825 consistent theories in all. A theory scores a hit when the feature of word B is the same feature of the item read. **Null**: the words of the same source shuffled among the signs; z = the distance of the hits from the null. The theories are ranked by hits above the null on the folios and the wheel (where A is written out), the book stands beside.

## Check

Pairs made by one theory (a random sign of the row A, word = the item that the theory reads): the planted theory comes out in 60 of 60 cases, from +14. The space is degenerate: 76 theories have z ≥ 3 on the check. **Passed**, with that caveat.

## What came out

- Folios and wheel: the best theory z +3.2 to +3.8 (hits 3 of 19, 1 of 5, 4 of 25, 4 of 15), so with 825 theories chance.
- Book (extra letter, seam): up to z +12, but against a wheel with shuffled items only +1.3 to +3.0. The hits are made by the table of the extra letter (E14), not by the wheel.

Verdict: **weak, being recomputed**: words through `extra_letter.read` and `lines.GLYPHS` over EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) l. 18).

## What follows for the machine

A sign next to a word is not a setting of the wheel from which the word is read, on any of the folios or on the wheel. The signs before lines do not say anything about the whole line either (I99, I104).

## Limits

- Degenerate space (76 equivalent theories on the check); small sources (5 to 25 pairs).
- Only turning of rings 3 and 4 together, only reading of one item or window.

## Files and codes

- Scripts: `scripts/archive/wheel_pair_solver.py`, `scripts/archive/wheel_pair_solver_null.py`.
- Dumps: `data/results/2026-10-12_wheel_pair_solver/wheel_pair_solver_run.txt`, `data/results/2026-10-12_wheel_pair_solver_null/wheel_pair_solver_null_run.txt`.
- FAKTA: I100 in the [measurement tables](../../FACTS.md).
- Write-up: [setting the wheel by a sign](../../../remotefox/remotefox_analyza_kola_pokusy.md#does-some-setting-of-the-wheel-make-the-word-next-to-a-sign-by-that-sign).

State: **done** (12 Oct).
