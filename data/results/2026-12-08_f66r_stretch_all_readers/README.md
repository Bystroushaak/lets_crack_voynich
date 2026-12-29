# 2026-12-08 f66r_stretch_all_readers

```toml
name = "f66r_stretch_all_readers"
date = 2026-12-08
what = "The section f57r + f66r + f88v in the split that passed the gate on 8 Dec (learn f57r + f88v, 218 words; read the held-out f66r, 289 words), under all readers of the last days with a key of tens of numbers: I428 (ring on the ray of the anchor C / R, run on the anchor A, anchor + digits of edits B / S), I430 (two letters per word, two free maps), I423 (setting per section: paragraphs of f57r and f88v, blocks of f66r), I421 (a letter from the edits of 2 to 4 words). Alongside the second split (learn f66r, read f57r + f88v) and the anchor taken differently: `-eody` merged with `-edy`, `e` is not an anchor sign, `ch` / `sh` with their own place"
question = "Which readers can decide a section where the text itself shows the switch `-eody` / `-edy`, when the held-out side is f66r, and does the manuscript read under them? Where the plant does not pass: is it the search or a limit, and how much text would suffice?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on the held-out side; for the plant also the share of letters back and the score of the found key against the planted one on the training part (bits per letter; found below planted = search, otherwise limit)"
null = "nulls of the axis of the finished reader by the same code, 20 draws each, every draw searched anew: `line`, `adjust`, `r2_order`, for rings `matched`, for I430 `halves`, for I423 `sections` and `signs`, for I421 `stem` and `line`"
control = "plant of the same axis written as the original probe of the reader writes it, on the same split, under two search seeds; strength probe against `line`, then the other nulls; registration by families before the manuscript (8 files on the first split, 3 on the second) with fingerprints of files and of the reading layer; a trial piece on the pool against a local line; the text line of every registered cell of the manuscript recomputed locally"
script = "workbench/b0/2026-12-08_usek66/stretch_gate.py (units stretch_units.py, families stretch_families.py, an extra family and an exception stretch_more.py, pieces for the pool stretch_pool.py, demo stretch_show.py, summary stretch_summary.py)"
commit = "see git log"
verdict = "no: the gate passed on the first split 49 cells (ring C 3, R 6, R with merged `-eody` 6, R without anchor `e` 14, run A 2, I423 with a given setting 6, I421 2; plus 10 repetitions of reader R under another cell name) and on the second 8 (C 1, R 4, A 3) and the manuscript does not read under any. Undecided: B, S and I430 entirely, I423 with a searched shift and searched regime (the home of the section hypothesis) and most axes of A and I421: the plant does not come back from 218 words"
result = "manuscript, first split: C −4.75 to −3.61, E 0.34 to 0.61; draws of the first null C −4.76 to −3.41, E 0.25 to 0.68; plants of the same cells C −3.84 to −3.13, E 0.63 to 0.92. C and E above all 20 draws of the first null in 1 of 98 pairs cell × seed (C: ring by `e`, anchor `last`, seed 2; under seed 1 19 / 13 and under the null `matched` 16 / 19), median of draws below C / E 10 / 8. Regime given by the share of `-eody` (`any`): plant read on the merged text and without anchor `e`, manuscript C −4.52 to −4.59 against plant −3.23 to −3.84. Anchor `e`: 18.1% of the words of f57r + f66r under `first`, 11.2% under `tall`"
facts = ["I436", "I437"]
files = ["gate_run.txt", "gate_learn_f66r_run.txt", "laid_x2_run.txt", "laid_x3_run.txt", "summary_run.txt", "plant.jsonl", "manuscript.jsonl", "manuscript_here_C_e_last.jsonl", "prediction.txt", "registration_C.json", "registration_R.json", "registration_A.json", "registration_grouped.json", "registration_section.json", "registration_R-anchor.json", "registration_section-anchor.json", "registration_R-noe.json", "registration_C_learn_f66r.json", "registration_R_learn_f66r.json", "registration_A_learn_f66r.json", "verdict_run.txt", "verdict_more_run.txt", "verdict_learn_f66r_run.txt", "texts_run.txt", "texts_second_run.txt", "texts_section_run.txt", "texts_noe_run.txt", "texts_learn_f66r_run.txt", "trial_run.txt", "show_C_e_last_run.txt", "show_C_e_tall_run.txt", "show_R_e_tall_run.txt", "show_R_merge_e_tall_run.txt", "show_R_noe_e_tall_run.txt", "show_A_digits_e_line_2_tall_run.txt", "show_section_merge_o_any_run.txt", "show_grouped_k2s4_paragraph_run.txt"]
data_in_git = true
filled = "builder (branch usek66_1208), 8 Dec 2026"
```

**Where the assignment came from.** It follows `2026-12-08_undecided_views_staged_search`: there the split "learn f57r + f88v, read f66r" became decidable for the first time and a single reader (I422) ran on it. Here the other readers go onto the same split. It is not RemoteFox's thesis; the readers are hypotheses of the outer reader and the picture from `remotefox/remotefox_otoceni_a_uprava.md`, section 7. The axes with the anchor taken differently were added by the oversight of the outer reader during the work, before the first registration.

**Result:** ne. The section is in this split decidable for the ring readers, two axes of the run on the anchor, I423 with a given setting of the section and two axes of I421; the manuscript does not read under any of the 49 cells of the first split or under any of the 8 of the second. A searched shift and a searched regime per section (I423), B, S and I430 are not learned from 218 training words even on the plant and stay undecided.

**Limits:** Latin only. The readers, plants, nulls and battery are finished modules unchanged (one key per section, stem N4, first reading of the word from `box.sources`, RemoteFox's reading of f66r). The search is replaced as in `hledani` (`direct`), for I430 its own. The draws of the nulls and exceptionally also the search come out differently on another machine (below), so "20 of 20" holds for the machine that computed the line. A second seed changes only the search; for I430 also the draws. Families with the anchor taken differently ran only on the first split. The laying of the section is a check of the tool on selected axes, not a text of the manuscript. The probe does not have the score of the planted key for I423.

## Split and anchor

- **First split** (`f57r+f88v>f66r`): f57r and f88v are learned (218 words), f66r is read (289 words; the readers read the text of paragraphs, not the margin words). **Second** (`f66r>f57r+f88v`): f66r is learned, f57r + f88v is read as one held-out side (218 words).
- **I423**: a section is a paragraph of f57r and f88v (2 and 3) and a block of f66r (15, lines at a margin word); the split is by sides, so the reader looks up the setting of all 15 blocks of f66r itself with the key frozen.
- **Regime given by the share of `-eody`** (axis `o_regime` of reader I423, two tables of shifts): of the words of a section ending in `e d y` or `e o d y` the share of those with `o`; `any` at least one, `third` at least a third (added here), `half` at least half. On f57r 13 of 13 and 0 of 11, on f66r `qor` 7 of 8, `rary` 0 of 5, `sals` 0 of 4.
- **Anchor.** The inserted `o` moves the anchor of the stem: `cheody` has the stem `ch e o y` and falls on `e` (place 16 of the row, counted from 1), `chedy` has the stem `ch y` and falls on `y` (place 15). Anchor `e`: 18.1% of the words of f57r + f66r under `first`, 11.2% under `tall`, 0.3% under `last` (with f88v 18.7%, 13.0%, 0.2%). That is why alongside: a text with merged `-eody` (`merge`), `e` is not an anchor sign (`noe`: 66 → 0 words with anchor `e` under `tall`), `ch` / `sh` with their own searched place (`own`: 66 → 4).

> !! **Finding about the tool:** `spoj_more.read` passes the family R into `spoj_common.read_ringed` through `ring_axis()` (`workbench/b0/2026-12-07_spoj/spoj_more.py`, l. 537 and 554), which drops the field `variant`; the anchor variant `own` / `noe` for R is used only by the plant (l. 679). Reader Q uses it (l. 486), A and S too. Retroactively it does not concern the result `2026-12-07_anchor_over_words`: R ran there with a variant only as `cut` (done in the text), `own` / `noe` only for Q and A / S. Here the cells `R-anchor` with `own` / `noe` are therefore not a new axis but reader R under another cell name (other draws of nulls); the axis "`e` is not an anchor" for rings is carried by the family `R-noe`, where the variant is in the text (stem without `e`).

## Gate: what is learned from 218 words

`gate_run.txt`, `summary_run.txt`. Cell = axis of a reader on the split; READ = C and E of the plant above all 20 draws of each null of the axis under both seeds. "Did not come back" = below half the letters back under at least one seed; for those the parenthesis gives how many times the found key is below the planted one by more than 0.02 bits (search) and how many times not (limit).

| family | cells | READ | below another null | below `line` | did not come back (search / limit) | READ: back, C, E |
|---|---|---|---|---|---|---|
| C ring (I428) | 9 | 3 | 2 | 2 | 2 (0 / 2) | 0.68 to 0.99; −3.57 to −3.31; 0.65 to 0.81 |
| R ring, corrected plant | 9 | 6 | 2 | 0 | 1 (1 / 0) | 0.65 to 1.00; −3.29 to −3.19; 0.84 to 0.92 |
| A run on the anchor | 48 | 2 | 2 | 4 | 40 (7 / 21; 12 without score) | 0.90 to 0.96; −3.52 to −3.38; 0.75 to 0.81 |
| B anchor + digits of k words | 36 | 0 | 0 | 0 | 36 (0 / 36) | |
| S pairs one word apart | 18 | 0 | 0 | 0 | 18 (0 / 10; 8 without score) | |
| I430 two letters, two maps | 32 | 0 | 0 | 0 | 32 (0 / 32) | |
| I423 setting per section | 33 | 1 | 4 | 2 | 26 (without score) | 0.94; −3.23; 0.86 |
| I421 edits in groups | 60 | 2 | 0 | 2 | 56 (3 / 53) | 0.74 to 0.83; −3.45 to −3.13; 0.68 to 0.83 |
| `R-anchor` (R, `own` / `noe` / merged text) | 45 | 16 | 6 | 2 | 21 (0 / 21) | 0.77 to 1.00; −3.41 to −3.18; 0.78 to 0.92 |
| `R-noe` (R, stem without `e`) | 18 | 14 | 3 | 0 | 1 (0 / 1) | 0.68 to 0.98; −3.35 to −3.18; 0.75 to 0.92 |
| `A-anchor`, `S-anchor`, `B-merge` | 20, 10, 4 | 0 | 0 | 1 | 19, 10, 4 (8 / 25) | |
| `section-anchor` (I423, text `merge` / `noe` / `own`) | 48 | 5 | 2 | 2 | 39 (without score) | 0.56 to 0.99; −3.84 to −3.23; 0.63 to 0.86 |

Second split (`gate_learn_f66r_run.txt`; eight original families): READ C 1, R 4, A 3; B, S, I430, I423 and I421 nothing (I423: 5 cells below `line`, 2 below another null, 26 did not come back).

- **Rings are learned from 218 words**, because the key is many-to-one over tens of signs of the wheel and every sign is seen many times in training. Among the 9 axes of R `e last` and `ending last` do not pass (below `adjust`) and one does not come back.
- **I423 (the home of the section hypothesis).** A searched shift per section does not come back (anchor `tall`: back 0.06 to 0.08; setting of the training sections hit from 0.39, of the held-out blocks from 0.00 to 0.07; anchors `first` and `last`: back 0.06 to 0.09, training sections from 0.40 and 0.58, held-out blocks from 0.00 to 0.06), a searched regime M = 2 neither (anchor `tall`: back 0.12 to 0.18; setting 0.79 to 1.00 / 0.36 to 0.74; over three anchors back 0.10 to 0.18), M = 3, 4 and a sign from the first word (`sign_shift`, `sign_regime`) neither. Only a GIVEN setting passes: a shift given by the place of the margin / first word (`sign_place`: anchor `first` on the text as it is; `tall` and `first` on the merged one; `tall` without anchor `e`) and a regime given by the share of `-eody` `any`, but that only on a text with merged `-eody` (anchor `tall`) and with an anchor without `e` (anchor `first`); on the text as it is `any` stands below the null `signs` (19 of 20 in C) and `half` below `line`.
- **One cell of I423 is carried as unread by hand** (`stretch_more.py`, `NOT_READ`): the machine of the probe returned the key under both seeds (back 0.97), three machines of the gate under seed 2 from 0.10 and the plant under `adjust` 7 / 14.
- **B, S, I430:** the found key has a score above the planted one or at it: a limit of the text, not of the search. A word class is seen once or twice in 218 words.

## How much text would suffice

`laid_x2_run.txt`, `laid_x3_run.txt`, the end of `summary_run.txt`: the same plant on a section laid K times (pages f57r, f66r, f88v, f66r one after another; the training text K times, the held-out 2 K times), only the strength probe against `line`, selected axes. "Above `line`" = C and E above all 20 draws under both seeds (in the outputs the state `in progress`: further nulls were not run here).

| axis | 1× (218 words) | 2× (436) | 3× (654) |
|---|---|---|---|
| B `k2s4`, sum of anchors | back 0.01 / 0.09 (limit) | 0.18 / 0.06 (search) | 0.98 / 0.98, above `line` |
| B `k3sum`, sum of anchors | 0.07 / 0.12 | 0.10 / 0.07 | 0.07 / 0.11 (search) |
| S `k2s4`, sum of anchors | 0.08 / 0.04 | 0.31 / 0.12 (search) | 0.14 / 1.00 |
| A `first`, line, one stream | 0.25 / 0.15 | 0.59 / 0.82, above `line` | 0.95 / 0.95, above `line` |
| I430 `stem`, `head_p1`, `head_p2`, `mask`, `stem` + `merge` | 0.10 to 0.62 (limit) | 0.11 to 0.48 (limit) | 0.10 to 0.60 (limit) |
| I423 searched shift | 0.06 / 0.08 | 0.07 / 0.08 | 0.08 / 0.10 |
| I423 searched regime M = 2 | 0.12 / 0.18 | 1.00 / 0.83, above `line` | 0.67 / 0.17 |
| I423 regime given by `-eody` `half` | 0.58 / 0.62, below `line` | 0.90 / 0.90, above `line` | 1.00 / 1.00, above `line` |
| I423 regime given by `-eody` `third` | 0.13 / 0.54 | 0.23 / 0.87 | 0.99 / 0.99, above `line` |
| I421 `k2s4`, line | 0.55 / 0.96, below `line` | 1.00 / 1.00, above `line` | 1.00 / 1.00, above `line` |
| I421 `k2s6`, line | 0.21 / 0.02 | 0.76 / 0.57, above `line` | 0.98 / 0.98, above `line` |
| I421 `k3sum`, line | 0.00 / 0.00 | 0.00 / 0.00 | 0.58 / 0.44 |

Two to three times the training text (440 to 650 words) unlocks B `k2s4`, A, the regime given by a half and a third of `-eody` and I421 with pairs. I430 and a searched shift per section do not unlock even with three times: for I430 the text does not determine the planted key (limit), for the shift the search of the settings of sections locks up (0.14 to 0.21 of training sections hit), not the length.

## Manuscript

Registrations by families, each after the gate of its family and before its run on the manuscript (`registration_*.json`, with fingerprints of files and of the reading layer; predictions in `prediction.txt`: ne). Rule: C and E above all 20 draws of each null of the axis under both seeds. Under one seed a null is not run after the one above which the text does not stand, so for most cells there is only `line` (for I421 `stem`).

`verdict_run.txt`, `verdict_more_run.txt`, `verdict_learn_f66r_run.txt`: **ne, 0 of 49 and 0 of 8.**

| family (first split) | cells | C of the manuscript | E of the manuscript | pairs cell × seed with C / E above all 20 draws of the first null | C of the plant |
|---|---|---|---|---|---|
| C | 3 | −4.49 to −3.95 | 0.34 to 0.60 | 1 / 1 of 6 | −3.57 to −3.31 |
| R | 6 | −4.43 to −4.04 | 0.35 to 0.50 | 0 / 1 of 12 | −3.29 to −3.19 |
| R, merged text (6 cells `R-anchor`) | 6 | −4.40 to −4.04 | 0.34 to 0.56 | 1 / 1 of 12 | −3.23 to −3.19 |
| R under another cell name (10 cells `R-anchor`) | 10 | −4.38 to −3.93 | 0.35 to 0.58 | 2 / 0 of 20 | −3.41 to −3.18 |
| `R-noe` | 14 | −4.44 to −3.97 | 0.35 to 0.58 | 2 / 0 of 28 | −3.35 to −3.18 |
| A | 2 | −4.09 to −3.97 | 0.39 to 0.53 | 0 / 0 of 4 | −3.52 to −3.38 |
| I423, shift given by the place of a sign | 1 | −4.62 to −4.53 | 0.35 to 0.39 | 0 / 0 of 2 | −3.23 |
| I423 on text `merge` / `noe` | 5 | −4.75 to −4.47 | 0.34 to 0.51 | 0 / 1 of 10 | −3.84 to −3.23 |
| I421 | 2 | −4.29 to −3.61 | 0.47 to 0.61 | 0 / 0 of 4 | −3.45 to −3.13 |

Second split: C −4.37 to −3.80, E 0.36 to 0.55 (plants −3.65 to −3.30); C above all 20 draws of `line` in 1 of 16 pairs, E in 1, both in none.

The manuscript lies among the draws of its own nulls and 0.37 to 1.48 bits below the plant of the same cell and the same seed (below half a bit only the tightest cell of C and both cells of A under seed 1; on the second split by 0.32 to 1.07). Merging `-eody`, an anchor without `e` or an own place of `ch` / `sh` change nothing in it. Regime given by the share of `-eody` (I423, `any`): on the merged text C −4.52 / −4.56, E 0.43 / 0.51, above `line` 12 / 8 and 12 / 19 of 20; without anchor `e` C −4.59 / −4.55, above `line` 10 / 18 and 12 / 7.

**The tightest place: ring by the number of `e`, anchor `last`.** Cell C: seed 2 stands above all 20 draws of `line` (C −3.95, E 0.60), above all 20 of `adjust` and `r2_order` and below `matched` (16 / 19); seed 1 has `line` 19 / 13. According to the registration ne. A local recomputation of the whole cell gave the same (`manuscript_here_C_e_last.jsonl`). The same reader under other cell names (other draws): `line` in C / E 18 / 7 and 19 / 12; 13 / 19 and 19 / 7; 13 / 19 and 20 / 12; on the merged text 20 / 13 and 18 / 7; 20 / 8 and 19 / 14; with the stem without `e` 20 / 18 and 15 / 5, merged 20 / 14 and 17 / 6 (that is what the prediction before the run of `R-noe` said). So C stands at the upper edge of `line` almost every time (13 to 20, in 12 of 16 runs 18 to 20), E does not, and the null `matched` (the wheel replaced by other rings of the same shape) evens it out: what is there is not carried by the f57v wheel.

**Machines.** Trial piece (`trial_run.txt`): the texts are the same, 2 of 40 draws of `line` differ (C by 0.02 and 0.09). The lines were therefore computed by the pool and the text line of every registered cell of the manuscript is recomputed locally (`texts_*_run.txt`): of 86 lines computed by the pool 83 came out the same and 3 differently (C by 0.003 to 0.007, E by 0.004 to 0.09). No difference changes the verdict. The manuscript of the family `R-noe` (28 lines of text) was computed entirely by this machine: pieces sent to the pool did not come back within an hour. For plants the text differed on a new computation on another machine for one cell (both lines), also in whether the search found the key (above).

## Demo

`show_*_run.txt` (`stretch_show.py`): f66r l. 50 to 56 across the blocks `rary | sals | qor` (held-out side) and f57r l. 5 and 6 across the paragraph boundary (TRAINING side: the key was searched on it), word by word; `key` the letter of the reader, `solver` after relabelling by the battery solver, `null` draw 0 of the null `line`, below it the plant of the same cell on the same line. The letters are classes, not a claim that `a` is a.

`show_R_merge_e_tall_run.txt` (R, ring by `e`, anchor `tall`, merged text), f66r.54, block `qor`:

```
  word        stem        edit        place  takes                 key  solver  null
  qokeeody    ky          qo/2/dy         7  ring 2 sign k         l    e       n
  qokeody     ky          qo/1/dy         7  ring 1 sign ar        u    i       t
  qokeody     ky          qo/1/dy         7  ring 1 sign ar        u    i       t
  qokar       kar         qo/0/-          7  ring 4 sign aiin      r    s       i
  sheky       sheky       -/1/y           7  ring 1 sign ar        u    i       t
  qokeeody    ky          qo/2/dy         7  ring 2 sign k         l    e       n
  okedy       ky          o/1/dy          7  ring 1 sign ar        u    i       t
  kodary      kodary      -/0/y           7  ring 4 sign aiin      r    s       i
  key:    luurulur      solver: eiisieis      null: nttitnti
  plant words:  tedy choeey shocfhey chedy cfhol qocthedy sholfosdaiin dol
  plant key:    ideirest
```

Eight words of the line have the anchor at one place of the row (`k`, place 7), so the letter is determined only by the number of `e`: `2 1 1 0 1 2 1 0` reads `l u u r u l u r`. The plant on the same line writes `ideirest` (from "fidei restamen"). Across the boundaries of the blocks `rary | sals | qor` or across the boundary of paragraphs f57r 5 / 6 the column `key` does not differ from the column `null` more than elsewhere; for I423 (`show_section_merge_o_any_run.txt`) the blocks `rary` and `sals` get table 0 and `qor` table 1 and the first lines of the blocks read `gcugunogt | liilru.ai | ouutnoue` (solver `citctusci | ennemt.an | sttiuste`), likewise without a shape. The tightest cell (`show_C_e_last_run.txt`) reads the same lines `eus.siiei`, `aumasuase`, `siimcitsi`, `isiscciest`, `ussasusi` (solver `sci.iuusu`, `rclricris`, `iuulaueiu`, `uiuiaausie`, `ciiriciu`).

## Where it breaks

- **The section is decidable only for readers who need to see tens of classes many times** (rings), or for whom the setting is given. A searched setting of a section, that is what a section with the switch `-eody` / `-edy` is to show, is not learned from five training sections (2 paragraphs of f57r, 3 of f88v) even on the plant, and laying the text does not solve it.
- **The regime given by `-eody` is decidable only under `any`** and only when the inserted `o` does not move the anchor (merged text or anchor without `e`): on the text as it is the plant falls below the null `signs`. `half` and `third` want 2× to 3× as much text, because on the training side only a single section has the table "without `o`" (the second paragraph of f57r, 46 words).
- **The only place where the manuscript stands at the upper edge of the nulls is the ring by the number of `e` with anchor `last`**, and only in C. It survives `line`, `adjust` and `r2_order` and does not survive `matched`: the order of the counts of `e` in the lines of f66r has a structure that the nulls of line and stem do not have, and the wheel is not needed for it.
- **The measure is not repeatable between machines** in individual draws of nulls and exceptionally in the search; cells at the edge (19 to 20 of 20) therefore cannot be read from one run.

> ?? Hypothesis of the builder, not measured, from the break at the ring by `e`: the number of `e` of a word on f66r is not a digit of the text but a counter of position in the track of the block. The line `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` has on one anchor the counts `2 1 1 0 1 2 1 0`: twice it drops from 2 to 0 and returns. If this holds, then (a) the number of `e` depends on the order of the word from the margin word of the block and from the beginning of the line, (b) a null that keeps the order of the words in the line and shuffles only lines between blocks does not lower C of that reader, and (c) the reader should take `e` as a setting (a step of the wheel between words), not as a choice of the ring. A test in place: a table number of `e` × order of the word in the line on the 15 blocks of f66r against the draws of `line`; then the same unchanged on f57r and f88v.

## Awaiting decision

- Whether `ring_axis` in `spoj_more.py` should be fixed in a new module of readers (the old file is in the fingerprints of the registration of the addendum of I428 and does not change).
- Whether the battery should get a fixed resolution of ties and the search a fixed order of operations, so that a line comes out the same on every machine; until then cells at the edge should be recomputed on one machine.
- Whether the search of the settings of sections (I423, searched shift) is worth a stronger search: it is the only axis where the section is the home of the hypothesis and the plant does not come back even with three times the text.
- Whether the families with the anchor taken differently should be run also on the second split and on 12 pages of hand 2 and 3 (there `merge` moves the anchor of 0% and 0.6% of the words).

**Cost:** stored lines 38 core-hours (plants 33.5, manuscript 4.7, of which 1.3 locally; x86_64 and aarch64) and about 8 core-hours of repeated texts and pieces that fell, doubled or finished only after the local computation; locally about 4 hours of one core (trials, manuscript `R-noe`, check of texts, demos).

**Files:** `gate_run.txt` and `gate_learn_f66r_run.txt` (gate of both splits, cell by cell), `laid_x2_run.txt`, `laid_x3_run.txt` (section laid 2× and 3×), `summary_run.txt` (tables), `plant.jsonl`, `manuscript.jsonl`, `manuscript_here_C_e_last.jsonl` (local recomputation of the tightest cell), `prediction.txt`, `registration_*.json` (11 registrations), `verdict_*_run.txt`, `texts_*_run.txt` (text lines of the manuscript recomputed locally), `trial_run.txt` (trial piece on two machines), `show_*_run.txt` (demos).

**How to run it:** from `data/`, paths and `PYTHONPATH` in the docstring of `stretch_gate.py`; the families `R-noe` and `section` on the first split through `stretch_more.py` (their registration carries its fingerprint too).
