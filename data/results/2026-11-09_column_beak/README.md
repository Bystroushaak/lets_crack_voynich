# The column of f66r as the setting of the beak (9 Nov 2026)

```toml
name = "column_beak"
date = 2026-11-09
what = "The f66r column as the setting of the beak at the start of a line: six pointers (beaks of r1, r3, r4 on the row, the thread on the row, beaks of r3, r4 on ring 1), a greedy reader (`thread.greedy`, ties lazy / row = A3), holding with two bound standing discs (`moves.hold`), target = a cell; plant P-hold / P-free and the power over 10 seeds"
question = "Does the sign of the column beside a line say where the beak points at the start of the line, and does that setting hold further into the line than a setting on another letter?"
measure = "The rank of the column among the targets of the same level (18 letters of the row, 10 marks of ring 1) by the number of words that the setting writes from the start of the line; the mean over lines"
null = "The targets of the column shuffled among the lines that the pointer concerns (1,000 draws, power 10,000)"
control = "The plant P-hold passed at 10 of 12 combinations (not 1:row, 3:lazy), with resolution 5: 4:lazy, 4:row, 5:lazy, 5:row, 6:lazy; the power over 10 seeds 1.00 / 1.00 / 1.00 / 0.90 / 0.90"
script = "scripts/analysis/kolo/four_discs.py column (plant, power, f66r), modules scripts/box/wheel/thread.py and moves.py"
commit = "378bb464"
verdict = "no"
result = "Under wlr the column does not carry the setting of the beak: at five combinations with a verdict p from the left 0.36 / 0.83 / 0.50 / 0.58 / 0.36 at power ≥ 0.8; not even as a mutual angle of a pair with a thread that moves (point 7: 2:row 0.29, 5:lazy 1.00, 6:row 0.91 at power ≥ 0.9; 3:row without resolution; (i) without power, the angle binds only 0.06–0.18 of the words). The floor: under lazy the position of r1 with r3/r4 changes every word, under row on the floor (the excess only from cracks). Anomalies l. 21 and 26"
facts = []
data_in_git = true
filled = "by hand (subagent (a), 9 Nov 2026; write to FAKTA only after the loop)"
```

Task `zadani_sloupec_zobacek` of 9 Nov 2026 (path (a) after his "I don't know. maybe both?") with its addenda of 18:24 and 19:01
and Fable's clarification of 19:05. The question: does the sign of the column beside a line of f66r tell where the
beak points at the start of the line? The reader knows the decomposition (greedy) and reads the setting from the
column. Measured is only how far into the line the setting holds while the two bound discs stand. The rule of turning
inside a line is not measured. Only the last layer: no letter, no key.

Text: his reading through `box.sources.page("f66r")` (`remotefox/cteni/f66r.txt`; `f66r.68` read as
`dolar,shy,do{r|s}`), line k+1 = locus `f66r.(50+k)`, line 5 = I290. Not `thread_extract.manuscript_lines`, which reads
`papir_prepis.txt` (there `f66r.68` is still one word). Bench gallows (`cth`, `ckh`, `cph`, `cfh`) are off the wheel
after `lavice_znak` (merged from `main` 19d19829): such words are cracks ("a sign off the wheel").

Script: `scripts/analysis/kolo/four_discs.py column` (plant, power, f66r). Components: `box.wheel.thread.greedy`
(the greedy reader, ties `lazy` or `row` = single letters from the row, A3), `box.wheel.moves.hold` (how far a
setting holds), `moves.POINTERS`, `moves.cell`, `moves.pinned_start`.

## Fixed before the run

- Six pointers: the beaks of r1, r3, r4 on the row; the thread on the row; the beaks of r3, r4 on ring 1. Any pair of
  discs of 1|2|3|4. The sign of the beak is checked against `geometry_vm.aim`.
- A target is a cell, from halfway across the gap to one neighbouring glyph to halfway across the other.
- Level of the row: 18 letters (16 by four copies, `f` quarters 1-2 and `p` 3-4 by two). Level of ring 1: 10 marks
  (`o d l r m f s y a k`). A letter holds as its best copy.
- Conversion of the signs: `c` = `e` (line 21), `@169;` = 169v (line 9), `@172;` = 172 (line 22), `@195;` = 172
  (line 25). `sh` (lines 4, 13) and `air` (line 11) are not on the row. On ring 1 only the marks of the sign count
  (`p`, `f` not merged; `air` is not `a`). Lines 28 and 30 have no sign.
- Lines with two signs (18, 24, 26, 29): the first sign by order is primary, the union is a secondary table.
- Statistic: the column's rank share among the targets of its level (0 = best, ties halved), averaged over lines.
  The null shuffles the column's targets among the lines the pointer concerns (1000 draws; the power run uses 10000).
- Resolution: the share of (line, target) pairs that hold the whole line. Above 0.7 there is no resolution.

## Plant and power (`plant_column_run.txt`, `power_column_run.txt`)

The plant uses the f66r layout: word lengths, about 4 % slips, no filler. P-hold sets the pointer on the line's sign
and lets the bound discs stand for the line. P-free has no relation to the column. P-hold passes (p < 0.01 from the
left, the mirror the same way, the reader returns the planted cuts for >= 0.94 of the words, P-free p > 0.05) for 10
of 12 combinations. It fails for `1:row` and `3:lazy`, which are without power. Five of the ten have no resolution
(P-free holds whole lines for > 0.7): `1:lazy`, `2:lazy`, `2:row`, `3:row`, `6:row`.

That leaves five combinations with a verdict. Power is the share of ten plant seeds that pass:

| combination | pointer | power | median p |
|---|---|---|---|
| `4:lazy` | thread on the row | 1.00 | 0.0001 |
| `4:row` | thread on the row | 1.00 | 0.0001 |
| `5:lazy` | beak of r3 on ring 1 | 1.00 | 0.0005 |
| `5:row` | beak of r3 on ring 1 | 0.90 | 0.0003 |
| `6:lazy` | beak of r4 on ring 1 | 0.90 | 0.0024 |

`moves.widest` had a bug: two states equal within the tolerance were both dropped. It is fixed in e1b11d17. The plant
and the power were rerun with a counter, and the old version differed in 0 calls.

## The manuscript (`f66r_column_run.txt`)

**Verdict: no.** For all five combinations with a verdict, the column does not beat the shuffled column (p from the
left 0.36, 0.83, 0.50, 0.58, 0.36). Power is >= 0.8 and resolution is <= 0.7 on the manuscript. The ten combinations
without resolution and the two without power are printed apart and not interpreted.

The verdict is on the joint hypothesis: the greedy reader together with the setting read from the column, with the
bound discs standing.

Where it breaks, in words:

- **Beaks on ring 1.** On the manuscript, r1 together with r3 or r4 do not stand for more than two or three words,
  whatever the target. The column holds 1.7-2.8 words on mean and the best target 2.1-3.3. The plant written by a
  standing pair held 8 or more.
  - The break is the beak itself (8-11 of 18 lines) or one disc taking a second item (r1, r3, r4).
  - Line 5 (sign `y`): under `6:lazy` the beak of r4 on `y` of ring 1 already misses the first word: `qokeeody` =
    `qok` (r1 `qokar` left) + `eeody` (r4 `oteeody` right) needs the beak 32 places of the row away. At the setting of
    its first four words (I290) the beak of r4 points into the cell of `dydas` on ring 1, not at a mark. Under `5:lazy`
    the beak of r3 on `y` holds 6 words and breaks at `okedy` (`dy` from r1 `dshdy`, r1 3.2 places off). So does every
    other mark.
- **Thread on the row, `lazy`.** The row is seldom forced (16 of 27 lines hold whole for the column), so most lines
  do not tell targets apart.
- **Thread on the row, `row`.** This is the test of identity of 8 Nov (L23): is the sign the first forced single
  letter of the row? A no is not a new finding.
  - The column holds 0 words on 12 of 27 lines (1, 2, 15, 16, 18, 19, 22, 23, 24, 25, 29, 32). In each of them the
    first word takes a single letter of the row that is not the sign: line 1 `pdaiin` = `p` + `daiin`, line 2
    `sair` = `sai` + `r`.
  - Fable predicted 0 on lines 1, 3, 6, 16, 18, 23, 24, 29, 32. Seven of the nine hold 0; lines 3 and 6 hold 3.

Anomalies, to form hypotheses from:

- **Line 26** (signs `l`+`r`): under `4:row` only `l` holds the whole line (11/11). Every other letter of the row
  breaks at the last word `rol`.
- **Line 21** (sign `c` = `e`): under `4:lazy` only `t` and `e` hold the whole line (11/11). Every other letter breaks
  at the first word `todeeey`.
- **Lines 5, 10, 17**: the row is never forced, every target holds.

New hypothesis: the discs on ring 1 and its neighbours turn between nearly every pair of words. A setting held for a
whole line fits the manuscript nowhere, while the plant shows that the measure would have seen one. If the column sets
anything, it is a relation that survives turning, not standing positions. That is point 7, the thread moving: only the
mutual angle of the pair is held. On lines 21 and 26 the column's letter is the row letter at which the line takes its
single letters while the row stands. Whether that recurs where the row stands is a separate test, not run here.

Review by Opus and Fable (9 Nov 2026): this is the identity test of L23 (the column's sign = the single letter of the row
in its line), which came out at the level of chance; lines 26 and 21 were picked after looking and under different rules
(under `row`, where line 26 holds, line 21 holds the whole line with `y`, not `e`), so the hypothesis is not carried on.

Rules of the measure that bear on the numbers:
- Every verdict here holds under the cuts `wlr` only (whole, left, right). Inner cuts are not covered.
- A crack (a word with no composition under the rule of ties) is not counted in the hold. The plant has no cracks
  (its reader rejected them), so after the subtraction the comparison is the same on both sides.
- Thread on the row under `row`: the manuscript (best target 5.0 words) does not differ from the plant without a
  reader (4.9), where the composition is random among those the setting allows.

Tests: 5 combinations with a verdict, each from the left, with the mirror, the plant and the power. 10 combinations
printed without a verdict, 2 without power.

## The floor of the hold (`floor_column_run.txt`)

Plant P-every-word: every disc, the bound pair included, takes a new position before every word and nothing is
pinned. It is read the same way, 10 seeds, beaks of r3 and r4 on ring 1.

| | floor, best target (10 seeds) | manuscript | reading |
|---|---|---|---|
| `5:lazy` | 1.94..3.06 | 2.06 | inside: the position of the pair changes every word |
| `6:lazy` | 2.06..2.72 | 2.56 | inside: the position of the pair changes every word |
| `5:row` | 1.33..2.06 | 3.06, without cracks 2.17 | on the floor, indistinguishable with 10 seeds |
| `6:row` | 1.11..2.17 | 3.28, without cracks 2.33 | on the floor, indistinguishable with 10 seeds |

Whole lines: floor 0.00..0.06, manuscript 0.00. Under `row` the excess is cracks (0.9 of a word). Without them the
manuscript passes the maximum of ten seeds by chance with probability about 1/11.

So under `wlr` the position of r1 together with r3 or r4 changes with every word of f66r. The runs of words held
together under `row` are listed in the file.

## Point 7: the thread moves (`plant_moving_run.txt`, `power_moving_run.txt`, `f66r_moving_run.txt`)

When the bound pair turns together, the beak stays on its target and only the thread moves. The variant therefore
holds only the mutual angle of the pair (`moves.hold_moving`). A word binds it only when every composition it keeps
takes both discs.

- **(i) without the column** is without power. Does a line's binding words share one mutual angle?
  - On the manuscript only 0.06-0.18 of the words bind it, on the plants 0.03-0.32. So nearly every line holds one
    angle whatever happens, and the nulls cannot tell anything apart.
  - That the angle of r1 against r3/r4 (and of the row against r1/r3/r4) binds so few words is itself a result: a
    property of the text under `wlr`.
- **Gate:** P-hold-moving passes under the variant and fails under the strict measure, P-hold passes under both,
  P-free-moving p > 0.05 with whole lines <= 0.7. It passes for `2:row`, `3:row`, `5:lazy`, `6:row`.
  - Power over ten seeds: 1.00, 1.00, 0.90, 1.00.
  - The gate fails for:
    - `1:lazy`, `2:lazy`, `3:lazy`: the variant misses P-hold-moving.
    - `1:row`, `6:lazy`: P-hold under the strict measure gives 0.020 and 0.012.
    - `5:row`: the strict measure catches P-hold-moving as well and does not tell the variant apart.
- **(ii) with the column on the manuscript:** p from the left 0.29 (`2:row`), 1.00 (`5:lazy`), 0.91 (`6:row`). These
  are **no**. `3:row` has no resolution on the manuscript (whole lines 0.77).
- **Verdict on the joint hypothesis** "the column sets the mutual angle of the pair, and the angle holds": no, under
  `wlr`. That the angle holds at all, (i), could not be checked.

