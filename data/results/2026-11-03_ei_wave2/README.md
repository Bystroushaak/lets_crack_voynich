# 2026-11-03 ei_wave2

```toml
name = "ei_wave2"
date = 2026-11-03
what = "The e/i step with a state per paragraph (`opposite`, `i+1`, `i-1`, `e+1`) wired into the cracker of short programs; practical test before and after the wiring, reserve, cost; wave 2 over f58r (`opposite`, `i+1`, `i-1`) as job files with their own registration and floor."
question = "Does the cracker find a planted program with an e/i step per paragraph legibly on the screen when it knows the step, and how much does wave 2 over f58r cost?"
measure = "Legibly = except for duplicates >= 0.85 and exactly >= 0.70 of the written letters, words in order (threshold from practical.py). Reserve = V of the true key minus V of the found one, the same reader. Cost = seconds per program on one x86 core, one thread."
null = "Reserve: pieces dealt among the words by the same reader. The wave itself: nulls of scoring.py (dealt, words, atoms), the same program, the same code."
control = "This is a check of the tool: 17 plants of practical.py --wave 2 (10 with a step, 1 without a draw, 6 without a step) in the shape of f58r, Latin left out of the models, without scribe errors; before the wiring (--search none) and after it. It says nothing about the manuscript."
script = "scripts/bruteforcers/short_programs/short_programs_ei.py"
commit = "ab525d81"
verdict = "holds"
result = "With the step the planted program is legible in 1st place 10 of 10, without the wiring of the step 3 of 10; plants without a step 5 of 6 in 1st place before and after. Reserve: the found key legible when read without the step 2 of 8, with variants as a free choice 7 of 8, with a state per paragraph 8 of 8. Wave 2 (`opposite`, `i+1`, `i-1`): 140 jobs, ~141 core-hours by the measured jobs (the cost sample said ~101), prepared, not scheduled."
facts = ["I267"]
files = ["practical_before_run.txt", "practical_before_rows.jsonl", "practical_after_run.txt", "practical_after_rows.jsonl", "practical_probe_run.txt", "practical_probe_rows.jsonl", "reserve_ei_run.txt", "reserve_ei_weak_run.txt", "wave_cost_run.txt", "trial/w2fix_ip1_0000.log", "trial/w2cut_ip1_0000.log", "trial/w2step_opp_0000.log", "trial/floor_trial_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, 3 Nov 2026)"
```

**What was done.** The e/i step (`scripts/bruteforcers/short_programs/ei_step.py`) changes a copied piece by a state: `opposite` = the item opposite across the centre, `i+1` / `i-1` = the run of `i` after `a` one longer / shorter, `e+1` / `e-1` the same for the last run of `e`. In wave 2 there is only the clock of the paragraph: the state is chosen at the beginning of a paragraph as its setting, so a program with a step is a book with settings twice, once copied and once varied (`ei_step.ParaProgram`, name `<program>~<variant>@para`). The reader, the straightener, the cascade and the plant take it as an ordinary book; `cascade.py` and `straighten.py` were not changed. A variant that changes no cell of the book that the copy writes is not listed: that program is in wave 1.

**Practical test** (`practical.py --wave 2`, one screen across all families of wave 2 ordered by V; "before" = search without variants, `--search none`):

| plant | before: legibly in 1st place | after: legibly in 1st place |
|---|---|---|
| with a step (`opposite` 3, `i+1` 4, `i-1` 2, `e+1` 1; fixed quadrant, path, fixed cut) | 3 of 10 | 10 of 10 |
| `opposite` on a fixed cut | without a draw | without a draw |
| without a step (fixed quadrant, path, cut) | 5 of 6 | 5 of 6 |

The full reading of the true program is legible in all 10 even before the wiring (the screen of the test is a cascade, only the 2 best by the quick one get the full reading; the real wave reads in full every program that passes the filter).

**Reserve** (`reserve.py ei`, 8 plants with a step: 4 variants × 2 seeds; reader `copy` = program without a step, `free` = variants as a free choice of place in every cell, `para` = state per paragraph): the found key legible 2 of 8 / 7 of 8 / 8 of 8. On 8 plants without a step `para` gives the same numbers as `copy`, except `i-1` with seed 1 (the found key 3 bits elsewhere, legible in both). `reserve_ei_weak_run.txt` is an earlier run of the same on weaker programs of the plant (the true key returns 0.38 / 0.20 when read with `copy`), the main one is `reserve_ei_run.txt`.

**Wave 2** (controller 3 Nov: `opposite` and `i±1` per paragraph; `e+1`, `e-1` not yet). On f58r, his reading, P-A, gap `letter`, nonsense filter. The entry point `short_programs_ei.py` has its own registration (sha of itself and `scoring.score_program`); `short_programs.py`, its registration (`d38092bb…`, the same in `main` and in this branch) and the floor of wave 1 were not changed. The list of programs is packed in `scripts/short_programs_w2.json` (all five variants), a job takes every N-th program of its family in an interleaved way (`--part k --parts N`).

| family | job name | `opposite` | `i+1` | `i-1` |
|---|---|---|---|---|
| fixed quadrant, whole items | `short_programs_w2fix_<v>_NNNN` | 422 programs, 2 jobs, 2.1 h | 642, 2, 2.2 h | 445, 1, 0.8 h |
| fixed cuts by thread, fixed quadrant | `short_programs_w2cut_<v>_NNNN` | 697, 13, 13.5 h | 1,522, 25, 25.0 h | 984, 17, 16.7 h |
| paths +1 / −1 / +2 per letter, word, line | `short_programs_w2step_<v>_NNNN` | 2,394, 33, 33.2 h | 1,926, 8, 8.3 h | 1,494, 13, 13.2 h |
| driven paths | `short_programs_w2drive_<v>_NNNN` | 1,330, 17, 17.1 h | 1,070, 5, 4.8 h | 830, 4, 4.0 h |
| total | | 65.9 h | 40.3 h | 34.7 h |

In total 140 jobs, 140.9 core-hours (x86, one thread). `<v>` = `opp`, `ip1`, `im1` (`ep1`, `em1` for the later `e±1`, the list has them). Job files `data/short_programs_w2fix_jobs.txt` (5 lines), `w2cut` (55), `w2step` (54), `w2drive` (26).

**Jobs** (measured locally from the job files, one thread, three processes concurrently on one x86 machine; time = the whole job with startup; the division of jobs was then by the cost sample):

| job | programs | passes the filter | full reading, mean | per program | job | peak memory |
|---|---|---|---|---|---|---|
| `w2fix_ip1_0000` (1 of 3) | 214 | 29 (0.136) | 85 s | 12.5 s | 2,683 s (0.75 h) | 193 MB |
| `w2cut_ip1_0000` (1 of 20) | 77 | 52 (0.675) | 86 s | 58.3 s | 4,493 s (1.25 h) | 185 MB |
| `w2step_opp_0000` (1 of 18) | 133 | 45 (0.338) | 142 s | 49.4 s | 6,578 s (1.83 h) | 169 MB |

The cost sample (`wave_cost_run.txt`, 10 programs per family) underestimated the full reading (fixed 107 s, cuts 57 s, paths 123 s) and the share that passes (`i±1` on a fixed quadrant 0 of 10; the cheap stage over the whole family: `i+1` 0.131, `i-1` 0.065; paths `opposite` 0.20 against 0.34). The table of seconds in `short_programs_ei.py` therefore takes the full reading from the measured jobs (driven paths 129 × 142 / 123 = 149 s) and the shares from the measurement where there is one, elsewhere from the sample; by it there are 140 jobs instead of 107.

**Floor** (`short_programs_ei_floor.py`): like the floor of wave 1 (order by V, ~50 best, Latin text of paragraph 1 over the words of f58r in the wheel alphabet, assignment sign → letter, words in `q-` under each, dropped programs by families and reasons, `--dropped-names` by name); family = family of wave 1 + variant (`walk by letter · opposite`, `quarter · unit · i+1`), at every paragraph the state (`as copied` / variant). A checkpoint of another registration is refused (wave 1 too). Verified on a fresh trial run of 12 programs from all four families (`trial/floor_trial_run.txt`): the value of the path read by the floor agrees with the record of the job. Launch after the wave finishes: `short_programs_ei_floor.py 'checkpoints/short_programs_w2*.json' --dropped-names --gate`.

**Limits.** A test of the tool, it says nothing about the manuscript. Plants without scribe errors; the tolerance of scribe errors in the cracker is not wired in (I261). Only the clock of the paragraph; letter, word, line and quadrant as clocks of the step are not in the wave. A program with a step whose best reading leaves all paragraphs `as copied` is a reading of its program without a step from wave 1 (in the trial run there are such). The pass shares for unmeasured families are from a sample of 10, jobs of those families may take twice as long or shorter. `e±1` is in the list, not in the job files; `jobs --kind … --variations e+1,e-1` adds them without a change of code, under the same registration.

**Files.** `practical_*` (test before / after, probe), `reserve_ei*_run.txt`, `wave_cost_run.txt` (cost sample), `trial/` (logs of the measured jobs, trial run of the floor and its checkpoints).
