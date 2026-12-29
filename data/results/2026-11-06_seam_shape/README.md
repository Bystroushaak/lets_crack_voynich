# 2026-11-06 seam_shape

```toml
name = "seam_shape"
date = 2026-11-06
what = "The shape of the seam fitted to the wheel (item 9 of the thread plan of the wheel, follows I288): the function of the step as a table, the last unit of the written piece → a place of the row (0–67) at which the beak is aimed, or \"keep the position\" (the rule `wheel_rules` `aim:table`, a gene for every unit including `a`, `i`, `n`, `ch`, `sh`, `q`, `171'`). The search for the shape of the seam (the seam table of plants written by the VM against I145) was to run only under hard conditions: coverage of the words of f58r ≥ 0.90 (without filler a necessary condition, I287) and loss of letters of the plant ≤ 0.2. First it was checked whether any table meets the coverage condition at all."
question = "Can a table of the step be found in the space of the short programs of item 7 under which the program writes f58r at least 90 %? Only there does it make sense to search whether the step produces the shape of the seam of the book."
measure = "The coverage ceiling of every book of item 7 (any position at every piece, an upper bound over any function of the step), the smaller of the pages f58r and f66r. For the 6 books with a ceiling ≥ 0.90 and the highest bare coverage of f58r: the coverage of f58r under the table found by the search `search_table` with coverage as fitness (start \"keep the position\" everywhere, 1,500 trial tables, the beak family free per paragraph, the state carried across words, an unwritten word releases it, as I288). Next to it a lower bound of the loss over all steps and keys: the smallest weight 17 − n(T) of the rarest classes of Latin over positions T, n(T) = how many letters the position writes."
null = "none: without filler the coverage is a necessary condition (I283, I287); the ceiling is an upper bound, a null does not lower it"
control = "a plant written by the VM under a table (Latin in 17 classes, without filler) by the same coverage measure 1.000 and the VM reads it whole (test); the table \"keep the position\" everywhere = a program without a step; the check of the search for the shape of the seam (a planted table, a null from dealt words) is written but did not run: under the coverage condition the search has no feasible point"
script = "scripts/bruteforcers/short_programs/seam_shape.py (`bound`); operation scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim_table, table_keys, aim_targets)"
commit = "728a29a0"
verdict = "no in the space (a limit for 19,097 books, a search for 6 of 124 books from ring 1): q1–q4, 1–3 steps, outputs `item`, `sign` and fixed cuts"
result = "In the space of short programs no table of the step wrote f58r above 0.90: 19,097 of 19,221 books have a coverage ceiling below 0.90 for any step; the remaining 124 (all `…+thread1+sign` or `unit`, output from ring 1) the bounds do not exclude, for the 6 with the highest bare coverage the search found a table of at most 0.59–0.67 (without a step 0.55–0.64), 118 not searched. The search for the shape of the seam was therefore not run."
facts = ["I289"]
files = ["bound_run.txt"]
data_in_git = true
```

**Operation.** After every piece the position T (the place of the row at which the beak points; 68 places, four beak families as in `wheel_rules`) is set by a table: the key is the last unit of the piece (29 units of the universe, each its own gene, also `a`, `i`, `n`, `ch`, `sh`, `q`, `171'` and the bench), the value is one of the 68 places of the row, or "keep the position". The table is one for the VM (reading, writing of a plant) and for the coverage (`aim_targets`).

**Coverage ceiling** (19,221 books of item 7, the smaller of the pages f58r / f66r):

| ceiling ≥ | books | of them lower bound of the loss ≤ 0.2 |
|---|---|---|
| 0.81 | 126 | 96 |
| 0.90 | 124 | 96 |
| 0.95 | 115 | 95 |

**Coverage of f58r under a table** (6 books with a ceiling ≥ 0.90 and the highest bare coverage; a search, not a proof: one start, 1,500 tables, one pass of coordinate ascent, not converged):

| program | without a step | table | ceiling |
|---|---|---|---|
| `q1+find3+opposite+thread1+sign` | 0.641 | 0.673 | 0.993 |
| `q4+opposite+find4+thread1+sign` | 0.635 | 0.665 | 0.993 |
| `q1+find4+opposite+thread1+unit` | 0.630 | 0.660 | 0.957 |
| `q4+above+find4+thread1+sign` | 0.579 | 0.654 | 0.993 |
| `q3+find4+find3+thread1+sign` | 0.558 | 0.617 | 0.993 |
| `q3+find4+find3+thread1+unit` | 0.552 | 0.590 | 0.936 |

The step adds 3–8 points. The tables found keep the position at most units and aim only at a few of them.

**Loss of letters (an observation).** Programs from ring 1 with a ceiling ≥ 0.90 write in one position at most 14 of the 17 letters (the bound of the loss over any step and key is then 0.032). On plants of the shape of f58r with a random key they lose 0.23–0.33 (the best of 10 keys) to 0.42–0.49 (median) of the letters without a step and 0.31–0.47 / 0.38–0.53 with four random tables (a probe on `q4+opposite+find4+thread1+sign`, four families, outside the printout). The programs `sign` from rings 2–4 have a ceiling of 0.81 and under a step lose 0.21–0.29 (I288). That coverage and loss exclude each other for every key does not follow from this.

**What stays open.** A step driven by the text produces a seam of the strength of the book (I288). The shape of the seam can be searched only in a space of programs that write f58r (≥ 0.95). We do not have one yet. Of the 124 books from ring 1 that the bounds do not exclude (95 of them have a ceiling ≥ 0.95 and a lower bound of the loss ≤ 0.2), a table was searched for only 6, and unconverged; the remaining 118 were not searched. The code of the search (fitness = the weighted correlation of the log2 lift of the seam table of plants with the target, a check with a planted table and a null from dealt words) is in the script as `control`, for such a space.

**Limits:** only q1–q4, 1–3 steps, outputs `item`, `sign` and fixed cuts (without `any`, spans and longer programs); the table aims absolutely at a place of the row by the last unit of the piece (not a shift, not the whole piece, not a place on the wheel: the agent's choice); the coverage under a table is the result of a search for 6 books, not an upper bound; his reading of f58r, reading by the code before T139. That a coverage ceiling ≥ 0.90 is had by only 124 books from ring 1 could have been found out from the data of item 7 in advance, before the search was assigned.

**Files:** `bound_run.txt` (classes of Latin, ceiling against the bound of the loss, coverage under a table with the inputs of the tables).
