# 2026-11-03 short_programs_walks

```toml
name = "short_programs_walks"
date = 2026-11-03
what = "Short programs with a state by quadrants (the quadrant of the row shifts during writing) and reading through cuts; practical gate: is the planted text legible in what the cracker shows?"
question = "Does the cracker, without knowing the program, key and setting, find the planted text legibly on the screen, for a fixed quadrant, for paths by quadrants and for cuts, clean and with scribe errors?"
measure = "Legibly = except for duplicates >= 0.85 and exactly >= 0.70 of the written letters, words in order (threshold in the header of the printout before the run). Screen = order by V (bits of the best path), place of the first legible program."
null = "None for the gate; reserve: pieces dealt among the words by the same reader (reserve_run.txt)."
control = "This is a check: 54 plants (fixed quadrant, paths by quadrants, cuts; favourable and valid draws; clean and with 4 % errors and F 0.1), Latin left out of the models, shape of f58r. Round trip for 17 shapes of paths in the tests."
script = "scripts/bruteforcers/short_programs/practical.py"
commit = "15151475"
verdict = "partly"
result = "Clean text is read where the text allows: fixed favourable 5/5 in 1st place, valid 2/5, a fixed cut as output 3/3, paths by quadrants 6/15, while the true program is first on the screen in 15/15. With scribe errors 0/30, not even the true key reads (words with a foreign sign are not read). Free cuts across the thread 0/3: a false key has 14 to 72 bits more than the truth."
facts = ["I259", "I260", "I261", "I262"]
files = ["practical_run.txt", "practical_rows.jsonl", "practical_final_run.txt", "practical_final_rows.jsonl", "reserve_run.txt", "false_programs_run.txt", "wave_cost_run.txt", "aims_run.txt", "list_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, 3 Nov 2026)"
```

**What was done.** The cracker was given a plant and did not know the program, key or setting. It searched three spaces: 1,519 programs with a fixed quadrant, 336 bases × paths by quadrants up to period 3 (from the beginning of a word or line up to period 2) and `any` in its own table. On every plant a program given with an unknown key and the true key also run separately, to show what the text allows at all. The main run went over the code `f556af85` (before P-A and the aim axis); the check over the final code (`15151475`, 8 plants) is in `practical_final_*`.

**Result** (summary from `practical_rows.jsonl`; "full reading" = the true program read in full, as the real wave does it):

| plant | legible on the screen | full reading | true key legible | correct of the read words |
|---|---|---|---|---|
| fixed, favourable | 5/5, place 1 | 5/5 | 5/5 | 0.992 |
| fixed, valid | 2/5, places 3, 4 | 2/5 | 5/5 | 0.870 |
| fixed cut as output | 3/3, place 1 | 3/3 | 3/3 | 0.987 |
| cuts across the thread | 0/3 | 0/3 | 0/3 | 0.269 |
| path, favourable | 2/5, place 1 | 2/5 | 4/5 | 0.787 |
| path, valid | 3/5, place 1 | 2/5 | 3/5 | 0.793 |
| path, `thread4` (loss 0.24 to 0.34) | 1/5, place 1 | 1/5 | 5/5 | 0.666 |
| everything with scribe errors | 0/30 | 0/30 | 0/30 | 0.64 to 0.98 |

**Limits.** The failures are mostly a limit of the text: the found key has more bits than the true one. A stronger search (4 attempts, 2,400 steps) did not push any of the 8 plants over the threshold. The cascade of the test gives the full reading to only two programs, the real wave to all. False programs of the whole space are estimated only on a sample of 240, where there was none; that excludes roughly more than 1.25 % of the space, nothing more.

**Wave 1** (RemoteFox 3 Nov: "yeah, run it. we will try"). On f58r, his reading, P-A, gap `letter`, nonsense filter on. Job files `data/short_programs_w1*_jobs.txt`, not scheduled. A job takes every N-th program of its list in an interleaved way (`--part k --parts N`): the programs differ tenfold in cost (`sign` passes the filter and reads for 1 to 4 minutes, most of `item` drops within a second) and the list is ordered by cost for a human, so a contiguous piece would take from tens of minutes to 2.5 h. Estimate = programs × (cheap stage + the share that passes × full reading), shares from `wave_cost_run.txt` and `../2026-11-03_short_programs_cuts/cost_run.txt`, full reading from the measurement below.

| family | job name | programs | jobs | core-hours (estimate) |
|---|---|---|---|---|
| whole items, one quadrant | `short_programs_w1_NNNN` | 907 | 6 | 5.5 |
| whole items, `any` | `short_programs_w1any_NNNN` | 573 | 2 | 2.1 |
| one quadrant per paragraph | `short_programs_w1para_NNNN` | 327 | 4 | 4.2 |
| +1 / −1 / +2 per letter, word, line | `short_programs_w1step_NNNN` | 2,943 | 40 | 40.1 |
| driven shifts | `short_programs_w1drive_NNNN` | 1,635 | 27 | 27.2 |
| fixed cuts by the thread and windows, one quadrant | `short_programs_w1cut_<rule>_NNNN` | 2,581 | 62 | 60.3 |
| fixed cuts by the thread and windows, `any` | `short_programs_w1cutany_<rule>_NNNN` | 1,629 | 37 | 36.6 |
| one quadrant per paragraph over bases with a cut | `short_programs_w1cutpara_<rule>_NNNN` | 903 | 25 | ~25 (measured) |
| total | | 11,498 | 203 | ~200 |

Cut rules: `before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`, `wnext2`, `wprev2`, `waround3`. Without rules from the edge of the item, cycles and sequences of quadrants, cuts driven by state, the e/i step, free cuts and tolerance in the search.

**Measurement of jobs** (`wave1_probe/`; one x86 core, one thread as on the pool, 2 other processes ran alongside):

| job | programs | dropped by the filter | core-s | core-hours | per program | peak memory |
|---|---|---|---|---|---|---|
| `w1step_0000` (interleaved) | 74 | 51 | 2,665 | 0.74 | 36 s (estimate 49) | 155 MB |
| `w1drive_0000` (first 63, contiguous) | 63 | 38 | 3,786 | 1.05 | 60 s (estimate 60) | 148 MB |
| `w1cut_unit_0000` (first 73, contiguous) | 73 | 1 | 7,153 | 1.99 | 98 s (estimate 106) | 147 MB |
| `w1cutpara_unit_0000` (interleaved, of 2 parts) | 53 | 5 | 5,221 | 1.45 | 98 s (estimate 61) | 156 MB |

`w1drive_0000` and `w1cut_unit_0000` ran under the code before interleaving and their checkpoints have an older registration (the floor refuses them); they serve only as time. The contiguous beginning of `w1step` (only for the pace, `w1step_contiguous_partial_run.txt`): 44 programs, 86 s per program, because the beginning of the list is cheap bases with the output `sign`. The full reading of a program that passes the filter: a path ~150 s, a fixed cut ~105 s, so about 1.4× to 2× more than in the sample of `wave_cost_run.txt` and `cost_run.txt`; the estimate of the wave therefore rose from ~115 to ~200 core-hours (+1 / −1 / +2 is by the measured job rather 29 than 40, so the total rather ~190). `para` over cuts passes the filter in 88 %, not 40 % as in the sample: the job file `short_programs_w1cutpara_jobs.txt` is therefore written with `--hours 0.62` (`short_programs.py jobs --inputs walk --walks para --rule wave1 --hours 0.62`), a job comes out ~1 h. Memory under 160 MB, fits even the smallest machine.

**Floor over the wave** (`wave1_probe/floor/floor_probe_run.txt`; 2 to 3 programs from every family and the interleaved `w1step_0000`, only a trial of reading, not a result): reads the checkpoints of all eight families, divides the families by input, path and cut, prints the dropped programs by families and by name (`--dropped-names`), for 29 read programs the Latin text over the words of f58r in the wheel alphabet, the assignment sign → letter and the words in `q-`; the value of the path agrees with the record of the job for all (a fixed cut is read on the wheel with the tables of cuts as in the job).

**Files.** `practical_run.txt` (header with the threshold and examples), `practical_rows.jsonl` (a line per plant), `practical_final_*`, `reserve_run.txt`, `false_programs_run.txt`, `wave_cost_run.txt`, `aims_run.txt`, `list_run.txt`; wave 1: `wave1_probe/*_run.txt` and the checkpoints of the measured jobs, `wave1_probe/floor/` (trial runs and the floor).
