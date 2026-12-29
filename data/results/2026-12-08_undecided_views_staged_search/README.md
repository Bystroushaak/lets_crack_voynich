# 2026-12-08 undecided_views_staged_search

```toml
name = "undecided_views_staged_search"
date = 2026-12-08
what = "The undecided views of the readers from 5 and 7 Dec (I419, I421, I422, I423, I428: plant not read) again, with the key search replaced (finding I431): the same plant, the same reader, the same nulls and batteries, only the search from a hot start. Inventory, a sample with the score of the found key against the planted one, the gate of unlocked views, own registration, the manuscript once"
question = "Were those cells undecided because of a weak search, or because of the limit (too little text, too many classes)? And does the manuscript read under the views that become decidable with the new search, above all on the section f57r + f66r (+ f88v)?"
measure = "plant: letters read back on the held-out part, score of the found key against the score of the planted one on the training part (bits per letter; negative difference = the search did not find the key, positive = limit of the text or of the score); plant and manuscript: C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on the held-out part"
null = "nulls of the axes of the ready-made readers by the same code, 20 draws each, every draw with its own search (the same, replaced): `line`, `adjust`, `r2_order`, for rings `matched`"
control = "plant of the same view in every unit under two search seeds; the old search with seed 1 returns the stored share of letters read back of the ready-made result in 33 cells of the sample out of 35 (the same plant; two cells of I422 of hand 3 differ); trial part on the pool = local row; registration before the manuscript as own files with fingerprints"
script = "workbench/b0/2026-12-08_hledani/staged_gate.py (replacement of the search staged_common.py, reader adapters staged_readers.py, inventory inventory.py, sample staged_sample.py, section with f66r staged_special.py and staged_stretch.py, registration by parts staged_scope.py, parts for the pool staged_pool.py)"
commit = "see git log"
verdict = "no: of the 125 undecided views I422 / I423 / I428, 36 are decidable after the swap of the search (all I428: A 3, B 14, C 6, Q 2, R 9, S 2; 12, 6 and 3 pages of hand 2 and hand 3) and none reads; the section with f66r is decided for the first time (reader I422 with an anchor from the wheel, learn f57r + f88v, read f66r: 3 cells) and does not read. 89 views remain undecided: 61 do not return the key (free anchor I422 and B `k2s8` by search, the rest by the limit of the text or undetermined), 11 return the key and the plant does not pass the nulls (6 of them on 87 letters of f57r), 17 are views of I423 that did not move. I419, I421 and I423 are by sample a limit, not a search"
result = "manuscript, 36 views, 144 cells (unit × seed): C and E above all 20 draws of all nulls in 0 of 144; C of the manuscript −4.07 to −5.16, E 0.33 to 0.51 (nulls C −3.95 to −5.18, E 0.31 to 0.63; plants of the same views C −3.11 to −3.58, E 0.67 to 0.85, read back 0.91 to 1.00). Section with f66r: C −4.22 to −4.69, E 0.39 to 0.52, above `line` at most 19 of 20 in C and 19 in E, never both (plant C −3.18 to −3.30). Search: the two stages from I431 unlock many-to-one keys over the wheel signs, the additive key unlocks direct hot annealing, on a short section the two stages do harm"
facts = ["I432", "I433", "I434"]
files = ["inventory_run.txt", "sample_I419_run.txt", "sample_I421_run.txt", "sample_I422_run.txt", "sample_I423_run.txt", "sample_I428_run.txt", "sample_I428_addition_run.txt", "plant.jsonl", "gate_run.txt", "registration.json", "registration_b_s.json", "manuscript.jsonl", "verdict_run.txt", "verdict_b_s_run.txt", "stretch_run.txt", "special_plant_run.txt", "registration_special.json", "special_manuscript_run.txt", "special_show_tall_run.txt"]
data_in_git = true
filled = "builder (branch hledani_1208), 8 Dec 2026"
```

**Where the assignment came from.** A question following from finding I431 (a search with an annealing start of 6 bits does not find the planted key although it has a better score): does this concern the undecided cells of older readers? It is not RemoteFox's thesis. The readers themselves are hypotheses of the outer reader and a picture from `remotefox/remotefox_otoceni_a_uprava.md`, section 7; their origin is in their results.

**Result:** no, and divided by cause. Of the 125 undecided views of I422, I423 and I428, 36 became decidable by replacing the search (the plant read in both hands under both seeds against all nulls of the axis), all of them in I428, and the manuscript does not read under any (0 of 144 cells). The section with f66r, about which no reader has said anything so far, is decided in the split "train on f57r + f88v, read f66r": the reader reads a plant of the same shape, the manuscript not (0 of 3 cells). The remaining undecided cells are not one thing: for I419, I421, I423 and on short sections it is a limit of the text or of the measure (the found key has a better score than the planted one, or the key returns whole and the battery lacks length), for the free anchor of I422 and B `k2s8` it is a search that none of the three variants unlocks.

**Limits:** only views that were undecided; the views that the gates of 5 and 7 Dec recognized were not run again (their "no" stands on a search that found the plant). Latin only. The readers, plants, nulls and batteries are ready-made modules without change, so their limits still hold (one key per section, stem N4, first reading of the word from `box.sources`). The probe does not have the score of the planted key for I421 and I423 (the stream changes with the phase and with the setting of the section) and for family Q it is only approximate (the planted table is not always among the searched ones: `consistent` 0.74). The sample is 35 plants of 353 unread; I419, I421, I423 and the free anchor of I422 stand only on it and on the first round of the gate. The second seed changes only the search, not the plant or the draws of the nulls. The estimate of the needed length of the section is from one reader (additive key with an anchor from the wheel). The rows of the gate were computed by the pool, the short sections by this machine.

## Inventory: what was unread and what it was searched with

`inventory_run.txt` (`inventory.py`), from `plant*.jsonl`, `gate.jsonl` and `probe.jsonl` of five results; a plant is read when C and E stand above all 20 draws of every null that ran for it. "Read back" is the share of held-out letters read as the planted ones; key found = read back ≥ 0.9.

| result | search | unread plants | of which key found | where |
|---|---|---|---|---|
| I419 homophonic classes | `many_to_one.search`, 48 and 64 symbols | 97 of 157 | 6 | axis `class` at all lengths (read back 0.00 to 0.34); axis `drop` on 6 and 3 pages (0.17 to 0.92; training 399 to 778 letters); f57r + f66r (0.00 to 0.35; training 119 to 289, held out 20 to 87) |
| I421 edits in groups | `many_to_one.search`, 16 to 64 symbols, once per phase | 53 of 645 | 31 | languages: 24, all read back 1.00 (the Latin battery does not read them); `k4ending` 10 (digit given by the stem); axis with skipped words 18 (read back 0.00 to 0.97); plant with 5 % errors 1 |
| I422 anchor + shift | `additive_key.search` (first stage `many_to_one.search` over all classes) | 37 of 114 | 4 | free anchor: 12 pages 16 (429 to 802 searched numbers, 811 to 1,380 classes, read back 0.32 to 0.69), 6 and 3 pages 12 (read back 0.19 to 0.59); anchor from the wheel on 12 pages 3 (another language, one axis); f57r + f66r with an anchor from the wheel 6 (24 to 55 numbers, 175 to 192 classes on 289 words, read back 0.21 to 1.00) |
| I423 setting per section | `additive_key.search` inside the search for the setting | 33 of 75 | 5 | shift per paragraphs / lines 12 (read back 0.05 to 0.09), regimes 5, f57r + f66r + f88v 9 (read back 0.04 to 0.22), crossed plants 7 |
| I428 anchor across words | B, S, A: `additive_key.search`; C, Q, R: `many_to_one.search` over the wheel signs for 96 tables | 133 of 422 | 7 | B / S with the anchor sum 28 on 12 pages (read back 0.05 to 0.48); B / S with the first anchor 12; A 3, C 10, Q 24, R 9 on 12 pages (read back 0.01 to 0.97); shorter sections 31; f57r + f66r 16 (held out 24 to 87 units) |

The undecided views (length × axis, plant unread in at least one unit) of I422, I423 and I428 together number 125 (17 + 17 + 91); for I428 this matches the registrations (41 + 50).

## Three searches and what each can do (a finding about the measure, next to I431)

`staged_common.py` puts a different function under the names `many_to_one.search` and `additive_key.search` for the duration of one reading; the old sources do not change.

- **`old`**: the search of the ready-made readers (annealing start 6 bits). With seed 1 it returns the stored share of letters read back in 33 cells of the sample of 35; two cells of I422 of hand 3 differ (12 pages `sum free` 0.384 against the stored 0.438, 6 pages `sum near` 0.242 against 0.186).
- **`staged`** (I431): `many_to_one_groups.staged_search` with one group, start 300 bits, end 0.1, triple the temperatures; for the additive key as the first stage (free letters of the classes), then `fitted` and the output, as `wheel_search` from I430 composes them.
- **`direct`** (new here): the additive key annealed directly from a random key from 300 bits (`Stream.climb`), without the stage of free letters; the many-to-one key as `staged`.

When which one helps (`sample_*_run.txt`; letters read back old / two stages / direct; in parentheses the score of the found minus the planted one in bits per letter):

| key | example | read back | what it says |
|---|---|---|---|
| many-to-one over the wheel signs, tens of symbols seen a hundred times (I428 C, R) | C by `e`, hand 3, 12 pages | 0.54 / 1.00 / 1.00 (−0.84 → 0.00) | the old search froze; two stages find the planted key exactly |
| additive key with a given anchor, few numbers (28 to 65), a thousand classes seen once or twice (I428 B, S with the anchor sum) | B `k3sum` sum, hand 2 | 0.11 / 0.09 / 0.98 (−1.28 → +0.01) | the free letters of the classes say nothing here, so two stages do not help; direct annealing finds the key |
| the same, family A (runs on the anchor) | A `digits_e`, hand 2 | 0.06 / 0.98 / 0.98 (−0.92 → +0.02) | both help |
| additive key on a short section (289 words, 190 classes) | I422 `sum near tall`, f57r + f66r | 1.00 / 0.00 to 0.14 / 0.92 to 1.00 | two stages **do harm** here (the first stage gives random letters and `fitted` fits the key to them); `sum near first` 0.48 / 0.22 to 0.33 / 0.98 |
| additive key with a free anchor, hundreds of numbers (I422) | hand 2 `whole near`, 12 pages | 0.67 / 0.69 / 0.37 to 0.45 (−0.10 to −0.14) | the found key is below the planted one in all three: a search, and none of them unlocks it |
| many-to-one, 48 and 64 word classes (I419) | hand 3, 3 pages | 0.18 / 0.13 to 0.14 (+0.39 to +0.49) | the found key is ABOVE the planted one already with the old search: a limit of the text, not the search |

The rule that follows: the stage of free letters makes sense only when the class is seen many times in the training; where there are few key numbers and many classes, the search goes straight in the key numbers. A hot start (300 bits) is needed by both paths.

## Sample: search, or limit

35 unread plants (`staged_sample.py`), under three searches and two seeds. Reading the score: found key below the planted one = the key is in the text and the search did not find it; above the planted one = the text does not determine the planted key (another key fits it better) and no search will return it.

| result | cells | what happened |
|---|---|---|
| I419 | 7 | nothing: in all seven the found key is above the planted one already with the old search (+0.08 to +2.0). Axis `class`, 3 and 6 pages, f57r + f66r are a limit. Hand 2 on 3 pages returns the key from 0.92 and the battery does not read it (149 letters) |
| I421 | 3 | nothing: axis with skipped words 0.42 → 0.36 to 0.49; 0.24 → 0.29 to 0.31; 0.00 → 0.00. The languages returned from 1.00 already before (limit of the Latin battery) |
| I422 | 8 | the free anchor does not unlock: on 12 pages a search (found below planted, −0.05 to −0.29; for hand 3 `whole free` direct annealing finds a better score with a different key, +0.04), on 6 and 3 pages a limit (+0.03 to +0.27). f57r + f66r with an anchor from the wheel: the key is found by direct annealing |
| I423 | 6 | nothing: read back 0.05 to 0.17 under all three searches (shift per lines, `whole near`, regime M = 4, 6 pages, f57r + f66r + f88v). The probe does not have the score of the planted one here; it is not the search for the key, it is the search for the setting of sections that locks up |
| I428 | 11 | unlocks: C and R by two stages (0.54 → 1.00; 0.31 → 1.00), A (0.06 → 0.98), B and S with the anchor sum by direct annealing (0.11 → 0.98; 0.10 → 0.98), Q partly (0.06 → 0.57 to 0.60). Does not unlock B `k2s8` (64 symbols, −0.9) and B on 6 pages (−0.5): a search that even direct annealing cannot handle. B, S, A on f57r + f66r: a limit (found above planted, 24 to 81 units) |

## Gate: what is decidable after the replacement of the search

`gate_run.txt` (`staged_gate.py table`), search `direct`, seeds 1 and 2. Rounds: text; `line` when the key returned (read back ≥ 0.9) in every cell of the view under both seeds; the other nulls of the axis when every cell stands above all draws of `line`. Unlocked view = every cell read (C and E above all 20 draws of every null) under both seeds.

| reader, family | undecided views | unlocked | key returns, plant below a null | key does not return |
|---|---|---|---|---|
| I428 A (run on the anchor) | 12 | 3 | 1 (3 pages, below `line`) | 8 |
| I428 B (anchor + group) | 29 | 14 | 1 (3 pages, below `line`) | 14 |
| I428 C (ring) | 12 | 6 | 3 (12 pages `ending last` and 3 pages `prefix` below another null; f57r + f66r below `line`) | 3 |
| I428 Q (ring + quarter) | 17 | 2 | 1 (3 pages, below another null) | 14 |
| I428 R (ring, corrected plant) | 12 | 9 | 2 (f57r + f66r, below `line`) | 1 |
| I428 S (pairs every other word) | 9 | 2 | 0 | 7 |
| I422 | 17 | 0 | 3 (f57r + f66r, below `line`) | 14 (12, 6 and 3 pages 11, `whole near` on f57r + f66r 3) |
| I423 | 17 | 0 | (1: `regime2` on 6 pages returns the key from 0.94 to 1.00, the nulls did not run) | 12; 4 views did not finish the first round |

The unlocked views have plants with read back 0.91 to 1.00, C −3.11 to −3.58 and E 0.67 to 0.85. I422 and I423 did not run further after the first round (by the sample a limit or a search that the replacement does not solve); four views of I423 and one with a found key are therefore kept as they were left. The views where the key does not return are not decided by that: for Q (14) and for B / S with the first anchor and `k2s8` the found key is partly below the planted one (search), partly above it (limit), by cells in `gate_run.txt` (`key` / `planted`).

**Registration.** Two, both after the gate and before the first run on the manuscript, own files with fingerprints of 31 files and of the reading layer: `registration.json` (sha256 `5ad3ebf4…`, families A, C, Q, R: 20 views) and `registration_b_s.json` (sha256 `620c75fb…`, families B, S: 16 views). The reading rule as for the original results and in addition both seeds: C and E above all 20 draws of every null of the axis, in every unit of the view. The builder's prediction before both runs: no view reads (it is not written in the registration files).

**Manuscript** (`verdict_run.txt`, `verdict_b_s_run.txt`, `manuscript.jsonl`): **no, 0 of 20 and 0 of 16 views.** None of the 144 cells (unit × seed) is read.

| family | cells | C of the manuscript | E of the manuscript | C of the null | cells with C above all 20 draws of `line` | upper median of the draws of `line` below C / E |
|---|---|---|---|---|---|---|
| A | 12 | −4.20 to −4.79 | 0.38 to 0.50 | −4.04 to −4.90 | 1 | 14 / 10 |
| B | 56 | −4.71 to −5.16 | 0.34 to 0.47 | −4.53 to −5.18 | 1 | 7 / 9 |
| C | 24 | −4.07 to −4.81 | 0.35 to 0.51 | −3.99 to −4.91 | 2 | 15 / 11 |
| Q | 8 | −4.46 to −4.80 | 0.33 to 0.44 | −4.39 to −4.97 | 1 | 14 / 15 |
| R | 36 | −4.13 to −4.79 | 0.35 to 0.51 | −3.95 to −4.89 | 8 | 15 / 12 |
| S | 8 | −4.78 to −5.06 | 0.37 to 0.43 | −4.77 to −5.18 | 1 | 5 / 9 |

The manuscript lies within the nulls and a bit and more below the plants of the same views. R stands in C above all draws of `line` in 8 of 36 cells, but against `adjust` only in 2 and against `matched` in 1 (upper median 9 and 8 draws): what is there is carried by the word order in the line together with the edit on the stem, not by the wheel.

**Cost:** the rows of the gate and of the manuscript together 210 core-hours (plant 112, manuscript 98, x86 and aarch64), plus about 15 core-hours of parts whose output was cut off or doubled; the short sections and the section with f66r locally about 4 hours of one core.

## f57r + f66r (+ f88v): the key is found, the text is not enough; with the reversed split the plant reads and the manuscript does not

**Split as so far (train on f66r, read f57r), 22 undecided views.** The key now returns whole (read back 0.92 to 1.00 under both seeds) in six: I422 `sum near` with anchor `first`, `last`, `tall`; I428 C by ending; R by `e` and by ending. None of them reads the plant: 87 held-out letters give C above 16 to 20 of 20 draws of `line` and E only above 6 to 18 (C −3.56 to −3.66, E 0.51 to 0.60). The remaining 16 do not return the key and the found key has a score above the planted one or at it (B, S: 24 to 41 units; A: 69 to 81; `whole near`: 80 to 87): a limit of the text. The power of the probe on 87 letters is therefore not enough and none of those views went to the manuscript.

**How much text would be enough** (`stretch_run.txt`, `staged_stretch.py`): the same plant on a section placed k times in a row (same pages, same words as the stock, a longer Latin text), axes `sum near tall` and `sum near first`, only the null `line` (at 6× `first` ran only with seed 1, at 8× only `tall`):

| section | held-out letters | C | E | above `line` (C / E of 20), seeds 1 and 2 |
|---|---|---|---|---|
| 1× | 87 | −3.57 | 0.56 | 19 to 20 / 11 to 14 |
| 2× | 174 | −3.24 | 0.71 | 20 / 20 |
| 3× | 261 | −3.18 | 0.82 | 20 / 20 |
| 4× | 348 | −3.20 to −3.23 | 0.79 | 20 / 20 |
| 6× | 522 | −3.26 | 0.78 | 20 / 20 |
| 8× | 696 | −3.22 | 0.81 | 20 / 20 |

Double is enough: between 87 and 174 held-out letters.

**Other splits of the same section with f88v** (`special_plant_run.txt`, `staged_special.py`; reader I422 `sum near`, anchor from the wheel; the reader trains on the 1st and 3rd page of the unit and reads the 2nd):

| split | training / held out (letters) | plant: read back | plant: C, E | plant above the nulls (C / E of 20) | plant |
|---|---|---|---|---|---|
| train on f57r + f88v, read f66r | 218 / 286 to 289 | 0.84 (`tall`), 0.97 (`first`, `last`) | −3.18 to −3.30; 0.83 to 0.92 | `line` 20 / 20, `adjust` 20 / 20, `r2_order` 20 / 20, both seeds, all three anchors | read |
| train on f66r, read f88v | 289 / 131 | 0.20 to 1.00 | −3.65 to −3.92; 0.51 to 0.59 | `line` 17 to 20 / 14 to 20; `adjust` 19 / 10 | unread |
| train on f66r + f57r, read f88v | 376 / 131 | 1.00 | −3.65; 0.59 | `line` 20 / 16 to 20; `adjust` 13 to 18 / 12 | unread |
| train on f66r + f88v, read f57r | 420 / 86 to 87 | 1.00 | −3.35 to −3.57; 0.56 to 0.69 | `line` 18 to 20 / 12 to 20; `adjust` 20 / 18 (`last`) | unread |

A key learned and read on the same pages is not here (it is not a held-out reading). The split with 131 held-out letters (f88v) is still below the edge, with 286 (f66r) above it with a margin: the plant stands above all 20 draws of all three nulls under both seeds for all three anchors.

**Registration and manuscript.** `registration_special.json` (sha256 `86128134…`), written after the plants and before the manuscript, with fingerprints of the files and of the reading layer: cell = split × anchor rule, and only a cell with a plant read under both seeds goes to the manuscript, so three (train on f57r + f88v, read f66r; `first`, `last`, `tall`). The split stands in place of two hands of longer sections; it is a different choice of training pages, not a different text. The builder's prediction before the run: no (it is not written in the registration).

`special_manuscript_run.txt`, 287 held-out letters of f66r, key from 218 words of f57r + f88v:

| anchor | seed | C | E | above `line` (C / E of 20) |
|---|---|---|---|---|
| `first` | 1 / 2 | −4.69 / −4.48 | 0.43 / 0.39 | 1 / 7; 11 / 3 |
| `last` | 1 / 2 | −4.24 / −4.22 | 0.47 / 0.47 | 16 / 13; 18 / 16 |
| `tall` | 1 / 2 | −4.40 / −4.60 | 0.40 / 0.52 | 19 / 1; 4 / 19 |

**Verdict by the registration: no, 0 of 3 cells.** None passes even the null `line` (the other nulls were therefore not run); C of the manuscript −4.22 to −4.69 lies a bit below a plant of the same shape (−3.18 to −3.30) and among the draws of its own null. It is not close anywhere: the best cell (`last`) has C above 16 and 18 draws of 20 and E above 13 and 16. It is the first reading of the section with f66r that is decided: the reader reads a plant of the same shape and length, the manuscript not. It holds for the rule "word = one letter at a place of the row (place of the stem anchor + sum of the shifts of the prefix, the count of `e` and the ending within ±1)", one key for f57r + f88v and f66r.

**Demonstration** (`special_show_tall_run.txt`): every line of f66r (held-out page) and f57r (training page, read with the key that was searched on it) word by word: stem, edit, place on the row, letter of the key, letter of the solver, next to it the letter of the key from draw 0 of the null `line`. Across the paragraph boundary on f57r (l. 5 / 6) the key gives `soc` / `usetirost` (solver `icn` / `sieoilcio`; null `oca` / `uolisopin`), just as formless as the column of the null. The marginal words of f66r (`qor` and others) are not in the lines, the reader reads only the text of the paragraphs; the block boundaries lie between the listed lines.

## Where it breaks

- **Length, not the search, holds f57r + f66r.** With the key found whole, the edge of the battery is between 87 and 174 held-out letters (131 is not enough, 286 is). f66r as the held-out page (289 words) crosses the edge; f57r (87) and f88v (131) as held-out do not.
- **The free letters of the classes are the weak point of the additive key.** `additive_key.search` begins with a free many-to-one key over all classes; where there are a thousand classes and each is seen once or twice, that stage carries noise and the rest only fits to it. Hence B / S with the anchor sum (17 × more classes than with the first anchor) were wholly undecided and direct annealing unlocks them.
- **The free anchor (I422) stays locked by the search** on 12 pages (found key below the planted one under all three searches) and by the limit on shorter sections.
- **I419 and I423 are not a matter of the key search**: for I419 the text does not determine the planted key (48 to 64 classes out of hundreds, the rest of the words drop out or merge), for I423 it is the search for the setting of sections that locks up.

> ?? The builder's hypothesis, not measured: the edge of the battery (between 87 and 174 held-out letters for a Latin plant) is a property of the measure, not of the section, and can be bypassed without more text just by replacing the held-out page with a longer one. Then f66r is the only page of the section on which anything can be decided, and every reader with a key of tens of numbers (anchor from the wheel) should go to the split "train on f57r + f88v, read f66r"; readers with a key of hundreds of numbers do not learn from 218 words and the section stays a limit for them.

## What awaits a decision

- Whether the split "train on f57r + f88v, read f66r" should become the standard shape of the section for further readers (C, R by ring and the readers of I430 do not have it; here only the reader I422 with an anchor from the wheel ran).
- Whether `direct` (direct annealing of the additive key from a hot start) should go into `box.battery.additive_key` as a component with a test; here it is composed in the probe from its public functions.
- Whether a stronger search should be looked for the free anchor of I422 and B `k2s8` (the only classes where the found key is below the planted one even after the replacement).

**Files:** `inventory_run.txt` (unread plants of five results), `sample_*_run.txt` (sample under three searches), `plant.jsonl` and `gate_run.txt` (gate), `registration.json`, `registration_b_s.json` (registration before the manuscript with fingerprints), `manuscript.jsonl`, `verdict_run.txt`, `verdict_b_s_run.txt`, `stretch_run.txt` (section k times), `special_plant_run.txt`, `registration_special.json`, `special_manuscript_run.txt`, `special_show_tall_run.txt` (section with f88v).
