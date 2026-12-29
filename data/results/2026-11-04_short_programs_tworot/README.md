# 2026-11-04 short_programs_tworot

```toml
name = "short_programs_tworot"
date = 2026-11-04
what = "Two independent turns against the static ring 1 as wave 4 of the short programs: a division with two turning parts (1|2|34, 1|23|4, 12|3|4, the cheap variant q: ring 1 against the row only 0 / ±quarter), turning of both pairs by beaks according to the drawn angles, merging of the twins of the settings, programs of two angles, a turn driven by a mark in the text by quadrants; counts of settings, round trip, practical test, cost, jobs."
question = "How many settings per paragraph do two turns give and how many does a program really tell apart? Does the cracker find a text written with two turns readably on the screen of programs with one and with two turns, and do the plants with one turn get worse by it? How much does the wave cost?"
measure = "Practical test: the threshold of practical.py unchanged (up to duplicates >= 0.85, exactly >= 0.70 of the written letters), the place of the first readable program on the screen by V; margin of the truth = V of the plant under the true key and the true settings minus the best V of a program on the screen that does not read the plant. Counts: different tables of a program over all positions of both turns (twins = the same table)."
null = "Practical test none (it is a check); wave: scoring.py (dealt, words, atoms), the same program, the same code."
control = "Round trip: a plant written by the full book under the positions of both turns, VM2 reads the merged book under the twin and reads every word (3 layouts, a driven turn by word, line, gallows, letter); the ray steps.Composer against geometry_vm.thread over both turns ≥ 98 % of cells; today's 273 settings have the shifts equal bit by bit; reading by batches of settings = reading at once (tests/bruteforcers/test_short_programs_tworot.py, 28 tests)."
script = "scripts/bruteforcers/short_programs/tworot_practical.py"
commit = "f07449eb"
verdict = "holds (check passed partly); the wave finished on 5 Nov, on f58r nothing readable, two turns add nothing above the freedom (weak, I280, 2026-11-05_short_programs_w4rot/)"
result = "Two angles per paragraph: the text readable in 1st place of the screen of 1,587 programs (907 with one turn, 680 with two angles) in 5 of 6 plants, the sixth is not read even with the given program; variant q 1 of 2 (the second draw lost 32 % of the text). Plants with one turn: the place of the first readable unchanged in 3 of 3, the margin of one fell from 1,303 to 198 bits. A turn driven by a mark readable 2 of 3 on its own screen, on the screen of programs per paragraph 0 of 3. Wave: 531 jobs, ~491 core-hours, of which per paragraph 14 jobs ~14 h."
facts = ["I276"]
files = ["list_run.txt", "practical_run.txt", "practical_driven_run.txt", "practical_quarter_run.txt", "practical_rows.jsonl", "cost_run.txt", "cost_quarter_run.txt", "job_para_1-2-34_0000_run.txt", "job_vis_1-23-4_0000_run.txt", "floor_probe_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, two turns, 4 Nov 2026)"
```

**What was done.** RemoteFox 4 Nov: "on that stump there is wheel 1 and then two wheels are pinned onto it. from there we take that the circles rotate against each other three. like one is static on the block, two below it rotate. so far we only tried the rotation of two." (bottom of f66r: two circles and a cylinder). Until now the cracker knew `1234`, `12|34` and `123|4`, so at most one turning part and one turn per paragraph (273 settings). Here two turning parts, each with its own turn, both chosen at the start of the paragraph.

**Division.** Contiguous layouts from `box.wheel.LAYOUTS` with three discs, ring 1 always on the outer (static) one: `1|2|34`, `1|23|4`, `12|3|4`. `1|2|3|4` has three turning parts; with one pair as drawn it is one of those three. A nested and an independent arrangement (a disc carries discs inside) changes the movement of the hand, not the set of mutual turns, because the turn is given by the beak between neighbouring discs. `1|234` has one turning part and is missing among today's 273 settings (357 turns by the beaks 2, 3, 4 onto the items of ring 1; counted, not built).

**Turns.** As today: the beak (`geometry_vm.ANCHORS`) of the inner disc of the pair aims at the outer disc, the drawn angles (`geometry_vm.aim`). Target: the places of the row where the outer disc carries the row, otherwise the items of the neighbouring ring of the outer disc (ring 1 under discs 2 and 23, ring 3 under disc 4). Only items, not runs. Both pairs turned (pair as drawn = layout with one turn). Variant `q` (controller 4 Nov after the reading of f66r by another agent: `saiin` in ring 1 above 172, `saly` above `l d`, a hypothesis): for `1|2|34` and `1|23|4` ring 1 has against the row only three values, as drawn and a shift of the row by 17 places to both sides (from `o` place 1 to `o` places 18 and 52, −97.85° and +88.58°; the quarters are not equally long).

| space | pair 1 | pair 2 | positions per paragraph | different vectors of shifts (0.1°) |
|---|---|---|---|---|
| `1|2|34` | 204 (4 beaks of the row → ring 1) | 204 (beaks of rings 3, 4 → row) | 41,616 | 40,198 |
| `1|23|4` | 306 (beaks of the row and of ring 3 → ring 1) | 68 (beak of ring 4 → row) | 20,808 | 20,196 |
| `12|3|4` | 136 (beaks of ring 3 → row) | 31 (beak of ring 4 → ring 3) | 4,216 | 4,216 |
| `1|2|34q` | 3 (0, ±quarter) | 204 | 612 | 606 |
| `1|23|4q` | 3 | 68 | 204 | 204 |

**Angles and twins.** The turn of a pair is rounded to a cell once and the turn of a disc is the sum of the pairs outside (`steps.shifts_of`; before, each turn against ring 1 was rounded separately, which with two turning parts shifted the ring by a cell according to the other pair; with one turning part the result is the same bit by bit). The ray then holds the angle across the rings: the chain `below`, `above`, `thread` sees only the turn of the ring it ends on (one pair, or at `12|3|4` the sum of both). Two angles are seen only by a program that looks for something on an intermediate ring (`find`) and goes to the ring of another disc. The wave therefore takes only programs whose tables are a function of both angles (`two_turns.angles_of`); one angle from the sum of two turns is separate (family `sum`: a program of one turn with a dense set of angles). The twins of the settings (the same table) are one setting for the reading (`two_turns.Distinct`); the setting shown in the printout is the first of the twins.

**How many settings a program really tells apart** (`list_run.txt`; programs of the list of wave 1, fixed quadrant; "tables" = different tables after merging the twins):

| space | two angles | one angle (sum) | only pair 1 / only pair 2 / nothing | tables, median / 90 % / max | `any` median / max | driven turn (bases × 4 quadrants), median / max |
|---|---|---|---|---|---|---|
| `1|2|34` | 419 (274 + 145 `any`) | 0 | 195 / 791 / 75 | 610 / 7,002 / 15,469 | 25,410 / 37,888 | 2,238 / 9,145 |
| `1|23|4` | 300 (198 + 102) | 0 | 319 / 561 / 300 | 402 / 5,250 / 8,362 | 10,445 / 19,275 | 1,074 / 4,474 |
| `12|3|4` | 310 (208 + 102) | 576 | 389 / 0 / 205 | 288 / 745 / 1,273 | 2,269 / 3,399 | 530 / 944 |
| `1|2|34q` | 337 (208 + 129) | 82 | 195 / 791 / 75 | 82 / 281 / 313 | 440 / 584 | 100 / 152 |
| `1|23|4q` | 198 (113 + 85) | 89 | 264 / 561 / 368 | 81 / 180 / 185 | 176 / 204 | 46 / 51 |

Fixed cuts (34 rules) with a head (input + steps) of two angles: 2,257 / 1,643 / 1,651 / 1,821 / 1,062.

**Reading.** The setting is a free Viterbi state chosen once per paragraph, so the best path over all settings is, per paragraph, the best of the best paths of the individual tables. The cracker therefore reads each different table separately (`straighten.Tables`, as today) and the cost of the flat reading grows linearly with the number of different tables (ms per table and paragraph); the straightener works only with 16 candidates per paragraph (`CANDIDATES`), its cost is not raised by the settings. Reading the whole book at once has a ceiling of 4,096 states in the VM; above 2,048 settings `reading.read` reads it in batches and takes the best batch per paragraph (the same as at once, test). The cascade of the practical test holds only the flat reading of the candidates (otherwise 60 programs with thousands of tables did not fit in 6 GB). The full record of a program of two angles 60 to 510 s (today 110 to 200 s), `any` at `1|2|34` up to ~1,950 s; memory of a job ~0.3 GB, a process with the context of all five spaces 1.2 to 1.9 GB.

**Driven turn** (addition of 4 Nov, `kolo.md` "What the aid must be able to do": the transition of the state must be visible in the text). A disc that aims at the row moves the beak to the same place of the next quadrant; the quadrant of the turn is a VM2 reading register like the path by quadrants, only it is not the input that turns but the disc (book `[base, 17, 4 × choices]`, `two_turns.driven_book`). The second turn stays per paragraph. Visible (`vis`): a new word, a new line (+1, −1, +2) and a gallows in the written piece; hidden, less probable (`hid`): the number of letters, the place of the row, the length of the piece.

**Practical test** (`practical_run.txt`, `practical_driven_run.txt`, `practical_quarter_run.txt`, `practical_rows.jsonl`; the cracker knows neither the program, the key nor the setting; cascade: coverage of the words of all programs, flat reading 60, quick straightener 16, full 2, screen by V; without scribe errors):

| plant | draw | program given | screen of two angles | common screen | margin (bits) |
|---|---|---|---|---|---|
| `q1+find1+thread4^1.2.34` | favourable | 0.973 / 0.973 | 1st | 1st | 975 |
| | valid | 0.932 / 0.859 | 1st | 1st | 1,624 |
| `q1+find1+thread4^1.23.4` | favourable | 0.972 / 0.956 | 1st (twin from `1|2|34`) | 1st | 1,812 |
| | valid | 0.586 / 0.465 | does not read | does not read | −55 |
| `q1+find3+thread4^12.3.4` | favourable | 0.942 / 0.940 | 1st | 1st | 988 |
| | valid | 0.937 / 0.786 | 1st | 1st | 49 |
| `q1+find1+thread4^1.2.34q` | valid | 0.930 / 0.768 | 1st (its own) | 1st (twin from `1|2|34`) | 4,110 / −29 |
| | favourable (loss 0.32) | 0.759 / 0.671 | does not read | does not read | −141 |

Common screen = 907 programs with one turn + 680 of two angles (+ 321 `q` at the plants `q`). Plants with one turn on the screen with only one turn and on the common one:

| plant | draw | only one turn | common | margin only one / common |
|---|---|---|---|---|
| `q1+next2+thread4+item` | favourable | 1st (true 1st) | 1st (true 1st) | 1,119 / 1,119 |
| | valid | does not read (not even with the given program) | does not read | −65 / −65 |
| `q1+opposite+find4+thread1+item` | favourable | 1st (true 3rd) | 1st (true 5th) | 1,303 / 198 |

The driven turn (`q1+find4+above+opposite+item^12.3.4`, ring 4 dense): by word a valid draw 1st on the screen of driven programs (1.000 / 0.955, margin 1,281), by gallows favourable 1st (0.902 / 0.828, margin 67), by word favourable does not read even with the given program (0.715 / 0.621). On the common screen of programs per paragraph not one (0.80 of words, at best 0.53). `q1+find1+thread4^1.2.34` and `q1+find3+thread4^12.3.4` have no driven draw (over four quadrants the turn falls into gaps over 20 % of the text); on a sample of 25 programs per space a setting with a loss ≤ 0.2 (the best substitution) is had by 12 / 17 / 14, per paragraph 25 / 25 / 25.

**Cost** (`cost_run.txt`, `cost_quarter_run.txt`; one x86 core; the cheap tier on 6 programs of each family and space, the full reading on 1 to 2; `scripts/short_programs_w4rot_seconds.json`). Core-hours:

| kind | `1|2|34` | `1|23|4` | `12|3|4` | `1|2|34q` | `1|23|4q` | total | jobs |
|---|---|---|---|---|---|---|---|
| `para` (two angles per paragraph) | 8.6 | 1.2 | 1.0 | 2.1 | 1.3 | 14.2 | 14 |
| `vis` (driven by a visible mark) | 48.1 | 29.3 | 2.2* | 7.0 | 16.6 | 103.2 | 103 |
| `cut` (fixed cuts, two angles) | 68.9 | 33.5 | 20.3 | 8.4 | 29.8 | 160.9 | 198 |
| `any` | 70.5 | 10.7 | 2.6 | 2.1 | 1.0 | 86.9 | 88 |
| `hid` (driven hidden) | 66.7 | 29.3 | 13.2 | 0.3* | 5.6 | 115.1 | 116 |
| `sum` (one angle, sum) | – | – | 10.2 | 0.5 | 0.3 | 11.0 | 12 |

\* none passed the filter in the cheap sample (0 of 6), the estimate is a lower bound. In all ~491 core-hours, 531 jobs (`data/short_programs_w4rot{para,sum,any,cut,vis,hid}_jobs.txt`). The variant `q` costs at `1|2|34` per paragraph 2.1 instead of 8.6 h and driven 7.0 instead of 48.1 h (~7× fewer tables), at `1|23|4` per paragraph almost the same (1.3 / 1.2: there are fewer programs, but in the cheap sample more of them passed the filter), driven 16.6 instead of 29.3 h.

**Jobs.** The entry point `short_programs_tworot.py` with its own registration (waves 1 to 3 unchanged), queue prefix `short_programs_tworot:` (needs a deploy), name `short_programs_w4rot<kind>_<space>[_<rule>]_NNNN`, a job takes every N-th program of the family interleaved (`--part k --parts N`), target one core-hour. Two measured jobs, one thread, x86, concurrently with two other processes: `para:1-2-34` part 0/9, 31 programs, 3,991 s (1.11 h; estimate 1.0 h), 17 dropped by the cheap tier; `vis:1-23-4` part 0/29, 48 programs, 4,109 s (1.14 h; estimate 1.0 h), 41 dropped; memory during the run ~0.3 GB.

**Floor.** `short_programs_tworot_floor.py 'checkpoints/short_programs_w4rot*.json' --dropped-names --gate --families` (like the floor of wave 3: family = family of the program without turns · kind of job · space, z over it; the setting of the paragraph as two turns, the first of the twins). Verified on the records of the probe (`floor_probe_run.txt`: 1 straightened, 9 dropped, the value of the reading agrees with the job record, the setting `q` with the name of the quadrant).

**Proposal of the first wave.** First the layouts with ring 1 alone (`1|2|34`, `1|23|4`; under `12|34` `thread1` and `find1` are blind to the setting and the clue from f66r speaks for them) and a visible state: `para` of all five spaces (14 jobs, ~14 core-hours) and `vis` of the spaces `q` (24 jobs, ~24 h), together ~38 core-hours. Then `cut` of the spaces `q` (56 jobs, ~38 h) and `vis` of the full `1|2|34`, `1|23|4` (77 jobs, ~77 h). `12|3|4`, `sum`, `any` and `hid` last.

**Against the old geometric wave** (`geo_readback2.py`, I238, I244, I246): there the machine always turned only one disc (state = the beak on the row shifted by the key; "a second state for a third disc" in "Not built"), on f66r, in the old VM, with the old reading and the wheel alphabet laid on the row. New here: two independent turns from the drawn beaks per paragraph, short programs over VM2 without the alphabet, f58r in his reading, the reading of the wheel from 2 Nov, quadrants, fixed cuts, a fixed straightener. The "no" of the old wave (86 of 306 classes) holds for another machine and another page; nothing in this space is reasonably excluded by it. The envelope does not narrow the division of the discs (I273).

**Limits.** The list of programs is the list of wave 1 (aliases merged under the 273 settings, where ring 1 with the row is on one disc; two programs that differ only where ring 1 moves against the row could have merged). Beak targets only items, not runs; a pair as drawn in two turns is not there. Plants without scribe errors; a practical test over 2 to 3 programs per layout, a driven turn over a single program `12|3|4`; the screen of the driven only visible programs. The cascade of the test fully reads 2 programs, the wave every one that passes the filter. Cost from a sample of 6 + 1 to 2 programs per family. A driven movement only by the beak along the quadrants of the row (not along places), only a fixed quadrant and whole items / sign / run.

**Files.** `list_run.txt`, `practical_run.txt`, `practical_driven_run.txt`, `practical_quarter_run.txt`, `practical_rows.jsonl`, `cost_run.txt`, `cost_quarter_run.txt`, `job_para_1-2-34_0000_run.txt`, `job_vis_1-23-4_0000_run.txt`, `floor_probe_run.txt`; scripts `scripts/bruteforcers/short_programs/two_turns.py`, `short_programs_tworot.py`, `tworot_practical.py`.
