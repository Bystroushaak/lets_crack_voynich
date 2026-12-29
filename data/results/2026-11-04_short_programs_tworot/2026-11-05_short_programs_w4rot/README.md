# 2026-11-05 short_programs_w4rot

```toml
name = "short_programs_w4rot"
date = 2026-11-05
what = "Wave 4 of the short-program cracker on f58r: two turns against the static ring 1 (`1|2|34`, `1|23|4`, `12|3|4` and the variants `q`), the kinds two angles per paragraph, one angle from a sum, fixed cuts, `any`, turns driven by a visible and a hidden mark (531 jobs, 22,499 programs); floor with the Latin text and a tolerant second tier; a comparison of each program with its twin with one turn from wave 1."
question = "Among the short programs with two turns, is there one whose reading of f58r is readable text? Do two turns add anything beyond what simply more tables give?"
measure = "Floor (short_programs_tworot_floor.py): ordering by V (bits of the best path of the page), gain_order and gain_words are z-scored over the median / MAD of the family (family of wave 1 · kind of job · space); candidate = both gains > 0, gain per letter over pieces and atoms, >= 200 letters, z >= 3 in both, not `any`. Twins (tworot_twins.py): the same program without `^…` and `%…` in wave 1, difference of V, words_read, gain_words, gain_order and V of all three nulls."
null = "scoring.py: the same pieces out of order (dealt), the atoms of the paragraph dealt among the words (atoms), whole words (words); the same program, the same code, the same freedom."
control = "Practical test of the wave I276 (two angles 5 of 6 plants in 1st place, without scribe errors), floor with --gate and --tolerant (I272)."
script = "scripts/bruteforcers/short_programs/short_programs_tworot.py"
commit = "e52272ed"
verdict = "weak"
result = "Nothing readable on f58r: of 22,499 programs floor straightened 9,123, 149 under 50 letters, 13,227 dropped by the filter; 15 candidates by numbers (8 hidden turn, 4 one angle, 3 visible; e.g. `q1+opposite+find4+thread1+sign^1.2.34%place.driven` `uds acesorts odes acoda mit`), the best 10 by V are `any` (`nem cesqs peqcs ememescs`, `bin tiins tintu isintitu tintin`), none of it is Latin. Two turns add nothing beyond the freedom: over 5,032 twins they raise V by a median of +841 bits and the nulls by +838 / +667 / +859, the gains do not move (gain_words −5.6, rises in 47 %), the atoms dealt among the words read the same as the text (like H2 on f66r); the candidates are the upper tail of that spread. The best V without `any` (−8,027.0) is under wave 1 (−7,996.9)."
facts = ["I280"]
files = ["floor_w4_summary.txt", "twins_run.txt"]
data_in_git = false
filled = "by hand (agent zapis_w4, write-up of wave 4, 5 Nov 2026)"
```

**What ran.** The whole of wave 4 per `../README.md` (preparation, practical test, cost, jobs): 531 jobs `short_programs_w4rot{para,sum,any,cut,vis,hid}_*`, job code `e52272ed`; seven jobs `cut` crashed on an empty book (a program that writes nothing under its turns) and after the fix `5f2733ce` ran again. The run 5 Nov 7:06 to 22:50, all 531 checkpoints have the registration `04b1e2e0…` and the fingerprint of the reading layer `4d68a45d` (reading before `171'`) and are complete. Floor from `data/` with code `2f8f9c4e`: `short_programs_tworot_floor.py 'checkpoints/short_programs_w4rot*.json' --dropped-names --gate --families --tolerant`. The twin comparison `tworot_twins.py` reads only the JSON of the checkpoints.

**By kind** (from the checkpoints; time = the sum of the times in the records, the preparation estimate in brackets):

| kind | jobs | programs | straightened | under 50 letters | dropped (degenerate / reads little) | candidates | core-hours | best by V |
|---|---|---|---|---|---|---|---|---|
| `para` (two angles per paragraph) | 14 | 1,001 | 389 | 1 | 611 (70 / 541) | 0 | 22.3 (14.2) | `q1+opposite+find4+thread1+sign^1.2.34` −8,361.4 `pen ecenorta dera ecora mor` |
| `sum` (one angle from a sum) | 12 | 489 | 212 | 2 | 275 (14 / 261) | 4 | 8.2 (11.0) | `q1+find4+opposite+thread1+sign^12.3.4` −8,979.1 `lon cusa res rcores un` |
| `cut` (fixed cuts) | 198 | 8,434 | 5,480 | 75 | 2,879 (721 / 2,158) | 0 | 194.7 (160.9) | `q1+find4+opposite+thread1+unit^1.2.34` −8,387.4 `pera enia mi mpemi ertus` |
| `vis` (driven by a visible mark) | 103 | 7,007 | 1,545 | 15 | 5,447 (170 / 5,277) | 3 | 122.6 (103.2) | `q3+find4+thread1+sign^1.23.4%gallows.driven` −8,027.0 `eas urasenti uaci tia n` |
| `hid` (driven hidden) | 116 | 5,005 | 1,186 | 32 | 3,787 (449 / 3,338) | 8 | 106.5 (115.1) | `q3+find4+thread1+sign^1.2.34%place.driven` −8,081.7 `sad amarentu iore urire ser` |
| `any` | 88 | 563 | 311 | 24 | 228 (6 / 222) | 0 (`any` gives no candidate) | 37.2 (86.9) | `any+find3+opposite+thread1+sign^1.2.34` −6,938.3 `nem cesqs peqcs ememescs` |
| total | 531 | 22,499 | 9,123 | 149 | 13,227 (1,430 / 11,797) | 15 | 491.5 (~491) | |

The best V without `any` (−8,027.0) is under wave 1 (−7,996.9, `place.driven+below+opposite+bench2+sign`, I268); the best `any` (−6,938.3) under the best `any` of wave 1 (−5,629.0, `any+opposite2+above+bench2+unit`). The prediction of the registration ("two turns read more words because they have more tables, so V is higher for that reason alone; no candidate") came true in the first half, not in the second: there are 15 candidates, none Latin.

**Candidates by numbers and their twins** (`twins_run.txt`; floor formally "undecided, a candidate must read a second page"; twin = the same program with one turn, 273 settings, wave 1; tables = different tables of the program of wave 4; words = words_read of the text, in brackets the atoms dealt among the words; Latin = the first words read of paragraph 1):

| program | kind | tables | V two / one | words two / one | gain_words two / one | Latin |
|---|---|---|---|---|---|---|
| `q1+opposite+find4+thread1+sign^1.2.34%place.driven` | hid | 7,719 | −8,104.5 / −10,736.5 | 0.601 (0.563) / 0.405 (0.472) | 276.6 / −52.2 | `uds acesorts odes acoda mit` |
| `q1+opposite+find4+thread1+sign^1.23.4%place.driven` | hid | 3,886 | −8,145.8 / −10,736.5 | 0.595 (0.566) / 0.405 (0.472) | 149.3 / −52.2 | `ren uean ecute dit buedit` |
| `q2+find4+opposite+thread1+sign^1.2.34%place.driven` | hid | 7,777 | −8,164.1 / −10,179.7 | 0.571 (0.550) / 0.485 (0.531) | 357.5 / −54.3 | `tan ruedston mita ruanu lin` |
| `q1+find4+thread1+bench2+sign^1.2.34q%place.driven` | hid | 139 | −8,772.5 / −11,788.0 | 0.453 (0.456) / 0.292 (0.375) | 161.3 / −14.1 | `cui rues mde orural at` |
| `q3+find4+opposite+thread1+sign^1.2.34q%prev.letter` | hid | 122 | −9,048.7 / −11,774.9 | 0.402 (0.437) / 0.284 (0.319) | 194.9 / 91.7 | `cat cume s at uice` |
| `q3+find4+thread1+sign^12.3.4` | sum | 571 | −9,112.1 / −10,954.0 | 0.528 (0.536) / 0.381 (0.413) | 231.4 / 15.8 | `ecenorta pera ecora mor` |
| `q2+find4+thread1+sign^1.2.34q%place.driven` | hid | 130 | −9,211.0 / −10,613.5 | 0.373 (0.391) / 0.445 (0.458) | 198.3 / −178.8 | `ndi e pe ase eri` |
| `q2+opposite+find4+thread1+sign^12.3.4` | sum | 668 | −9,269.8 / −11,571.7 | 0.485 (0.542) / 0.327 (0.429) | 156.2 / 226.1 | `res dema con cdecum es` |
| `q1+find4+thread1+sign^12.3.4` | sum | 586 | −9,284.2 / −11,700.8 | 0.504 (0.544) / 0.306 (0.362) | 188.1 / 63.0 | `cen terxa texter pos` |
| `q1+find4+opposite+thread1+sign^1.23.4q%next.letter` | hid | 38 | −9,340.0 / −10,648.8 | 0.354 (0.357) / 0.405 (0.483) | 169.7 / 107.6 | `ban esteu c lliuit ia` |
| `q4+find3+opposite+thread1+sign^1.2.34q%opp.letter` | hid | 53 | −9,708.3 / −12,732.0 | 0.298 (0.306) / 0.188 (0.335) | 168.9 / 4.9 | `ios llla tin aris trin` |
| `q1+thread4+sign^12.3.4` | sum | 507 | −9,968.0 / −10,994.2 | 0.400 (0.442) / 0.383 (0.432) | 146.5 / 62.0 | `pone rmine tin tprtin` |
| `q3+find4+above+sign^12.3.4%opp.line` | vis | 579 | −10,096.5 / −12,021.7 | 0.391 (0.424) / 0.263 (0.332) | 327.9 / −160.8 | `pen terxa ecenorta texter ecora` |
| `q3+find4+thread1+bench2+sign^1.23.4q%opp.line` | vis | 50 | −10,619.9 / −10,945.1 | 0.316 (0.343) / 0.381 (0.405) | 310.3 / 16.0 | `cen pema ue s gpue` |
| `q2+find4+opposite+thread1+sign^1.2.34%prev.line` | vis | 7,777 | −10,744.1 / −10,179.7 | 0.300 (0.306) / 0.485 (0.531) | 488.5 / −54.3 | `ind agrano ri uni eno` |

Not one is Latin; `ecenorta … ecora mor` is also read by wave 3 of the cuts and the wave of the e/i clocks (I274, I279). None of the 13 different twins was a candidate of wave 1. The candidates have V +325 to +3,024 bits above the twin (one −564), but the nulls of the same program rise almost as much (for the first +2,632 against +2,255 / +2,416 / +2,303 for `dealt` / `atoms` / `words`). Tolerant second tier: the candidates 0.30 to 0.60 → 0.55 to 0.85 of words, the Latin does not improve.

**The best 10 by V** are all `any` (−6,938.3 to −7,508.2; 562 to 37,888 tables, they read 0.81 to 1.00 of words, atoms 0.77 to 0.94): `nem cesqs peqcs ememescs` (#1), `osu mstua mpuma tatumuma` (#2), `bin tiins tintu isintitu tintin` (#3), `pan ianbi fabib aeanenib` (#4). Twins −8,771.0 to −14,117.3, words 0.43 to 0.78. Floor of waves 1 to 3 puts `any` into a table of its own ("inflated numbers"), floor of wave 4 does not; it changes nothing for the candidates (the rule `any` excludes). **The best 10 without `any`** (−8,027.0 to −8,164.1) are the driven turns of the full spaces `1|2|34` and `1|23|4` (3,818 to 9,112 tables), twins −10,179.7 to −10,954.0; V +2,016 to +2,927, nulls +1,604 to +3,218, gain_words 73.8 to 357.5 against −54.3 to 107.6.

**Do two turns add anything beyond more tables? No.** All 5,032 programs of wave 4 that have a straightened twin in wave 1 (4,091 have no twin: 2,727 fixed cuts `first`, `last`, `dropfirst`, which are not in the checkpoints of waves 1 and 3, the cuts of wave 3 are driven by a state and do not match by name; 1,364 twins were dropped by the filter in wave 1 or read under 50 letters), differences two turns minus one, medians:

| kind | pairs | V | V `dealt` | V `atoms` | V `words` | gain_order (rises / p90) | gain_words (rises / p90) | words of text / atoms | words − atoms, two / one |
|---|---|---|---|---|---|---|---|---|---|
| `para` | 285 | +1,501.6 | +1,555.1 | +1,348.0 | +1,547.2 | +33.9 (57 % / +407.7) | +5.0 (52 % / +232.9) | +0.080 / +0.080 | −0.051 / −0.059 |
| `sum` | 181 | +1,184.6 | +1,242.4 | +1,001.8 | +1,210.4 | −21.7 (43 % / +173.6) | −4.8 (46 % / +145.6) | +0.003 / +0.016 | −0.064 / −0.062 |
| `cut` | 1,957 | +266.1 | +260.3 | +299.8 | +269.7 | +17.2 (57 % / +186.1) | +3.2 (52 % / +127.5) | +0.032 / +0.035 | −0.024 / −0.027 |
| `vis` | 1,386 | +857.2 | +889.3 | +437.9 | +873.3 | −79.7 (36 % / +177.8) | −35.7 (39 % / +171.6) | −0.023 / −0.048 | −0.062 / −0.067 |
| `hid` | 1,010 | +2,239.9 | +2,217.5 | +2,310.5 | +2,237.0 | −21.4 (45 % / +261.0) | −0.9 (50 % / +151.2) | +0.008 / −0.022 | −0.048 / −0.067 |
| `any` | 213 | +1,594.5 | +1,177.8 | +1,246.6 | +1,693.3 | +658.8 (61 % / +3,029.6) | −87.1 (43 % / +1,344.4) | +0.059 / +0.064 | −0.040 / −0.035 |
| total | 5,032 | +841.4 | +838.4 | +666.6 | +859.0 | −6.0 (48 % / +244.5) | −5.6 (47 % / +163.0) | +0.011 / +0.011 | −0.046 / −0.051 |

The second turn raises V of the text and of all three nulls by the same amount, the gains stand at zero and rise in roughly half of the pairs. The candidates (gain_words above the twin by +62 to +543 bits, one by −70) lie at p90 of the spread of their kind and above it: what floor selects from ≥ 3 is the upper tail of symmetric noise, not programs that the second turn helped. The freedom is not only the number of tables: driven turns with 38 to 139 tables (fewer than the 273 settings of one turn) raise V by +325 to +3,024, because they change the table inside the paragraph.

**The same as H2 on f66r** (`../../2026-11-05_h2_tworot/`: two turns read f66r at 53 %, a text with the units scattered among the words the same). Here the field `atoms` (atoms of the paragraph dealt among its words, the same program and freedom): the atoms read a median of 0.046 words more than the text with two turns and 0.051 more with one; the second turn adds +0.011 to the text and to the atoms. For the candidates the atoms read more than the text in 12 of 15; the text leads only in three `place.driven` full spaces (by 0.02 to 0.04). The reading of f58r does not stand on the structure of words, neither with one nor with two turns.

**Words on `q-`** (28 on f58r): of the 195 printed, 47 read at least one (22 without `any`), of the candidates 4 (`…^1.2.34%place.driven` 12 words, `…bench2+sign^1.23.4q%opp.line` 11), always with one or two letters. Over the wave (the field `qo`): at least one 1,193 of 9,123, of which 1,074 with the same letter, 14 or more 44 (25 `any`), without `any` the most 18 (`q3+find4+opposite+thread1+sign^1.2.34`).

**Limits.** One page (f58r, his reading; the manuscript in the printout still with `sh` as the bench `s|r|d|y`, T139), the reading of the wheel before `171'` (fingerprint `4d68a45d`; since `7b062d55` the checkpoints of waves 1 to 4 are read only by the code before it). The list of programs of wave 1 (aliases under 273 settings), beak targets only items, a pair as drawn in two turns is not there. The check I276 without scribe errors; a practical test over 2 to 3 programs per layout, a driven turn over a single program. A twin is by name only; pairs without a twin (4,091, mainly fixed cuts from the edge) have no comparison. Hence "nothing" = weak, not no; "two turns add nothing" holds for this page and this list.

**Files.** `floor_w4_summary.txt` (an extract of the floor printout: registration, dropped by family and reason, families, tables by V, gain_order and gain_words, readings #1 to #10 and 15 candidates with the setting, Latin, words on `q-` and the tolerant reading, verdict), `twins_run.txt` (twins of the candidates, the best 10 by V with `any` and without, all pairs by kind). The whole printout `floor_w4_run.txt` (2.1 MB, 18,782 lines: in addition the dropped programs by name, readings #11 to #60 and the best of the families #73 to #195) is only in the synchronized folder, not in git (`.gitignore`). The comparison script `scripts/bruteforcers/short_programs/tworot_twins.py`.
