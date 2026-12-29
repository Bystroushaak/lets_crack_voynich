# 2026-11-04 short_programs_statecuts

```toml
name = "short_programs_statecuts"
date = 2026-11-04
what = "Cuts driven by a state as wave 3 of the short programs: an item under the thread is cut by one of two fixed cuts A, B and the state says which (`first`: the first piece of the word A, the rest of the word B; `turns`: A and B alternate by letter); reading in the VM with the phase as a register, round trip, check numbers of f58r by family, a practical test over all families of the wave, margin of the truth, cost, jobs."
question = "Does the cracker read a text planted with a cut driven by a state when it searches all 198 families of the wave and knows neither the program, the key nor the setting? How much does the wave cost and what will it write on f58r?"
measure = "Practical test: the threshold of practical.py (up to duplicates >= 0.85, exactly >= 0.70 of the written letters), the place of the first readable program on the screen by V. Margin: V and the sum over all paths under the true key minus under the found one (reserve.py). Check numbers: word writable = some program under some setting has pieces that compose it with the state inside the word; the share of the 373 words of f58r."
null = "Practical test none (it is a check); margin: pieces dealt among the words read, the same reader; wave: scoring.py (dealt, words, atoms)."
control = "Check numbers: first:before:sign 0.968 and first:unit:sign 0.981 of the f58r words as cut_families.py (README of the fixed cuts). The round trip (plant forwards, VM2 backwards under the true setting) reads every word at 5 shapes of both kinds (tests/bruteforcers/test_short_programs_statecuts.py)."
script = "scripts/bruteforcers/short_programs/statecut_practical.py"
commit = "4267f3ec"
verdict = "holds (check passed); wave 3 finished, on f58r nothing readable (weak, I274, 2026-11-04_short_programs_w3cut/)"
result = "Practical test: a text with a cut driven by a state readable in 1st place of the screen among all 44,538 programs of 198 families in 12 of 12 plants (first:before:unit, turns:after:wprev2, first:before:sign; favourable and valid draw), the true program always 1st in coverage. Margin of the truth on its own plants 0 (without sign) and −22.8 bits with sign (the false key reads 0.961). Without sign none of the 165 families writes oil at all (with sign 21 of 33); oil together with okain with one setting is written by 13 families, all with sign. Wave: 634 jobs, ~582 core-hours."
facts = ["I270"]
files = ["list_run.txt", "coverage_run.txt", "practical_run.txt", "practical_rows.jsonl", "reserve_run.txt", "cost_run.txt", "job_first_before-sign_0000_run.txt", "job_turns_after-wprev2_0000_run.txt", "floor_probe_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, cuts driven by a state, 4 Nov 2026)"
```

**What was done.** RemoteFox 3 Nov: "copy two or three signs under the thread, basically cut off with the thread to the right or to the left", "oil and the like are really rare in the manuscript", in the text almost whole words stand next to short pieces; 4 Nov: "I'd do it backwards, but all of it". A fixed cut ([README of the fixed cuts](../2026-11-03_short_programs_cuts/README.md)) cuts the item under the thread by one rule in the whole program; a cut driven by a state has two rules and the state chooses:

- `first:A:B`: the first piece of each word by A, the rest of the word by B (at the start of a word back to A);
- `turns:A:B`: A and B alternate by letter, the phase runs across words, the start of the paragraph free (after an unread word the phase is chosen again, as with the paths by letter).

A, B from 12 rules: the whole item, the sign under the thread, 7 by the thread (`before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`) and windows of 2 and 3 signs across the thread (`wnext2`, `wprev2`, `waround3`). Families `first` 132, `turns` 66. Text: his reading of f58r, `sh` and `ch` signs of the wheel.

**Reading in the VM.** The book of the program has slots: 0 = the book of rule A, 1 = book B (input in one quadrant, one piece in a cell); the phase is a reading register next to the setting, like the path by quadrants (`reading.compiled_walk`). `first` is a path of two phases with the shift `steps.TAIL` (by letter phase 1, at the start of the word 0), `turns` is the path `p12.letter` over both slots. The plant, the straightener (token = a piece in the phase in which it stood) and floor take it like any path. The round trip under the true setting reads all words and all units (test). Where the cuts A and B hardly differ, the state does not decide: on ring 4 (the gate program `q1+next2+thread4`) most items are a sign or two and the plant `first:before:unit` is read even by each rule alone; that is why the plants go through `q1+find4+thread1` (ring 1, long items), where one rule alone writes 27 to 73 % of the words of the plant.

**List** (`list_run.txt`, `scripts/short_programs_w3cut.json`): 44,538 programs over 339 bases (input + steps, only a fixed quadrant), `first` 29,692 (without `sign` 23,856), `turns` 14,846 (without `sign` 11,928). A pair with the same book A and B only once (456,318), a pair where A and B have the same book is a fixed cut and was dropped (83,286). `any` is not in the wave (its numbers are inflated).

**Check numbers f58r** (`coverage_run.txt`; words with the state inside the word, `turns` as an upper bound with the start free in every word; `sign` composes the word sign by sign, hence separately):

| | families | most words of f58r (some program, some setting) | best single program, one setting per paragraph | `oil` at all | `oil` with `okain` / `qokain` with one setting |
|---|---|---|---|---|---|
| without `sign` | 165 | `turns:unit:wprev2` 0.971; `turns:unit:wnext2` 0.968; `turns:wnext2:wprev2` 0.949; `first:before:unit` 0.946 | `turns:unit:wnext2` 0.477; `turns:after:unit` 0.418 | none | none |
| with `sign` | 33 (`first` 22, `turns` 11) | `first:unit:sign` 0.981; `first:before:sign` 0.968 | `first:unit:sign` 0.649; `turns:sign:unit` 0.614 | 21 families | `okain`: 13; `qokain`, `qokaiin`: `first:before:sign`, `first:unitbefore:sign`; `qokain`: `turns:sign:wnext2` |

No program writes even half the words of f58r with one setting per paragraph without `sign`; that is a limit of the space, not a result of the reading. `qokain` without `sign` is written by 33 families, all with a window (`wnext2`, `wprev2`, `waround3`) or `before` / `after` as B; `oil` by none.

**Practical test** (`practical_run.txt`, `practical_rows.jsonl`; the threshold of `practical.py` in the header unchanged; the cracker knows neither the program, the key nor the setting and searches all 44,538 programs: coverage of words with the state on all, a flat reading of the best 60, a quick straightener 16, a full one 2, screen by V; without scribe errors):

| plant (`q1+find4+thread1+…`) | draw | readable on the screen | place | one rule alone writes words | true key readable |
|---|---|---|---|---|---|
| `first:before:unit` | favourable | 2/2 | 1, 1 | 0.48 to 0.63 | 2/2 |
| `first:before:unit` | valid | 2/2 | 1, 1 | 0.52 to 0.70 | 2/2 |
| `turns:after:wprev2` | favourable | 2/2 | 1, 1 | 0.37 to 0.42 | 2/2 |
| `turns:after:wprev2` | valid | 2/2 | 1, 1 | 0.27 to 0.48 | 2/2 |
| `first:before:sign` | favourable | 2/2 | 1, 1 | 0.51 to 0.71 | 2/2 |
| `first:before:sign` | valid | 2/2 | 1, 1 | 0.61 to 0.73 | 2/2 |

The true program is 1st of 44,475 in coverage in all 12 plants; in 2nd place is its twin with `bench2` (the same book up to gaps, the same text), lower a neighbouring family (`unitbefore`, `unitafter`) or another quadrant with V lower by 254 to 1,379 bits. Example (`turns:after:wprev2`, valid, seed 12): the truth and the reading `um dep ece runt oran per end ti n mu lt o eci a`, 0.997 / 0.920. Time per plant 7 to 12 min on one core (coverage of all 44,538 programs 57 to 89 s), peak memory 457 MB.

**Margin of the truth** (`reserve_run.txt`, favourable draw seed 1; readers: `state` the true program, `free` both rules as a free choice of the cell without a state, `fixed` one rule):

| plant | reader | true key back, words | found back | margin V / sum | gain over dealt pieces |
|---|---|---|---|---|---|
| `first:before:unit` | `state` | 0.989 / 0.968, 1.00 | 0.989 / 0.968 | 0 / 0 | +4,832.9 |
| | `free` | 0.977 / 0.958, 1.00 | 0.977 / 0.958 | 0 / 0 | +328.5 |
| | `fixed before` | 0.335, 0.55 | 0.163 | +34.0 / +21.8 | +5.1 |
| `turns:after:wprev2` | `state` | 0.999 / 0.999, 1.00 | 0.999 / 0.999 | 0 / 0 | +3,382.3 |
| | `free` | 0.951 / 0.951, 1.00 | 0.941 / 0.941 | +0.3 / −6.0 | +561.7 |
| | `fixed after` | 0.301, 0.42 | 0.060 | −107.2 / −68.8 | −38.4 |
| `first:before:sign` | `state` | 0.996 / 0.975, 1.00 | 0.961 / 0.944 | −22.8 / −22.6 | +4,208.5 |
| | `free` | 0.985 / 0.965, 1.00 | 0.985 / 0.965 | 0 / 0 | +444.3 |
| | `fixed before` | 0.295, 0.53 | 0.149 | −38.7 / −52.0 | +28.6 |
| fixed `unit` | `fixed unit` | 1.000 / 0.947, 1.00 | 1.000 / 0.947 | 0 / 0 | +407.7 |
| | `first:unit:sign` | 0.465, 0.54 | 0.370 | −298.5 / −263.5 | +1,148.4 |
| | `turns:unit:sign` | 0.674, 0.73 | 0.674 | 0 / 0 | +142.1 |

The state does not enlarge the freedom of the reading, it narrows it: the true state program has a margin of 0 without `sign` and a gain over dealt pieces ten times larger than the same two rules without a state. With `sign` a false key won by 22.8 bits, but it reads 0.961 of the text. The text of a fixed cut is not read by the state reader with `sign` (it does not write the words from multi-sign pieces after the first piece of `sign`), so "the freedom grows" does not apply here as "it reads everything".

**Cost** (`cost_run.txt`; one x86 core; the cheap tier on 8 programs of each family, the full reading on 4 families of each group: 69 to 84 s per program; `scripts/short_programs_w3cut_seconds.json`):

| group | families | programs | passes the filter (mean of the families) | core-hours |
|---|---|---|---|---|
| `first` without `sign` | 110 | 23,856 | 0.43 | 294 |
| `first` with `sign` | 22 | 5,836 | 0.69 | 94 |
| `turns` without `sign` | 55 | 11,928 | 0.58 | 151 |
| `turns` with `sign` | 11 | 2,918 | 0.75 | 44 |
| total | 198 | 44,538 | | 582 |

A family costs 0 to 7.7 core-hours (families with `beforex` / `afterx` have ~60 programs and almost all are dropped by the filter).

**Jobs.** The entry point `short_programs_statecut.py` with its own registration (waves 1 and 2 unchanged), queue prefix `short_programs_statecut:` (needs a deploy), job files `data/short_programs_w3cutfirst_jobs.txt` (428 lines) and `data/short_programs_w3cutturns_jobs.txt` (206), name `short_programs_w3cut<first|turns>_<A>-<B>_NNNN`, a job takes every N-th program of the family interleaved (`--part k --parts N`), target one core-hour. Two measured jobs, one thread, x86, concurrently with another run: `first:before:sign` part 0/5 65 programs 4,579 s (1.27 h; estimate 1.06 h), 135 MB; `turns:after:wprev2` part 0/6 55 programs 3,374 s (0.94 h; estimate 1.05 h), 129 MB. Floor `short_programs_statecut_floor.py 'checkpoints/short_programs_w3cut*.json' --dropped-names --families` read both jobs (`floor_probe_run.txt`: 94 straightened, 8 under 50 letters, 18 dropped, the value of the reading agrees with the record, the cut A / B at each piece); a verdict is not given without `--gate`.

**Wave 3 finished** (4 Nov ~20:00, 634 jobs): nothing readable on f58r, weak; 21 candidates by numbers and the best of 165 families read Latin nonsense. The result in the subfolder [`2026-11-04_short_programs_w3cut/`](2026-11-04_short_programs_w3cut/README.md), FAKTA I274.

**Limits.** Without scribe errors. Plants only over one base (`q1+find4+thread1`, ring 1) and three pairs of rules; on the short items of ring 4 the state tells nothing apart. The cascade of the test fully reads only 2 programs; the real wave fully reads every one that passes the filter. The coverage of `turns` is an upper bound. The cost has 16 full readings over 198 families. The state only in the word and by letter; not tried: the first piece of a line, alternation by word and by line, a cut by the last piece, a rule by the quadrant of the path, `any`, a combination with a path by quadrants or the e/i step.

**Files.** `list_run.txt`, `coverage_run.txt`, `practical_run.txt` + `practical_rows.jsonl`, `reserve_run.txt`, `cost_run.txt`, `job_first_before-sign_0000_run.txt`, `job_turns_after-wprev2_0000_run.txt`, `floor_probe_run.txt`; scripts `scripts/bruteforcers/short_programs/state_cuts.py`, `short_programs_statecut.py`, `short_programs_statecut_floor.py`, `statecut_practical.py`.
