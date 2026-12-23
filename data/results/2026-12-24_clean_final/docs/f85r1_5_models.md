# f85r1.5: the first two models

22 December 2026. Both fail. "Tall sign" here means `k` or `t`, also inside a bench; an uncertain space counts as a space.

## Model 1: stay in one half, change it to write the same word again

`models/f85r1_5_half_on_repeat.py`. The message is the words without their tall sign, and the half in which the line starts.

`tchedy|kchedy qodaiin olkeedy oraiin olshedy okchy kedy|tedy tdam`

The two changes of the line stand exactly at the two repeats (`|`), and nowhere else. The model writes the line and reads it back. With the tall signs of the line dealt again it stays writable in 2.8 % of cases, with its words shuffled in 0.8 %. The rule was taken from this line, so these figures are no evidence.

It breaks everywhere else:

- `qokeody qokeody` (f66r.54, read from the scan) is a repeat without a change.
- 12 of the 59 other lines with two or more tall signs can be written; with the tall signs dealt again 12.0 are expected.

**Condition:** the half of ring 3 is not a state that is carried and changed only by a repeat. A model has to write both `tchedy kchedy` and `qokeody qokeody`.

It also leaves open where `ch` and `dy` come from (point 2 of the brief).

## Model 2: the tall sign of the next place

`models/f85r1_5_next_place.py`. The hand goes round ring 3 in one direction to the next place of each piece and copies it, so the tall sign is the one that stands there. Four variants: two directions, pieces of two signs or the longest possible.

Best of the four on the line, 5 of 7:

- manuscript: `tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam`
- written: `tchedy kchedy qodaiin olkeedy oraiin olshedy otchy kedy tedy kdam`

No variant writes the line, so the model is refuted by its own anchor. On all 72 lines, with the best start place for each, ring 3 gets 160 to 166 of 293 tall signs and dealt rings 148 to 152 on average; 9 to 45 of 200 dealt rings do as well, depending on the variant. That is weak.

**Condition:** `td` stands nowhere on ring 3, not even across two items. `tdam` needs another source than a piece copied from ring 3.

## What the breaks point to

Model 1 often breaks at a `k` after `l`: `cheolkeedy`, `olkeedy`, `alkey`, `lkeol`. Counts of `k`/`t` in language B (RemoteFox's reading where he has one, ZL elsewhere; benches left out):

| | after `l` | after anything else |
|---|---|---|
| inside a word | 983/85 (92 % `k`) | |
| first sign of a word, by the last sign of the word before | 292/82 (78 % `k`) | 392/271 (59 % `k`) |

IT gives the same picture (1016/87 and 263/78). On f85r1 and f66r `lt` occurs twice, both times as `ltsh`: `doltshdy` (f85r1.4), `ltsholy` (f66r.75).
On ring 3 `lk` stands in `lkeeol`, and `o|lkee` runs on across two items at 26 to 41 degrees; `lt` does not occur there.

The effect across the space comes largely from uncertain spaces, where the share of `k` is the same as inside a word; the counts with their control are in [f66r_70_model.md](f66r_70_model.md).
`olkeedy` in the anchor line is therefore no evidence for a carried half: after `l` a `k` is expected anyway.
