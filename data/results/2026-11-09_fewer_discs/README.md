# Fewer turning discs: can the state of the wheel be read from the text? (9 Nov 2026)

```toml
name = "fewer_discs"
date = 2026-11-09
what = "Fewer turning discs (`12|3|4`, `1|23|4`, `1|2|34`): round 1 a lazy reader over the greedy decomposition and a gate of the recovery of moves; round 2 (19:52) the f66r column as the setting of the beak under three parts (strictly and \"the thread moves\") and the continuity of the line and breaks for the lazy reader on f66r and f58r"
question = "Can the state of the wheel be read from the text itself when fewer discs turn; and does the f66r column set the beak at the start of a line under three parts?"
measure = "Round 1: recovery of a planted move. Round 2: the holding of the setting from the column (the rank of the target of the column among the targets of the level, strictly and the variant (i)/(ii)); words without a move decomposed into repetition / a shared piece / others (γ); the contrast of a line and paragraph break against a space"
null = "The column shuffled among the lines (1,000 / 10,000 draws); words shuffled in a line, lines shuffled on the page, kinds of gaps permuted (200 / 2,000 draws); for (i) words dealt across the page"
control = "Round 2: the plant of the column under 12|3|4 passed at 12 of 13 combinations, power 1.0 (10 seeds); continuity on P-step power 1.0, but γ without power (0.1 / 0.0); a line break against a space power 0.7 (lazy) / 1.0 (row)"
script = "scripts/analysis/kolo/column_three_discs.py, scripts/analysis/kolo/lazy_continuity.py, module scripts/box/wheel/moves.py (round 1 four_discs.py lazy)"
commit = "c2121e8b"
verdict = "no"
result = "Under 12|3|4 the f66r column does not set the beak: for all pointers and measures no at power 1.0, the setting holds 1.4 to 1.9 words. The continuity of the line and the breaks on both f66r and f58r at the level of shuffled words (without a move 0.076 against 0.087). On a plant the state shows mainly as repetition and a shared piece (α, β), so γ does not see the state"
facts = []
data_in_git = true
filled = "by hand (controller, 9 Nov 2026, from the report of subagent (b); round 2 added by the subagent mene_disku2; write to FAKTA only after the loop)"
```

Task: `zadani_mene_disku_2026-11-09`, path (b) of his answer "I don't know. maybe both?" (9 Nov ~18:05, controller's chat), with the
addendum after Fable's review (18:24) and its refinement (the gate counted by uses of a disc). Script:
`scripts/analysis/kolo/four_discs.py lazy`; reader: `box.wheel.moves.lazy_read`; ties: `box.wheel.thread.greedy`
(`ties=lazy` every tie, `ties=row` A3: single letters only from the row, after the greedy key).

**Status: round 2 (Opus 19:52, Fable 19:55) is done: point 5 (the column of f66r under three discs) and the manuscript
(continuity of the line, breaks). Round 1 (points 1-3, the recovery gate failed) stands below it unchanged.**

# Round 2 (19:52): the column under three discs, and the manuscript

Text: his reading through `box.sources.page` (`remotefox/cteni/f66r.txt`, `f58r.txt`) on `main` with `lavice_znak` merged
(`19d19829`): a bench gallows (`cth`, `ckh`, `cph`) is one sign, no ring holds it, so a word with one is a crack ("a sign off
the wheel") and binds nothing. Profile `BENCH_BEFORE_9NOV` not used. Code: `c2121e8b` (+ the merge of `main`).

## Point 5: does the column of f66r set the beak under three discs?

`scripts/analysis/kolo/column_three_discs.py`, `box.wheel.moves.hold` / `hold_moving` under a grouping (`Pointer.discs_in`).
The pointers whose two discs differ: under `12|3|4` 2, 3 (beaks of r3, r4 at the row), 4 (thread on the row), 5, 6 (beaks of
r3, r4 at the marks of ring 1); pointer 1 drops (r1 and the row are one disc). Under `12|3|4` every pointer binds the stock
(r1 + row), so, fixed before the run (Fable 19:55), the variant "the thread moves" (point 7: the pair turns together, only the
mutual angle binds) is primary and the strict measure (the pair stands) runs under `lazy` only, beside it.

**Plants** (`plant_column_*_run.txt`, seed 909, 1 000 draws; gates fixed before the run, in the file head). Under `12|3|4`
12 of 13 combinations pass; `6:lazy:moving` fails because the strict measure does not fall on the thread plant (p 0.007).
Resolution is better than in (a): whole lines in P-free 0.27 to 0.65 (strict), 0.16 to 0.55 (variant), against 0.83 to 0.89
for the pointers at the row in (a). Power (`power_column_12_3_4_*_run.txt`, 10 seeds, 10 000 draws): 1.0 for all 12, median
p 0.0001. `1|23|4`: 13 of 18 pass, power 1.0 for all 13; `1|2|34`: 12 of 22 pass (every combination of pointer 1 fails on
resolution), power in `power_column_1_2_34_*_run.txt` (2 000 draws for the two secondary groupings, 10 seeds).

**The manuscript under `12|3|4`** (`f66r_column_12_3_4_run.txt`, 10 000 draws):

| pointer | measure | ties | score / null | p (left) | column holds / best | verdict |
|---|---|---|---|---|---|---|
| 2 beak r3 -> row | strict | lazy | 0.596 / 0.519 | 0.985 | 1.4 / 2.6 | no (power 1.0) |
| 2 beak r3 -> row | moving | lazy | 0.517 / 0.523 | 0.45 | 4.2 / 6.5 | no |
| 2 beak r3 -> row | moving | row | 0.505 / 0.508 | 0.48 | 5.1 / 7.6 | no |
| 3 beak r4 -> row | strict | lazy | 0.468 / 0.514 | 0.10 | 1.9 / 2.6 | no |
| 3 beak r4 -> row | moving | lazy | 0.521 / 0.527 | 0.42 | 4.0 / 6.9 | no |
| 3 beak r4 -> row | moving | row | 0.519 / 0.519 | 0.51 | 5.1 / 7.5 | no |
| 4 thread on row | strict | lazy | 0.522 / 0.500 | 0.72 | 1.4 / 4.3 | no |
| 5 beak r3 -> r1 | strict | lazy | 0.528 / 0.495 | 0.87 | 1.6 / 2.2 | no |
| 5 beak r3 -> r1 | moving | lazy | 0.509 / 0.502 | 0.58 | 3.3 / 5.2 | no |
| 5 beak r3 -> r1 | moving | row | 0.469 / 0.502 | 0.32 | 4.8 / 6.0 | no |
| 6 beak r4 -> r1 | strict | lazy | 0.494 / 0.492 | 0.67 | 1.9 / 2.4 | no |
| 6 beak r4 -> r1 | moving | lazy | 0.509 / 0.514 | 0.63 | 3.3 / 4.9 | no verdict (plant gate failed) |
| 6 beak r4 -> r1 | moving | row | 0.500 / 0.504 | 0.52 | 5.2 / 6.1 | no |

(i) of the variant, without the column: the words that take both discs (0.24 to 0.31 of the words) do not share one mutual
angle along a line more than words dealt across the page (p 0.34 to 0.99). So (ii) is not interpreted beyond the table. The
shuffle inside the line has no power for (i) by construction (a common intersection does not depend on the order); only the
dealt null tests it. Pointers 2 and 5 (and 3 and 6) bind the same two discs under `12|3|4`, so their (i) is the same number.

**The manuscript under `1|23|4` and `1|2|34`** (`f66r_column_1_23_4_run.txt`, `f66r_column_1_2_34_run.txt`): every
combination with a passed gate is "no" at power 1.0 (13 under `1|23|4`, 12 under `1|2|34`); the smallest p are 0.057
(`1|23|4`, beak of r4 at the row, strict, lazy) and 0.077 (`1|2|34`, the same); (i) is above the dealt null nowhere (p 0.54
to 0.99 and 0.69 to 0.99). The combinations whose gate failed (pointer 1 under `1|2|34`, the variant under `row` mostly:
the strict measure did not fall on the thread plant) are printed without a verdict.

**Where it breaks, in words** (line by line in `f66r_column_12_3_4_run.txt`; positions as letters of the row):
- The strict setting of the column breaks by the second or third word on nearly every line: line 1 (sign `y`), beak of r4 at
  the row on `y` holds `pdaiin` and breaks at `oteedy` = `otee` (r4 `oteeody`, left) + `dy` (r1 `dshdy`, right): r1+r2 would
  have to turn 1.8 places.
- Line 5 (I290, sign `y`): under the beak of r4 at the row only `s` and `170` of quarter 4 hold the whole line (the variant;
  4 words strict), `171` holds one word, the column's `y` breaks on the first word `qokeeody` = `qok` (r1 `qokar`, left) +
  `eeody` (r4 `oteeody`, right), the beak 19 places off. Fable's prediction (s to 171, beside `y`) holds: the setting of I290
  is two to three places before the column's `y`, not on it. The beak of r3 does not tell targets apart on line 5 (every target
  holds 6 of 8 words strict, all 8 in the variant): r3 is hardly used in the line.
- Line 14 (sign `y`): the variant holds the whole line only on `171`, a place before `y`; the column holds 7 of 9.
- Over all lines no constant offset between the sign and the best target (offsets -8 to +8 places); the best target of the
  beak of r4 at the row is among `s` / `170` / `171` on 10 of 32 lines (lazy) whatever the sign: a property of the frequent pairs of an r1
  piece and an r4 piece (`qok` + `eeody`), not a setting.

## The manuscript: continuity of the line and its breaks (round 2, point 2)

`scripts/analysis/kolo/lazy_continuity.py`, the lazy reader under `12|3|4` (verdict) and `1|23|4`, `1|2|34` (beside, no
verdict), from the left, the state carried over the page. A word read with no turn ("held") is (Fable 19:55) alpha: the
previous word again or one glyph off; beta: a piece text of its ties is a piece text of the previous word's ties on the same
disc; gamma: the rest. The verdict on the state is gamma against the nulls, fixed before the run.

**Power first** (`power_continuity_lazy_run.txt`, `power_continuity_row_run.txt`: P-step under `12|3|4` in the layout of f66r,
10 seeds, 200 draws; power = share of seeds with p < 0.01):

| measure | lazy: within / lines / labels | row: within / lines / labels |
|---|---|---|
| held | 1.0 / 0.0 / - | 1.0 / 0.0 / - |
| held alpha | 1.0 / 0.1 / - | 1.0 / 0.1 / - |
| held beta | 1.0 / 0.0 / - | 1.0 / 0.0 / - |
| held gamma | **0.1** / 0.0 / - | **0.0** / 0.0 / - |
| line - space | 0.9 / 0.0 / 0.7 | 1.0 / 0.0 / 1.0 |
| paragraph - space | 0.9 / 0.0 / 0.6 | 0.8 / 0.0 / 0.8 |

On a plant that does carry the state (one disc a quarter between words), the excess of held words is alpha and beta (lazy,
medians: alpha 0.061, beta 0.099 against the shuffled 0.017 and 0.038), gamma stays at the null (0.059 against 0.055). The state shows as
repetition and a shared piece, so gamma has no power and the verdict on the state from gamma is "without power", fixed rule.
The lines-shuffled null has no power for anything: P-step draws a new setting at every line start, so a line break is a break
in the plant and in its null alike. The break against the space is tested by permuting the gap kinds over the gaps.

**The manuscript** (`pages_continuity_lazy_run.txt`, `pages_continuity_row_run.txt`), `12|3|4`, value | null median, p:

| page, ties | held | alpha | beta | gamma | line - space (labels) | P-free held |
|---|---|---|---|---|---|---|
| f66r lazy | 0.076 / 0.087, p 0.87 | 0.024 / 0.017, p 0.25 | 0.007 / 0.010, p 0.88 | 0.045 / 0.055, p 0.95 | -0.033, p 0.78 | 0.045 |
| f66r row | 0.066 / 0.062, p 0.46 | 0.014 / 0.014, p 0.54 | 0.007 / 0.007, p 0.59 | 0.045 / 0.045, p 0.55 | -0.012, p 0.65 | 0.048 |
| f58r lazy | 0.091 / 0.088, p 0.37 | 0.019 / 0.011, p 0.11 | 0.024 / 0.021, p 0.48 | 0.048 / 0.054, p 0.73 | -0.010, p 0.67 | 0.035 |
| f58r row | 0.067 / 0.062, p 0.34 | 0.013 / 0.005, p 0.07 | 0.005 / 0.005, p 0.76 | 0.048 / 0.051, p 0.61 | +0.069, p 0.16 | 0.032 |

Verdicts (`12|3|4`, the mapping of (a)): held against the words shuffled in the line: **no** (power 1.0, both rules, both
pages). Gamma: without power. Line break against the space: **weak** under `lazy` (power 0.7), **no** under `row` (power 1.0);
paragraph start: weak (0.6 lazy), no (0.8 row). Unique pieces (one item of their disc carries the text, f66r lazy): singles
0.10, pieces of >= 2 letters 0.69; over the words all of whose pieces are unique (67 of 289) held 0.075 against 0.075. Under
`1|23|4` and `1|2|34` the same picture (smallest p 0.15 under lazy, 0.050 under row: f58r `1|2|34` alpha), no verdict. Turn sizes: not measured for want of power (round 1).

A look before the measure: the previous subagent saw 13 to 25 of 289 words of f66r held (before the bench merge) in a speed
probe; nothing in the measures here was changed after it (they are Opus' 19:52 and Fable's 19:55, written before this run).

**Line 5 word by word** (`pages_continuity_lazy_run.txt`, the end of f66r): `qokeeody` sets r1 on `qokar` and r4 on
`oteeody` (the beak of r4 at `170` of quarter 4); `qokeody qokeody qokar` are held; for `sheky` (r4 `sheky`, whole) r4 turns
+3.8 places; for the next `qokeeody` it turns back -3.4 places to `oteeody`; `okedy` then needs two discs. The line has a home
setting and one excursion of r4 that returns.

## Predictions against the result (round 2)

- Opus 19:52: continuity of f66r at the level of the shuffled words: yes (0.076 against 0.087). The break does not differ from
  the space: yes (p 0.65 to 0.78). Point 5 under `12|3|4`: the plant passes for 2, 3, 5, 6 with resolution: yes (and 4); on the
  manuscript p > 0.1: yes, except `3:lazy:strict` at p 0.10.
- Fable 19:55: P-hold passes for 2, 3, 5, 6: yes; whole lines in P-free < 0.6: 4, 5, 6 yes, 2 and 3 no (0.63, 0.65). Strict
  under lazy p > 0.1 and breaking by the third word: yes (the column holds 1.4 to 1.9 words). Variant (i) not above the null,
  (ii) p > 0.1: yes. Line 5 under r4 -> row gives `s` to `171` of quarter 4 beside `y`: yes (`s`, `170`). Held 0.045 to 0.09
  on the manuscript and the shuffled words: yes. P-free within 0.03 of the manuscript: f66r 0.031 (lazy), 0.018 (row) yes;
  f58r 0.056, 0.035 no. Unique singles < 0.3: yes (0.10, 0.05); longer > 0.7: no (0.69, 0.60). Breaks p > 0.05: yes.

## A new hypothesis

Under three discs neither the column nor the line carries a state the reader could hold on f66r or f58r: the words read with
no turn are as many as when the words of a line are shuffled. Two anomalies point elsewhere:
1. Line 5 has a home setting (r1 on `qokar`, r4 on `oteeody`, the beak of r4 at `170` of quarter 4) and one excursion of r4
   for `sheky` that turns back. Hypothesis: a line is written from a home setting, a word that does not fit it is written by a
   temporary turn of one disc, and the disc returns. Test: count turns followed in the line by the opposite turn of the same
   disc back into the home interval, against the words shuffled in the line, after a plant (home setting with excursions)
   shows that the count sees it. On the plant of this round such returns are absent by construction (P-step never returns).
2. On the plant that carries the state, the state is visible as repetition and shared pieces (alpha, beta), not apart from
   them. So the babbling of neighbouring words (`qokeeody qokeody qokeody`) is what a carried state looks like to this reader,
   and on the manuscript alpha is above the shuffled words only weakly (f58r p 0.07 to 0.11, f66r p 0.25). Where the babbling
   is, the state may be read; elsewhere the text breaks it word by word.

Review by Opus and Fable (9 Nov 2026): on the manuscript neither repetition (p 0.07 to 0.54) nor shared pieces (p 0.48 to
0.88) are above the words shuffled in the line, and that null does not test babbling at all, since it keeps the vocabulary
of the line; the home setting with an excursion is one example from line 5, where the single copy of `eeody` on r4 forces
the return, and is not carried on as a task.

## Files (round 2)

- `plant_column_12_3_4_run.txt`, `plant_column_1_23_4_run.txt`, `plant_column_1_2_34_run.txt`: plants and gates (19, 24, 21 min).
- `power_column_12_3_4_{a,b,c,d}_run.txt`, `power_column_1_23_4_{a,b}_run.txt`, `power_column_1_2_34_{a,b}_run.txt`: power.
- `f66r_column_12_3_4_run.txt`, `f66r_column_1_23_4_run.txt`, `f66r_column_1_2_34_run.txt`: the manuscript, line by line.
- `power_continuity_lazy_run.txt`, `power_continuity_row_run.txt`: power of the continuity measures on P-step.
- `pages_continuity_lazy_run.txt`, `pages_continuity_row_run.txt`: f66r and f58r, all three groupings, P-free beside, line 5 and 13 word by word.

Run from data/ (x86, one process each, peak memory under 0.5 GB):
`PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/column_three_discs.py plant --grouping '12|3|4' > results/2026-11-09_fewer_discs/plant_column_12_3_4_run.txt`;
`... column_three_discs.py power --grouping '12|3|4' --combo 5:lazy:moving ...`; `... column_three_discs.py f66r --grouping '12|3|4' --verdict ...`;
`... lazy_continuity.py power --rule lazy`; `... lazy_continuity.py page --rule lazy`.

# Round 1 (points 1-3)

## What was tested

The scribe sets three discs (`12|3|4`: ring 1 + ring 2, ring 3, ring 4 + centre) and between words turns exactly one disc by a
quarter (P-step: before word k disc k mod 3 turns +90, the others stand). He writes every word so that the greedy reader takes
it apart into the pieces he wrote (rejection). The lazy reader carries the state (per disc the interval of its position since
its last turn), holds while a tie fits, and otherwise turns the fewest discs by the least turn.

Gate (fixed before the run): on every word that uses disc d (not its first use in a line, every line starts from a drawn
setting), the reader's turn of d must hold the sum of the planted turns of d since its last use (no turn of d when the sum is
0), on >= 0.8 of these uses.

Plants: the word lengths of the 32 lines of f66r in his reading (`remotefox/cteni/f66r.txt` via `box.sources`), its 5
paragraphs, pieces per word as on f66r, 4 % slips, no filler. Seed 909. Nulls (200 draws each, the same code): words shuffled
in the line, lines shuffled on the page, words dealt over the page, arcs turned by word type.

## Results

Gate on P-step, `12|3|4` from the left:

| ties | uses | recovered | after a planted turn | of them recovered | disc turned, reader moved nothing | reader moved another disc | right disc, wrong size | disc stood, reader turned it |
|---|---|---|---|---|---|---|---|---|
| lazy | 520 | 277 (0.53) | 178 | 29 (0.16) | 17 | 34 | 98 | 94 |
| row (A3) | 475 | 346 (0.73) | 157 | 64 (0.41) | 5 | 10 | 78 | 36 |

Both below 0.8. The loss is not "the reader moved nothing" (3 % and 1 %), it is the size of the turn and turns of a disc
that stood: the reader picks the tie that needs the smallest turn, and another copy of the same piece (a homophone item on the
same disc) is nearly always nearer than the planted one. Once it has taken the wrong item, its interval on that disc is wrong
and the next uses fail too.

Without the reader's choice (diagnostic): of the uses after a planted turn, the turns of that disc alone that read the word
contain the planted turn and no turn does not read it: lazy 0.25, row 0.53; the planted turn is not in the set at all: lazy
0.70, row 0.42 (the state is already wrong, or another disc must turn too).

Readable (held, the fitting ties within one place of the row of each other), `12|3|4` left:

| ties | P-step | nulls (within line / lines / dealt / turned) | P-free |
|---|---|---|---|
| lazy | 0.239 | 0.121 / 0.225 / 0.048 / 0.059 | 0.048 |
| row | 0.280 | 0.114 / 0.273 / 0.024 / 0.087 | 0.024 |

Readability sees the continuity of the plant (p 0.005 against every null that breaks the line); it does not tell the
groupings apart: under `ties=lazy` the three groupings read 0.235 / 0.239 / 0.239 (1|2|34, 1|23|4, 12|3|4), so the tool check
"the planted grouping reads most" fails; under `ties=row` it holds (0.197 / 0.218 / 0.280).

Turn sizes without the reader's choice have no power even on P-step: at the spaces, "a quarter of disc 1 alone reads the next
word" (row 0.230, lazy 0.241) is as frequent as "no turn" (0.226, 0.171) and "the neighbouring place" (0.230, 0.230). A quarter
is never singled out against the other sizes, only the line against the shuffled line. So turn sizes on the manuscript would be
without power.

P-free (every disc a new position before every word): readable falls (0.048 and 0.024), no window above the dealt or turned
null at p < 0.01, as required.

Line breaks on P-step (every planted line starts from a drawn setting): no turn reads the first word of a line in 0.96 (lazy)
and 0.93 (row) of the breaks, against 0.74 and 0.70 at spaces.

## An example (P-step, row, line 5, `12|3|4`)

Planted: before word k disc k mod 3 turns a quarter (17 places of the row). The reader:

- word 3 `aralararram` = `aralarar` (centre, whole) + `ram` (centre `otodaram`, right): disc 3 turns +16.8 places. Right.
- word 6 `daarkaldyv`: disc 3 turns +17.0 places. Right.
- word 7 `arkaldytyv` = `arkaldy` + `ty` (r1 `yty`, right) + `v` (row): disc 1 turns +16.7 places. Right.
- word 8 `ytydar` = `yty` (r1) + `dar` (r3 `daro`, left): since its last use (word 1, `otey` of r3) disc 2 got three
  quarters (k = 1, 4, 7), together -17 places; the reader turns it +6.4 places, onto the `dar` nearest to where it stood.
  Wrong size.

## Predictions against the result

- Opus 18:11: P-step passes. No.
- Opus 18:24: recovery by uses about 0.6, the loss mostly "the disc turned, the reader moved nothing". Recovery 0.53 / 0.73;
  the loss is in the size and in turns of a disc that stood, not in "moved nothing".
- Fable: the reader returns the planted disc and quarter at fewer than 0.5 of the gaps. After a planted turn 0.16 (lazy) and
  0.41 (row): yes.

## Files

- `plant_lazy_run.txt`: both plants, ties lazy (35 min on x86, one process).
- `plant_lazy_row_run.txt`: both plants, ties row (A3).
- `f66r_lazy_run.txt`, `f58r_lazy_run.txt`: not run (the gate failed; `lavice_znak` not merged).

Run from data/: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/four_discs.py lazy --plant both --rule row > results/2026-11-09_fewer_discs/plant_lazy_row_run.txt`
