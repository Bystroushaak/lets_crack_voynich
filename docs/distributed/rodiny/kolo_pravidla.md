# Wheel as rewriting rules

## Idea

The wheel need not be a cipher machine that turns; it can be a table. The pairs that stand next to each other on the wheel would be rules "write this in place of that": a pair of marks `o d` on rings 1 and 3 means `o` → `d`, and an item of ring 3 is the same thing as the places of the row of seventeen that stand above it (RemoteFox 13 Oct over the first quadrant: `ol` = `daiin`, `dr` = `otey`, `vx` = `ofchey`, `km` = `shes`). If the text knows the rules, after the rewriting it must look more like words of the book or like language than after rewriting with a shuffled table.

## How

Two variants.

- **Pairs of marks (I114).** A pair is a rule of one glyph for another, applied in the beginning and core of a word, in both directions, alone and with further pairs up to ±6 cells on the same ring. Measure: of the rewritten words, the share of those that stand in the book. Null: 200 random pairs of the 15 most frequent glyphs. 24 tests.
- **Table by angle (I116).** Every item of ring 3 (and 1, 4) against the places of the row whose center lies in its arc. Eight hypotheses: ring 3, 1, 4, 3 and 1 together, 3, 1 and 4 together, alternating odd and even word, by word class, by quarter of the line. Rewriting in both directions: a word of the book equal to an item → marks of the row above it (A), or a run of marks of the row inside a word → item (B). Measure: bits of the text under one free key (cracker, 250 lines of hands 2 and 3, 150,000 moves), lower is closer to language. Null: the same table with the items shuffled among the arcs, two shufflings.

## Check

A planted text that would know the rules, neither variant has; the only support is the null (random pairs, shuffled table). The verdict is therefore "no" only in the sense "nothing above the null".

## What came out

- **Pairs of marks: no.** Best `d` → `o` 0.50 (20th of 200 random pairs), `s` → `y` 0.55 (12th), `m` → `l` 0.61 (6th, only 105 words); with 24 tests two are below 5 % expected. The other pairs 0.01 to 0.28, in the middle of the nulls (mean 0.19, median 0.10). Windows of ±6 cells add nothing (−0.41 to +0.23, no order).
- **Table by angle: no.** The direction word → marks −0.05 to +0.04 bits against the shuffled table, the direction run of marks → item −0.07 to +0.09; both within the range of the shuffled tables. 3 to 10 % of words hit (A), 150 to 330 runs (B).

Verdict: **weak, being recomputed**: cracker before the fix of 15 Oct, without a planted check, reading over EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) l. 16, 36).

## What follows for the machine

The pairs on the wheel are not literal rewriting rules, neither as a swap of a glyph nor as word ↔ marks of the row. What remains is that a group of marks on rings 1 and 3 with the word after it is an example of the seam rule (12 of 14 groups, I90): the pairs work as "after this mark goes this beginning", not as "this in place of that". The pairs therefore return as a substitution table behind the wheel in tier 4 of the [skeleton](kostra.md).

## Limits

- Pairs: only a swap of one glyph in the beginning and core; a word of the book as a yardstick says what the text knows, not what is readable; ring 4 and the center untried.
- Table by angle: rules only as a literal rewriting, without turning the wheel; at most a tenth of words hit.

## Files and codes

- Scripts: `scripts/archive/analysis/wheel_pair_rules.py`, `scripts/archive/analysis/wheel_table_rules.py`.
- Dumps: `data/results/2026-10-13_wheel_pair_rules/wheel_pair_rules_run.txt`, `data/wheel_table_rules_*_run.txt`.
- FAKTA: I114, I116 in the [measurement tables](../../FACTS.md).
- Write-ups: [pairs of marks](../../../remotefox/remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-of-the-wheel-primitive-rewrite-rules), [table by angle](../../archiv/EXPERIMENTY_do_2026-10-29.md#kolo-jako-tabulka-pravidel-po-uhlu-osm-hypotez).

State: **done** (13 Oct).
