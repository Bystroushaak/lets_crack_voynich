# 2026-11-06 instructions

```toml
name = "instructions"
date = 2026-11-06
what = "Signs and benches as instructions (items 4 and 5 of the thread plan of the wheel): a numbered sign or `v` under the thread switches the output ring (for a letter, or as a state with a new copy of the letter) or is written as a bench with a row sign; a bench is a copied row sign instead of a piece, or as a state it switches the output ring. VM operations over the position of a short program, step 0: coverage of f58r and f66r."
question = "Do short programs with one of those operations write the words of f58r and f66r at all? Without filler the true program must write almost every word (plant 98–100 %)."
measure = "The share of the words of the page that the program writes (the best setting of the paragraph; `StateCoverage` = `reading.Coverage` over a machine with two states: the segmentation of the word goes through the states, the state is carried to the next word, an unwritten word releases it; an upper bound of every reading, the order of letters aside). The gain against the same program without the operation."
null = "none: without filler the coverage is a necessary condition and needs no null (I283, I285); `loose_rings` and `ceiling` (every letter from any ring) are the size of the freedom, not a hypothesis"
control = "A plant written by the machine of the operation (shape of the page, Latin in 17 classes, favourable draw, without filler) is covered by the same measure 1.000 clean and 0.979–1.000 with 4 % of scribe errors at all operations on both pages; with the noise of the reader (gaps and `r`/`s` as his reading against ZL, as many wrong gaps as he has uncertain ones) the true program 0.92–0.99, at worst 0.90; all pieces of the wheel together 1.000; `StateCoverage` without a state = `reading.Coverage` bit by bit (tests)."
script = "scripts/bruteforcers/short_programs/instructions_coverage.py, instructions_check.py; operation scripts/bruteforcers/short_programs/instructions.py"
commit = "460ad082"
verdict = "no in the space: q1–q4, 1–3 steps, outputs `item`, `sign` and 34 fixed cuts, a switch to ring 1/3/4 (for a letter, or a state between its own and one other ring), bench with the sign of the row"
result = "No operation writes f58r or f66r at the level of a plant (the true program even with the noise of the reader ≥ 0.90): at best `sign_ring` (at an instruction a choice of the ring for the letter) 0.815 / 0.735, and that only with the output `sign`; the switch as a state (by a numbered sign and by a bench) ends at 0.65–0.66, at the ceiling of the bare family (0.649 / 0.652); benches add at most +0.035. Only a free union of the rings for every letter gives 0.96–1.00. The reading of `sign_ring` against the positional null cannot be judged: the check on a plant failed with both the flat dW and dV."
facts = ["I287"]
files = ["instructions_coverage_run.txt", "measure_part0.txt", "measure_part1.txt", "instructions_calibrate_run.txt", "instructions_positional_plant_run.txt", "instructions_positional_f58r_run.txt", "instructions_positional_dV_plant_run.txt", "instructions_positional_dV_f58r_run.txt"]
data_in_git = true
```

**Hypotheses** (RemoteFox 6 Nov: "maybe some signs mean special operations … maybe the bench tells you that, or it tells you to change the quadrant, or it tells you to change the ring"). An instruction is the sign under the thread of the program's intervention: `v`, `169v`, `170`, `171`, `171'`, `172` (the book does not write them). The turn and the quadrant as an instruction were tried by I278; here the remaining two instructions and the bench.

**VM operations** (`instructions.py`, one implementation for coverage, plant and reading): a machine with two states of the output (0 = the program's own ring, 1 = the thread further to ring r, the turn stays); in each state the pieces that hold the state and the pieces that switch it.

| operation | what the scribe does | who |
|---|---|---|
| `sign_ring1/3/4` | at an instruction copies the letter from ring r | RemoteFox "change the ring", the ring the agent |
| `sign_ring` | at an instruction ring r by the scribe's choice (an upper bound of every assignment sign → ring) | agent |
| `sign_switch1/3/4` | the instruction switches the output between the own ring and r and the letter is copied again in the new state (like `sign_ops` of I278) | RemoteFox, the state and the new copy the agent |
| `sign_bench` | at an instruction a bench with a row sign under the thread (`bench2` as an instruction) | RemoteFox "write a bench" |
| `sign_bench_any` | at an instruction any of the four benches | agent, ceiling |
| `bench_row` | a letter may be instead of a piece a bench with a row sign under the thread | RemoteFox "copied the row sign into the bench" |
| `bench_ring1/3/4` | a bench (like `bench_row`) switches the output between the own ring and r | RemoteFox "moved to another ring" |
| `loose_rings` / `ceiling` | every letter from any ring (and the bench) without a state | the size of the freedom |

**Step 0, coverage** (`instructions_coverage_run.txt`, his reading of f58r and f66r, `sh` and `ch` signs of the wheel; 1,176 different positions of 13,600 inputs and steps, programs writing plaintext excluded; maximum f58r / f66r, in brackets the median of f58r):

| operation | `item` | `sign` | fixed cuts |
|---|---|---|---|
| without an operation | 0.190 / 0.199 (0.059) | 0.649 / 0.652 (0.188) | 0.512 / 0.550 (0.054) |
| `sign_ring1` / `3` / `4` | 0.429 / 0.236 / 0.193 (f58r) | 0.649 all (f58r) | 0.520 / 0.670 / 0.512 (f58r) |
| `sign_ring` | 0.442 / 0.425 | **0.815 / 0.735** (0.284) | 0.737 / 0.686 |
| `sign_switch1` / `3` / `4` | 0.239 / 0.252 / 0.239 (f58r) | 0.651 / 0.651 / 0.651 (f58r) | 0.525 / 0.525 / 0.517 (f58r) |
| `sign_bench`, `sign_bench_any`, `bench_row` | ≤ 0.206, gain ≤ +0.014 | ≤ 0.655, gain ≤ +0.035 | ≤ 0.557, gain ≤ +0.035 |
| `bench_ring1` / `3` / `4` | 0.220 / 0.231 / 0.193 (f58r) | 0.654 all (f58r), 0.655 (f66r) | 0.528 / 0.528 / 0.517 (f58r) |
| `loose_rings` | 0.593 / 0.565 | 1.000 / 1.000 (0.858) | 0.957 / 0.969 |
| check: a plant by the machine, clean / 4 % of errors | | 1.000 / 0.979–1.000 | |
| babble of the manuscript: same / by a unit | | f58r 0.005 / 0.049, f66r 0.011 / 0.036 | |

The rule `letter` (the setting writes at least 12 letters) does not change the maxima except `sign_ring` with a cut on f66r (0.686 → 0.676) and `item` `sign_ring4` (0.193 → 0.190).

**What follows.** A bench as an instruction does not raise the coverage: a bench in the manuscript stands only with a gallows and a letter with a gallows under the thread is rare. A switch of the ring as a state (by a numbered sign and by a bench) improves individual programs by up to +0.58, but only to the level of the best bare program (0.65); it does not go above the ceiling of the family. Above the ceiling goes only `sign_ring`: at 5 of 17 places of the row (the instructions) the scribe chooses from three rings, which are extra homophones. The best program `q2+find4+thread2+next2+sign` writes mainly row signs and at the instructions a sign of another ring; even it leaves 18–26 % of the words unwritten, a plant 0–2 %. A free union of the rings (0.96–1.00) shows that coverage alone does not recognize a large freedom: hence the state operations are measured by a tight bound over the state, not by the union. A pool was not made.

**Calibration of the necessary condition** (`instructions_calibrate_run.txt`; the wheel agent: if the true program holds ~0.95 even with the noise of the transcription, 0.815 is really a no). A plant of f58r written by the true program, then read with the noise from his reading against ZL (`box.sources diff`): `readers` = joined words 18 of 658 boundaries (f58r 8 / 372, f66r 10 / 286), split 6 of 660 words, `r`/`s` 3 of 93 (f66r); `uncertain` = as many wrong gaps as are marked with a comma on f58r (40 of 372, joins : splits 3 : 1), `r`/`s` 0.03. Coverage, mean / minimum of 3 draws (clean always 1.000):

| program | 4 % of scribe errors | + `readers` | + `uncertain` |
|---|---|---|---|
| `q1+next2+above+thread3+sign` | 0.988 / 0.981 | 0.982 / 0.978 | 0.976 / 0.966 |
| `sign_ring` `q2+find4+thread2+next2+sign` | 0.995 / 0.992 | 0.993 / 0.986 | 0.991 / 0.982 |
| `bench_ring3` `q1+next2+above+sign` | 0.988 / 0.976 | 0.975 / 0.967 | 0.975 / 0.966 |
| cut `q3+thread4+find3+find4+unit` | 0.987 / 0.984 | 0.976 / 0.962 | 0.977 / 0.963 |
| `q2+thread4+item` | 0.968 / 0.963 | 0.949 / 0.925 | 0.922 / 0.902 |

The true program thus writes ≥ 0.95 of the words at a realistic noise, at worst 0.90 (whole items, pessimistic gaps). That is the boundary of the necessary condition also for the other items of the plan; 0.815 / 0.735 lie below it.

**`sign_ring` against the positional null** (`instructions_positional_*`; the wheel agent: read the best programs and measure them against the units dealt within the position in the word). A sample of the 12 best programs with the output `sign`, a plant written by the first of them (valid draw, 4 % of errors, without filler), the bands written in advance in the printout. Flat dW (the words of the text read − its positional dealing): the true program on its own plant 0.000, the false ones up to +0.013; blind in principle, a letter is one sign, so the dealt units can be written the same. dV after straightening (bits of the language over the key, as I281, with the positional null, 2 null texts): the true program on the plant −261, the false ones up to +2,657, the null texts up to +2,685; the straightener does not find the key for homophones with a one-sign letter on a page the size of f58r. The check failed with both measures, so f58r (dV best +3,151 against the null texts 1,785 / 2,837; flat dW +0.027 against +0.021) says nothing and f66r was not run. The verdict of the items stands on the coverage.

**Limits:** one setting per paragraph; input q1–q4 (without `any` and paths), 1–3 steps; the state only a switch between the own ring and one other (a cycle of three rings and an assignment sign → ring 3^6 not tried, `sign_ring` is their upper bound only without a state); a bench with a row sign under the thread as in `bench2` (a bench of the letter's own sign is in `sign_bench_any`); an instruction = the sign under the thread of the intervention, not the item that contains it (`vs`, `vo`); only f58r and f66r, his reading; the plant of `sign_switch` switched only 0–3×, because the favourable draw puts rare letters on the instructions (the coverage of the plant is not affected, for dV/dW it would have to be changed).

**Files:** `instructions_coverage_run.txt` (summary, best programs, plants), `measure_part0.txt`, `measure_part1.txt` (a run in two parts of the positions; rows of the machines, 150 MB, are not in git, `--rows` produces them), `instructions_calibrate_run.txt`, `instructions_positional_plant_run.txt`, `instructions_positional_f58r_run.txt` (flat dW), `instructions_positional_dV_plant_run.txt`, `instructions_positional_dV_f58r_run.txt`.
