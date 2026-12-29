# 2026-11-06 seam_autokey

```toml
name = "seam_autokey"
date = 2026-11-06
what = "The seam as a fingerprint of the autokey (item 7 of the thread plan of the wheel): after every written piece the beak of the turning disc is aimed at what was just written (RemoteFox 4 Nov: \"turn the wheel after each sign you write\", \"I just want to copy where which beak points … optically\"). Two readings: at the same sign of the row (`aim`, 8 variants) and at the place where the written piece lies on the wheel (`place`). VM operation `wheel_rules` (one table for the reading, the writing of the plant and the coverage); step 0 coverage of f58r and f66r, step 1 the seam table of the plant against the manuscript (I145)."
question = "Do short programs with this step write the words of f58r and f66r at all (without filler the true program must write almost every word)? And does a step driven by the text produce a seam, and is its shape closer to the manuscript than without the step and with a random step?"
measure = "Step 0: the share of the words of the page that the program writes with a state: the beak family and the start free per paragraph, a word is written when some segmentation into pieces passes through the positions (a piece written in a position, the position after the piece by the step), the position is carried to the next word, an unwritten word releases it (an upper bound of every reading, the order of letters aside); by the same code the bare program (the position fixed per paragraph) and the ceiling (any position at every piece). Step 1: the mutual information of the first unit of a word by the last unit of the previous one (neighbouring words in a line, both longer than one glyph) minus the mean of 20 dealings of the words in the line (the measure of I145), units of the wheel with the family `a` as one unit; shape = the correlation of log2 lift with the manuscript on cells with ≥ 5 pairs in both, the share of the strong seams of the book (lift ≥ 2 on ≥ 20 pairs) that the plant raises to ≥ 1.5."
null = "Step 0 none: without filler the coverage is a necessary condition (I283, I285). Step 1: a plant of the same program without the step and with a random step (`aim:random`: the position after the piece drawn once per cell of the book among the live positions, the same for the turning, blind to the written sign); a dealing of the words in the line."
control = "A plant written by the VM under the step by the best program (shape of the page, Latin in 17 classes, without filler) is covered by the same measure 1.000 clean and 0.96–0.99 with 4 % of scribe errors, at both readings and both pages; the VM reads the plant under the step whole; the bare program = `reading.Coverage` (tests)."
script = "scripts/bruteforcers/short_programs/seam_autokey.py; operation scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim, aim_targets, piece_places)"
commit = "0226a1c1"
verdict = "no in the space: q1–q4, 1–3 steps (P-A), outputs `item`, `sign` and 34 fixed cuts, a beak on the same sign of the row (8 variants) and on the place of the piece on the wheel"
result = "The step does not write f58r or f66r: at best 0.45–0.48 / 0.55 of words (row sign) and 0.58 / 0.58 (place of the piece), less than the same program without the step (0.65 / 0.65), the plant 1.00. A second reason: even the plant loses 21–29 % of the letters of Latin, because the beak jumps to a position where the letter has no piece; a scribe without filler would not use such a mechanism. The step produces a seam (+0.11 to +0.21 bits above the null, without the step −0.03 to −0.01, a random step +0.03 to +0.04; the book +0.17), but not the shape of the manuscript: the correlation of lift with the book −0.21 to +0.01, the strong seams of the book are held no better than without the step."
facts = ["I288"]
files = ["coverage_summary_run.txt", "coverage_place_summary_run.txt", "seam_run.txt", "seam_place_run.txt", "coverage_part0_run.txt", "coverage_part1_run.txt", "coverage_place_part0_run.txt", "coverage_place_part1_run.txt"]
data_in_git = true
```

**Operation.** After every piece the position T changes (the place of the row at which the beak points, 68 places in four beak families as in `wheel_rules`). `aim` = the beak at the same sign as was written, on the row: the sign is the last unit of the piece (`last`) or the last unit of the piece that is on the row (`lastrow`), a bench `[X]` is X, a unit outside the row (`a`, `i`, `n`, `ch`, `sh`, `q`, `171'`) leaves the position. The copy of the sign (the row has it 4×, `f` and `p` 2×) is chosen by `ahead` (the first forward), `back` (the first backward), `near` (the nearer), `same` (in the same quadrant, otherwise the nearer). `place` (wheel agent 6 Nov, his "optically" literally) = the beak at the place where the thread met the written piece on the output ring, seen from the row (the nearest place of the row): on a static ring an absolute aiming, on a turning disc a turn by the distance of the piece from the beak. The last three axes were chosen by the agent, RemoteFox did not determine them.

**Step 0, coverage** (his reading; f58r 373 words, f66r 287; 19,221 different books of 107,368 programs; `gap none`):

| | f58r median / max | f66r median / max |
|---|---|---|
| `aim`, 8 variants | 0.080 / 0.45–0.48 | 0.052 / 0.55 |
| `place` | 0.078 / 0.576 | 0.052 / 0.578 |
| the same program without the step | 0.056 / 0.649 | 0.042 / 0.652 |
| ceiling (any position at every piece) | 0.118 / 1.000 | 0.091 / 0.993 |
| check: a plant of the best program, clean / 4 % of errors | 1.000 / 0.96–0.99 | 1.000 / 0.96–0.98 |
| letters of Latin that the plant loses | 0.21–0.25 | 0.25–0.29 |

By groups of outputs: `item` at most 0.20 / 0.21, `sign` 0.48 / 0.55 (`place` 0.58 / 0.58), cuts 0.46 / 0.53 (`place` 0.52 / 0.54). The best programs: `q1+next2+above+thread3+sign` (f58r, `same`), `q1+above+below+below+sign` (f66r), `q3+below+opposite+bench2+sign` (f58r, `place`). The ceiling 1.000 is only the freedom (any turn for every piece), not a hypothesis.

**Step 1, seam** (the 3 best programs of each reading, 12 plants each of the shape of f58r with 4 % of errors, ~3,400 pairs per way; bits above the null, correlation of log2 lift with the book, strong seams of the book that the plant holds):

| | step | without the step | random step |
|---|---|---|---|
| `aim` (`same`, `ahead`, `near`) | +0.18 / +0.21 / +0.21; −0.14 / −0.19 / +0.01; 2 / 1 / 3 of 11 | −0.01 / −0.01 / −0.03; +0.32 / +0.03 / +0.02; 3 / 3 / 1 | +0.03 / +0.03 / +0.03; 0.00 / −0.08 / +0.13; 1 / 1 / 0 |
| `place` | +0.17 / +0.11 / +0.13; −0.16 / −0.21 / −0.16; 0 / 0 / 1 of 9 | −0.02 / −0.03 / −0.02; +0.04 / +0.02 / −0.02; 0 / 1 / 1 of 11 | +0.04 / +0.03 / +0.03; +0.08 / +0.13 / −0.06; 1 / 0 / 1 |

The manuscript, hands 1–3: 27,430 pairs, 0.202 bits, null 0.030, above the null +0.172; the strongest `-s>aiin` 8.9×, `-air>al` 5.3×, `-o>r` 4.6×, `-ar>ain`, `-ar>am`, `-r>aiin`, `-ar>al`, `-ar>ar`. f58r + f66r alone: 566 pairs, +0.077, not enough for a shape. The strongest seams of the plants with the step are different (`-k>s`, `-f>o`, `-172>l`, `-[f]>l`, `-l>e`).

**What follows.** The prediction holds: a step driven by the text produces a seam at the strength of the manuscript, without the step and with a random step it does not. A seam as a trace of the state of the wheel is thus possible. But this step does not write the script (the coverage is below the bare program) and loses a quarter of the letters. The shape of the seam is determined by the book of the program, not by Latin, and it does not agree with the book of the manuscript. Step 2 (plant, nulls, wave) was therefore not done.

**Limits:** only q1–q4 with 1–3 steps and the outputs `item`, `sign`, fixed cuts (without `any`, spans and autokeys with a searched table, I278); the beak points at a sign that is on the row (`a`, `i`, `n`, `ch`, `sh` leave the position), or at a cell of the thread (not at the middle of an item); the coverage is an upper bound with a free letter and choice; step 1 on plants of the shape of f58r, only three programs per reading; the reading by the code before the switch of `sh`/`ch` to wheel signs (T139), as for items 1 and 2; his reading of f58r and f66r.

**Files:** `coverage_summary_run.txt` and `coverage_place_summary_run.txt` (step 0, summary and plants), `seam_run.txt` and `seam_place_run.txt` (step 1), `coverage_*part*_run.txt` (headers of the runs); the rows by books `coverage*_part*.jsonl` (12 and 4.7 MB) are not in git, they are produced again by a run per the docstring.
