# 2026-11-04 short_programs_eiclocks

```toml
name = "short_programs_eiclocks"
date = 2026-11-04
what = "The e/i step by the reading hour (letter of the word, word, line with period 2 to 4, quadrant of the path; variants `opposite`, `i±1`, `e±1`) plugged into the short-program cracker as a VM2 register; practical test, margin of the truth, cost; wave 3 over f58r as job files with its own registration and floor."
question = "Does the cracker find a planted program with an e/i step by the hour readable on the screen among the families of the wave, without worsening the programs without a step, and how much does wave 3 over f58r cost?"
measure = "Readable = up to duplicates >= 0.85 and exactly >= 0.70 of the written letters, words in order (threshold from practical.py, unchanged). Margin = V of the true key minus V of the found one, the same reader. Cost = seconds per program on one x86 core, one thread."
null = "Margin: pieces dealt among the words by the same reader. The wave itself: the nulls of scoring.py (dealt, words, atoms), the same program, the same code."
control = "This is a check of the tool: 18 plants of ei_clock_practical.py (12 with a clock, 6 without a step) in the shape of f58r, Latin left out of the models, without scribe errors; the screen of wave 1 (before) and with the clock spaces (after) from the same run. It says nothing about the manuscript."
script = "scripts/bruteforcers/short_programs/short_programs_eiclock.py"
commit = "8b6f12ab"
verdict = "holds; the subset word and line with period 2 finished, on f58r nothing readable (weak, I279, 2026-11-05_short_programs_w3ei/)"
result = "With the clocks the planted program is readable in 1st place in 11 of 12, without them in 1 of 12; the twelfth (`opposite` by letter) is on the edge of the text: the true key reads exactly 0.702, the found one 0.696. Plants without a step before and after the same (5 of 6 in 1st place, the sixth unreadable even with the given program). Margin: with the clock the found key is readable in 5 of 6 (margin V −17.8 to +5.9), the reader without a step 0 of 6. Wave 3: 145 families, 902,894 programs, 7,315 jobs, ~7,315 core-hours in all; subsets from 349 core-hours; prepared, not enqueued."
facts = ["I271"]
files = ["practical_run.txt", "practical_rows.jsonl", "practical_plain_run.txt", "practical_plain_rows.jsonl", "practical_summary.txt", "reserve_eiclock_run.txt", "wave_cost_run.txt", "cost_run.txt", "trial/w3eifix_word2_ip1_0000.log", "trial/w3eistep_quarter_opp_0000.log", "trial/floor_trial_job.log", "trial/floor_trial_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, 4 Nov 2026)"
```

**What was done.** In wave 2 the e/i step had only the hour of the paragraph: the state was chosen at the start of the paragraph as a setting, so a program with a step was a book with settings twice and the straightener lost in the doubled space of tables (877 of 4,392 programs worse than without the step, I269). Here the state is a **VM2 reading register next to the setting**, not a free choice: the setting of the paragraph stays one and the state is shifted by the hour (`ei_step.ClockProgram`, name `<program>~<variant>@<hour>:<pattern>`, pattern 1 = varied, 0 = copied).

| hour | how it shifts | patterns | where |
|---|---|---|---|
| letter | counter of the letters of the word from its start | periods 2 / 3 / 4: 2 / 6 / 12 (without constant ones and without a repeated shorter one) | fixed quadrant, fixed cuts, next to the path |
| word | counter of words, free start of the paragraph | 1 / 2 / 3 (up to rotation) | the same |
| line | counter of lines, free start of the paragraph | 1 / 2 / 3 (up to rotation) | the same |
| quadrant | the quadrant the path stands on | 14 patterns over four quadrants, only those that change something in the base book | paths +1 / −1 / +2, driven paths |

On a fixed quadrant and a fixed cut the hour is read by the path reader over a book with two blocks (copied, varied); the quadrant hour is a book in which the quadrants of the pattern are varied; the hour next to the path is two registers (W of the path, E of the hour) over a book with eight blocks (`ei_step.ClockWalk`, the hook `reading.walk_blocks` in the reader and the straightener). All three read the same bits as the state machine `ei_step.compiled` (tests). A driven path has only the quadrant hour: a second register next to the move by piece is not built. All five variants over the list of wave 2 (`scripts/short_programs_w2.json`, only programs for which the variant changes the book).

**Practical test** (`ei_clock_practical.py`, threshold from `practical.py` unchanged; screen of wave 1 = fixed quadrant, paths +1 / −1 / +2 and driven, fixed cuts by thread; after = with the clock spaces, ordered by V; one run gives both):

| plant | before: readable in 1st place | after: readable in 1st place | program given |
|---|---|---|---|
| word, fixed quadrant (`i+1` 01, `i-1` 011, `e-1` 0001) | 1 of 3 | 3 of 3 | 3 of 3 |
| letter, fixed quadrant (`i+1` 01 valid draw; `opposite` 001 favourable) | 0 of 2 | 1 of 2 | 1 of 2 |
| line, fixed quadrant (`e+1` 01) | 0 of 1 | 1 of 1 | 1 of 1 |
| word, fixed cut `unit` (`i+1` 01) | 0 of 1 | 1 of 1 | 1 of 1 |
| quadrant of the path (`next.letter` `i+1` 0101, `next.word` `opposite` 0011) | 0 of 2 | 2 of 2 | 2 of 2 |
| register next to the path (`next.letter` `i+1` word 01, `next.word` `opposite` line 01) | 0 of 2 | 2 of 2 | 2 of 2 |
| quadrant of the driven path (`place.driven` `i+1` 0110) | 0 of 1 | 1 of 1 | 1 of 1 |
| **with a clock in all** | **1 of 12** | **11 of 12** | 11 of 12 |
| without a step (fixed quadrant 4, path 1, cut 1) | 5 of 6 | 5 of 6 | 5 of 6 |

Where it failed, by number: `q2+opposite+opposite2+below+item~opposite@letter:001` — even the true key reads exactly only 0.702 (up to duplicates 1.000: the pieces of the copy and of the item opposite coincide), the program given 1.000 / 0.696, under the threshold exactly by 0.004. With every program read whole (a live wave) it would be first (V −1,745.5 against −1,800.1 of the leading false one), the screen of the test dropped it at the sieve (39th of 384, 20 are kept). The plant `plain fixed val` (`q1+next2+thread4+item`, seed 11) is not read even by the given program (0.918 / 0.653) before and after, as in wave 2. On the plants without a step the programs with a clock appear below the true one (#2 to #4, for example `~e+1@letter:0001`, which changes almost nothing on the text), not above it. The only plant with a clock readable already before plugging in (`e-1` by word 0001, a sparse variant) was read by a program without a step: the copy reads 0.92 to 0.96 of the words there. A plant takes 1,180 to 2,326 s.

**Margin** (`reserve.py eiclock`; reader `copy` = program without a step, `clock` = with the plant's clock; on the plants without a step `clock` reads with the hour `i+1@word:01` or `i+1@quarter:0101`):

| plant | `copy`: found key | `clock`: found key | margin V `clock` |
|---|---|---|---|
| `i+1` by word 01, seeds 11 / 12 | 0.610 / 0.571; 0.816 / 0.779 | 0.998 / 0.932; 0.990 / 0.952 | +5.9; −6.5 |
| `e+1` by line 01 | 0.811 / 0.799 | 0.982 / 0.967 | +1.5 |
| `opposite` by letter 001 | 0.779 / 0.546 | 1.000 / 0.696 (true 1.000 / 0.702) | −4.5 |
| `i+1` quadrant of the path 0101 | 0.839 / 0.817 | 1.000 / 0.973 | 0.0 |
| `opposite` by line next to the path | 0.082 / 0.076 | 0.957 / 0.922 | −17.8 |
| without a step (3 plants) | 0.967; 0.998; 1.000 | 0.770; 0.622; 0.825 | |

With a clock readable 5 of 6, without a step 0 of 6. The margin V with a clock −17.8 to +5.9 bits: the straightener under the clock arrives at the true key (at `para` the space of tables was doubled, here it is not). A program with a clock is not a superset of the program without a step (the pattern forces a variation at its places), so on the text without a step it does not read: both are in the space and the program without a step wins there by 1,506 to 2,546 bits of V.

**Wave 3** (RemoteFox 4 Nov: "I'd do it backwards, but all of it"). On f58r, his reading, P-A, gap `letter`, nonsense filter. Entry point `short_programs_eiclock.py` with its own registration `a0e6853b…` (sha of itself and `scoring.score_program`); the registration of wave 1 `d38092bb…` and of wave 2 `795b9410…` unchanged (verified against their checkpoints). Family = kind × hour × period × variant (145), a job takes every N-th program of the family interleaved (`--part k --parts N`), names `short_programs_w3ei<kind>_<hour><period>_<v>_NNNN` (`fix`, `cut`, `step`, `drive`; `opp`, `ip1`, `im1`, `ep1`, `em1`). The quadrant-hour patterns kept per base are packed in `scripts/short_programs_w3ei.json`.

Cost (`cost_run.txt`; seconds per program by kind × hour from the sample `wave_cost_run.txt`, 8 cheap per family and 3 full readings per kind × hour, fixed × word and paths × quadrant from the measured jobs):

| kind | letter 2 / 3 / 4 | word 2 / 3 / 4 | line 2 / 3 / 4 | quadrant | total |
|---|---|---|---|---|---|
| fixed quadrant (s/program: 23.8 / 9.9 / 13.3) | 42 / 126 / 252 | 9 / 18 / 26 | 12 / 23 / 35 | | 543 h, 101,632 programs |
| fixed cuts (54.9 / 40.3 / 40.7) | 189 / 566 / 1,132 | 69 / 138 / 208 | 70 / 140 / 210 | | 2,720 h, 197,856 |
| paths +1 / −1 / +2 (17.5 / 19.3 / 39.8 / quadrant 33.7) | 112 / 336 / 672 | 62 / 124 / 185 | 127 / 255 / 382 | 1,413 | 3,668 h, 519,561 |
| driven paths (16.5) | | | | 384 | 384 h, 83,845 |
| total | 3,426 | 838 | 1,254 | 1,797 | **7,315 core-hours, 902,894 programs** |

Reasonable subsets (core-hours, all five variants): word and line with period 2 over all kinds (neighbouring words, babble) **349**; period 2 of all hours except the quadrant 691; the whole fixed quadrant 543; fixed quadrant and cuts, word and line of all periods 957; the quadrant hour 1,797; the register next to the path 2,255; periods 2 and 3 without the quadrant 2,416. The selection goes by grep on the job name (`grep -E '_(word|line)2_' data/short_programs_w3ei*_jobs.txt`).

Job files (a job ≈ 1 core-hour): `data/short_programs_w3eifix_jobs.txt` (542 lines), `w3eicut` (2,720), `w3eistep` (3,668), `w3eidrive` (385); 7,315 jobs.

**Jobs** (from the job files, locally, one thread, 3 processes ran concurrently on an x86 machine; time = the whole job with start):

| job | programs | passes the filter | full reading, mean | per program | job | peak memory |
|---|---|---|---|---|---|---|
| `w3eifix_word2_ip1_0000` (1 of 2) | 321 | 43 (0.134) | 72 s | 9.9 s | 3,182 s (0.88 h) | 143 MB |
| `w3eistep_quarter_opp_0000` (1 of 332) | 101 | 31 (0.307) | 108 s | 33.7 s | 3,404 s (0.95 h) | 167 MB |

The cost sample overstated fixed × word (13.1 s), paths × quadrant fits (35.7 s); the other kinds are from the sample and their jobs may take a third shorter or longer.

**Floor** (`short_programs_eiclock_floor.py`): like the floor of wave 2, family = family of wave 1 + variant@hour (`quarter · i+1@word2`, `walk by line · opposite@quarter`), at the reading the description of the pattern (`i+1 by the word: as copied varied`). It rejects a checkpoint of another registration. Verified on a trial run of 4 programs from the measured jobs (`trial/floor_trial_run.txt`): the value of the path read by floor agrees with the job record. Launch after the run: `short_programs_eiclock_floor.py 'checkpoints/short_programs_w3ei*.json' --dropped-names --gate --families`.

**The subset word and line with period 2 finished** (5 Nov ~7:00, 347 jobs): nothing readable on f58r, weak; 19 candidates by numbers and the best of 100 families read Latin nonsense, the best V (−8,478.5) under waves 1 to 3. The result in the subfolder [`2026-11-05_short_programs_w3ei/`](2026-11-05_short_programs_w3ei/README.md), FAKTA I279. The rest of the wave (~6,966 core-hours) did not run.

**Limits.** A test of the tool, it says nothing about the manuscript. Plants without scribe errors (there is no tolerance in the cracker, I261). The screen of the test is a cascade (coverage, a sieve on 30 words under the 8 settings that cover the most, 20 programs of the straightener); a live wave reads every program that passes the filter whole, so the result of the test is a lower bound. One plant per hour and kind, two plants of the quadrant of the path and two of the register. A driven path only with the quadrant hour. Costs outside the two measured families are from the sample of 8 + 3.

**Files.** `practical_run.txt` and `practical_rows.jsonl` (plants with a clock; the first line from the probe), `practical_plain_*` (without a step), `practical_summary.txt` (summary of both), `reserve_eiclock_run.txt`, `wave_cost_run.txt` (sample), `cost_run.txt` (cost by family), `trial/` (logs of the measured jobs, trial run of floor).
