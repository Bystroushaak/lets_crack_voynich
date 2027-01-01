# table_size: how many cells must a table of pieces have and what may its row depend on

```toml
date = "2026-12-30"
name = "lab_table_size"
family = "astrolab_lab"
what = "Continuation of Astra's bound I539 with a solver (scipy milp): the most words a table of N pieces writes for any N, on the clean pages, and what the row of a 17-piece table may depend on. Cells one-fixed-piece-per-input (excluded), row-by-place-in-word (excluded), two-rows-of-seventeen-write-the-bulk (added, open)."
question = "How many cells must a table of pieces have to write the clean pages, and on what may its row depend (the place of the piece in the word)?"
measure = "Words written as an interval: the lower side is a table found by the solver and counted again by the reader, the upper side is the bound of the solver (HiGHS), exact when they meet."
null = "For the wheel: the word items of the rings replaced by words of Currier B prose of the same lengths."
control = "A text written by a hidden table of 17 pieces came back whole at 17 (637 of 637); four rows stepping after every input stayed below 212 at 17 pieces and came back whole at 68; four rows by place from the start came back below their rule and from the end stayed below 376. Null of the wheel: wheels with words of B prose instead of items reach the drawn one in 2 of 6 (68 pieces) and 1 of 6 (17)."
script = "data/results/2026-12-30_lab_table_size/machine.py"
verdict = "no"
result = "One fixed table of 17 pieces writes at most 426 to 438 of the 637 words of the two clean pages, 34 pieces at most 607, 51 at most 634, 68 all 637; a single page wants exactly 41 (f66r) and 46 (f85r1) pieces, both 54 or more, so the number grows with the text and the agreement with 4 x 17 means nothing. The row is not determined by the place of the piece in the word (at most 564 to 590 words)."
facts = []
scripts = ["data/results/2026-12-30_lab_table_size/machine.py"]
files = ["data/results/2026-12-30_lab_table_size/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_table_size), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-28_lab_bench_state`.

**Cells:** `one-fixed-piece-per-input` - excluded (`f85r1.11` + `f85r1.12`, `f66r.63` + `f66r.64`); `row-by-place-in-word` - excluded (whole prose of f66r and f85r1); `two-rows-of-seventeen-write-the-bulk` - added, open

Continuation of Astra's bound I539 by a solver (scipy `milp`). A machine with N cells writes with at most N distinct pieces however its state moves, so the bound for N pieces holds for every such machine. A word is 1 to 4 pieces, pieces arbitrary, both steps of the table undone (a high sign out of the bench, a single `i` as two). The columns of f66r are left out.

**Place.** `pdar ol shdair qopcheedy dal chdal chor shefshoro raiin dolor aiin opakam` and below it `tdain okeody lchdy lkor oeeseary dar shedaiin oto daiin dlar aim` (`f85r1.11-12`): 23 words that 17 pieces do not write; they need exactly 21. On f66r the same at lines 63-64 (19 pieces).

**Size of the table** (prose of both pages, 637 words, 68 lines):

| pieces | 17 | 34 | 51 | 68 |
|---|---|---|---|---|
| words at most | 426-438 | 607-608 | 627-634 | 637 |

- One whole page wants exactly 41 pieces (f66r) and 46 (f85r1), both together 54 or more: the number grows with the text, the agreement with 4 x 17 means nothing.
- The table of 17 pieces the solver found: `aiin al ar ch che d dy e k l o p qo r sh t y`; it writes whole 1 line of 68.
- B prose (ZL / IT), pieces from the wheel only: 68 pieces write 21,641 of 22,504 / 21,362 of 22,151, without undoing the steps 19,065; 17 pieces at most 16,820.

**What the row depends on** (rows of 17, filled by the solver):

| rule | cells | words at most |
|---|---|---|
| place of the piece from the start of the word | 68 | 564 |
| place from the end | 68 | 590 |
| first, middle, last | 51 | 570 |
| last and the rest / first and the rest | 34 | 550 / 504 |
| no rule, 34 pieces | 34 | 607 |

The order of a piece in the word does not determine the row: in the table found `aiin ar ch d k l o r sh t y` stand in all four rows. There is no room for it at a short place, every run up to six rows finds a table; the page decides.

**Control.** A planted text of a hidden table of 17 pieces came back whole (637 of 637); four rows stepping after every input stayed below 212 at 17 pieces and came back whole at 68; four rows by place from the start came back below their rule and from the end stayed below 376. **Null of the wheel:** wheels with words of B prose instead of items reach the drawn one in 2 of 6 (68 pieces) and in 1 of 6 (17): the wheel as a source of pieces does not stand out.

**Limits.** The upper bound comes from the solver (HiGHS), the table found is recounted by the reader of the run; where they do not meet an interval is given. Everything holds for at most four pieces per word. It is a bound on the size of a table, not a machine with a state. **Next.** The same solver for a row by the piece copied before: after one piece at most 17 different ones may follow with 17 inputs.
