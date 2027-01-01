# reach_of_17: does a row of the table pick what the hand copied last?

```toml
date = "2026-12-30"
name = "lab_reach_of_17"
family = "astrolab_lab"
what = "Second step of the solver after table_size: a table of any number of rows, each with at most 17 pieces (one per input), where the row is picked by where the hand stands, that is by the piece copied last or by its last sign only, restarted at every word or carried across the space. Cell row-by-last-sign."
question = "Does what the hand copied last pick the row of 17 pieces it copies from next? The most words of the clean pages a table writes under each rule, a word being 1 to 4 pieces."
measure = "Words written, as an interval: the table found, counted again by the reader, and the bound of the solver (scipy milp, HiGHS)."
null = "The words of every line in another order, same code (it moves only the rules that carry across the space)."
control = "A text written by a hidden table whose row is picked by the previous piece came back whole under that rule (637 of 637), stayed at 292 under one row and at 536 under the last-sign rule."
script = "data/results/2026-12-30_lab_reach_of_17/machine.py"
verdict = "open"
result = "The rule last sign of the previous piece, carried across the space, writes the whole prose of f66r and f85r1 (637 of 637 words, 68 lines) with 25 rows and 327 cells, against at most 438 words for one row of 17; the rule is sufficient but forces nothing (each stretch of B finds its own table)."
facts = []
scripts = ["data/results/2026-12-30_lab_reach_of_17/machine.py"]
files = ["data/results/2026-12-30_lab_reach_of_17/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_reach_of_17), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_table_size` (which imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`).

**Cell:** `row-by-last-sign` - added, open (`f85r1.12`)

Second step of the solver after `table_size`: the table may have any number of rows, each holds at most 17 pieces (one per input), and the row determines where the hand stands. A word is 1 to 4 pieces, pieces arbitrary, both steps of the table undone, prose of f66r and f85r1 (637 words, 68 lines).

| what picks the row | words | whole lines | table found |
|---|---|---|---|
| nothing, one row of 17 | at most 438 | 0 | 17 cells |
| last sign, restarted at the start of a word | 635 | 66 | 22 rows, 266 cells |
| last sign, also across the space | 637 | 68 | 25 rows, 327 cells |
| the whole previous piece, restarted at the start of a word | 635 | 66 | 769 rows, 2,455 cells |

**Place.** `f85r1.12` `tdain okeody lchdy lkor oeeseary dar shedaiin oto daiin dlar aim`: with one row for the start of a word `aim` falls out, because the prose starts a word with 19 different signs and the row has 17. If the last sign is carried across the space, the row is written whole.

**How tight 17 is** (last sign, also across the space): 9 pieces in a row at most 512 words, 11 at most 570, 13 at most 609, 14 at most 624, 15 at most 635, from 16 all 637. With at most three pieces per word 17 is not enough (at most 620), 21 is; with two not even 17 is enough (513).

- The threshold 16 is not the row of seventeen: it copies how many different signs stand after a single sign on the page (here 17 after `o`), and that grows with the text.
- On five other stretches of B prose of 68 lines each (ZL, 599 to 715 words) the same rule with 17 pieces writes everything every time.
- The order of words in a line changes nothing: with the words shuffled the table fits just as well (bounds 636 to 637, 3 of 6 can reach the text). Carrying across the space is therefore not shown.

**Control.** A text written by a hidden table where the row is picked by the previous piece came back whole under that rule (637 of 637), stayed at 292 under one row and at 536 under the last-sign rule.

**Limits.** The rule is sufficient but forces nothing: 25 rows of 17 is too much room for one page and every stretch finds its own table. The rule of the whole previous piece is entirely free (769 rows). It can be judged only by one table for many pages, or by the smallest number of cells against a free table (54 to 68 pieces suffice there).

**Next.** The last sign not singly but by classes (four to five rows, so as many cells as 4 x 17), the classes found by the solver; and one table across the whole of B.
