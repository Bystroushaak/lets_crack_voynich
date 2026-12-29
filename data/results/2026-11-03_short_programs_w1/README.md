# 2026-11-03 short_programs_w1

```toml
name = "short_programs_w1"
date = 2026-11-03
what = "Wave 1 of the cracker of short programs on f58r (203 jobs, 11,498 programs of 1 to 3 steps: whole items and the sign under the thread in one quadrant and `any`, one quadrant per paragraph, paths +1 / −1 / +2 per letter, word, line, driven paths, fixed cuts by the thread and windows); floor with the Latin text of the best over the words of f58r and the words in `q-`."
question = "Is there among the short programs of wave 1 one whose reading of f58r is legible text?"
measure = "Floor (short_programs_floor.py): order by V (bits of the best path of the page), gain_order and gain_words as z over the median / MAD of the family; candidate = both gains > 0, gain per letter over pieces and atoms, >= 50 letters, z >= 3 in both. Legibility of the Latin text of paragraph 1 by eye."
null = "scoring.py: the same pieces out of order (dealt), whole words (words), atoms; the same program, the same code."
control = "Practical test of the cracker (I260, fixed cuts I263): the planted program is first on the screen in 15 of 15 state plants, legible only where the text allows (fixed quadrant favourable 5/5, valid 2/5, paths 6/15, fixed cuts 10/12); with scribe errors 0 of 30 (I261). Floor with --gate."
script = "scripts/bruteforcers/short_programs/short_programs.py"
commit = "ce957b66"
verdict = "weak"
result = "Nothing legible on f58r: of 11,498 programs the floor read 5,637, 353 below 50 letters, 5,508 dropped by the filter; three candidates by the numbers (`q4+thread4+sign`, `q1+below+bench2+sign`, `para+find4+thread1+bench2+sign`) and the best by V (`place.driven+below+opposite+bench2+sign`) read Latin nonsense (`latu ametu set`, `dena erina tin`, `ndat dical ica`, `biti odati cet`). The words in `q-` (28 on the page) are not read by the best programs (59 of 60 listed none); in the wave at least one is read by 345 programs of 5,637, mostly by a step to ring 1 (297) and all by the same place of the row (277). \"Nothing\" is weak, not no: one page, 1 to 3 steps, no e/i step, fixed cuts only by the thread and windows, setting per paragraph."
facts = ["I268"]
files = ["floor_w1_run.txt", "floor_w1_gate_run.txt", "candidates_run.txt", "qo_checkpoints_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, 3 Nov 2026)"
```

**What ran.** Wave 1 per `../2026-11-03_short_programs_walks/README.md`, section "Wave 1": f58r in his reading, P-A, gap `letter`, nonsense filter, wheel setting per paragraph; code `ce957b66` (registration `d38092bb…`, all 203 checkpoints have it). Floor from `data/`: `short_programs_floor.py 'checkpoints/short_programs_w1*.json' --dropped-names --families` (`floor_w1_run.txt`, 97 readings: 50 best by V, 10 by gain_words, 3 candidates and the best of each of the 34 families including `any`) and with `--gate --top 60 --read 8` (`floor_w1_gate_run.txt`, 8 best and 3 candidates, verdict of the floor: "undecided, 3 candidates"); again on 4 Nov with floor code `63d590e4`. `candidates_run.txt` = lines and readings of the three candidates.

**Floor fix, 4 Nov.** When reading a record the floor chose the paragraph settings anew (`straighten.read_under` picked the table by the target of the search with the final key), whereas the job chose them during the search with an earlier key. Where the target with the final key wants another table, another V comes out and the floor stopped: `any+next2+below+opposite+wprev2` −6,917.27 under [65, 65, 44] against −6,596.43 of the job under [154, 65, 154]. The job counted correctly: it ran on aarch64 and the recount on x86 gives −6,596.43, the same settings and the same key; under the settings from the record the V of the job comes out in 389 of 389 verified records (fixed quadrant 280, one quadrant per paragraph 109); the new choice would give another V in 0 of 280 and 1 of 109. The floor now reads under the settings of the record. The numbers, order, candidates and readings above do not change (the first 60 readings are the same as before the fix); the earlier floor only printed that program in the table of `any`, did not read it, hence it passed. Recounting the jobs is not needed.

**By families** (read = straightened programs in the floor; below 50 letters = the rest of the list of the family; candidate = rule of the floor, not legibility):

| family of jobs | input in the floor | programs | read | below 50 letters | dropped by the filter | candidates |
|---|---|---|---|---|---|---|
| `w1` (6 jobs) | `quarter`, whole items / sign | 907 | 280 | 5 | 622 | 2 |
| `w1any` (2) | `any` | 573 | 255 | 46 | 272 | 0 |
| `w1para` (4) | `free per paragraph` | 327 | 109 | 0 | 218 | 1 |
| `w1step` (40) | `walk by letter / word / line` | 2,943 | 834 | 99 | 2,010 | 0 |
| `w1drive` (27) | `driven` | 1,635 | 545 | 20 | 1,070 | 0 |
| `w1cut_*` (62) | `quarter · <cut>` | 2,581 | 1,603 | 71 | 907 | 0 |
| `w1cutany_*` (37) | `any · <cut>` | 1,629 | 1,396 | 104 | 129 | 0 |
| `w1cutpara_*` (25) | `free per paragraph · <cut>` | 903 | 615 | 8 | 280 | 0 |
| total (203) | | 11,498 | 5,637 | 353 | 5,508 | 3 |

**Candidates by the numbers and the best by V** (z = gain_order / gain_words over the family; Latin text over the words of f58r in the wheel alphabet, pieces separated by `.`):

| program | z | letters | words read | Latin text, line 1 |
|---|---|---|---|---|
| `q4+thread4+sign` | 3.50 / 3.34 | 678 | 0.44 | `latu ametu set` over `sh.o.l.y o.t.a.l.y d.a.l` |
| `q1+below+bench2+sign` | 3.11 / 4.17 | 751 | 0.50 | `dena erina tin` over `sh.o.l.y o.t.a.l.y d.a.l` |
| `para+find4+thread1+bench2+sign` | 3.56 / 3.15 | 718 | 0.49 | `ndat dical ica` over `sh.o.l.y o.t.a.l.y d.a.l` |
| `place.driven+below+opposite+bench2+sign` (1st by V) | 3.22 / 1.44 | 969 | 0.64 | `biti odati cet`, then `ra nuul – eer iet` over `o.r k.e.e.y olchear ch.a.r t.a.l` |

None is Latin. The floor formally says "undecided, a candidate must read the second page"; a second page makes no sense when the first already reads nonsense. The first 50 by V are driven paths and paths per letter, all with the output sign under the thread.

**Words in `q-`.** There are 28 of them on f58r (in the paragraphs; I264 counts 29 of 373 tokens). Of the 60 programs the floor listed, 59 read none; `q2+opposite+find3+thread1+sign` (1st by gain_words, gain_order z 0.34) reads 15. Across the whole wave (field `qo` in the records of the checkpoints, `qo_checkpoints_run.txt`) at least one word in `q-` is read by 345 of 5,637 read programs, 14 or more by 55 (of which 50 `any`), at most 25 (`any`), outside `any` 16 (`q4+find3+thread1+sign`, `para+find3+thread1+sign`). 297 of the 345 such programs have a step to ring 1 (`thread1` or `above`) and 277 of 345 read all their words in `q-` by the same place of the row (which place depends on the program). For the tool: `q` stands on the wheel once (`qokar`, I235), so a program of wave 1 without a state writes the words in `q-` by the same item, the same output one after another; that is what 277 of 345 do. None of them is a candidate or among the first 50 by V. It is a limit of the space of wave 1 (1 to 3 steps, no state that would emit `q` differently), not a conclusion about the manuscript.

**Limits.** One page (f58r, his reading; the manuscript read still with `sh` as the bench `s|r|d|y`, header of the printout, switch T139). Programs of 1 to 3 steps, without the e/i step (wave 2), fixed cuts only by the thread and windows (without rules from the edge of the item and cuts driven by state), without cycles and sequences of quadrants, wheel setting per paragraph. The check has power only in a favourable draw and without scribe errors (I260, I261); `any` was not read in the check, its numbers are inflated and it gives no candidate. Hence "nothing" = weak, not ne.

**Files.** `floor_w1_run.txt` (floor with `--dropped-names --families`: dropped programs by name, families, tables, 97 readings), `floor_w1_gate_run.txt` (with `--gate --top 60 --read 8`, verdict of the floor), `candidates_run.txt` (three candidates), `qo_checkpoints_run.txt` (words in `q-` across all read programs from the checkpoints).
