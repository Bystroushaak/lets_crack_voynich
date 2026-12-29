# 2026-11-04 short_programs_w2

```toml
name = "short_programs_w2"
date = 2026-11-04
what = "Wave 2 of the short-program cracker on f58r: the programs of wave 1 with an e/i step per paragraph (`opposite`, `i+1`, `i-1`; 140 jobs, 13,756 programs over a fixed quadrant, fixed cuts by the thread, paths +1 / −1 / +2 and driven ones); floor with the Latin text of the best, of the candidates and of the best program of each family over the f58r words. A fix of floor: it reads the record under the settings that the job chose."
question = "Among the short programs with an e/i step per paragraph, is there one whose reading of f58r is readable text?"
measure = "Floor (short_programs_ei_floor.py): ordering by V (bits of the best path of the page), gain_order and gain_words are z-scored over the median / MAD of the family (family of wave 1 · variant); candidate = both gains > 0, gain per letter over pieces and atoms, >= 200 letters, z >= 3 in both. Readability of the Latin of paragraph 1 by eye."
null = "scoring.py: the same pieces out of order (dealt), whole words (words), atoms; the same program, the same code."
control = "Practical test of wave 2 (I267): a planted program with a step readable in 1st place 10 of 10, without plugging in the step 3 of 10; without scribe errors, the power only in a favourable draw (I260, I261). Floor with --gate."
script = "scripts/bruteforcers/short_programs/short_programs_ei.py"
commit = "63d590e4"
verdict = "weak"
result = "Nothing readable on f58r: of 13,756 programs floor straightened 4,268, 205 under 50 letters, 9,283 dropped by the filter; four candidates by numbers (`q2+below+opposite+unit~opposite@para` `lad amaderu ameu te`, `q1+find3+opposite+thread1+unit~i-1@para`, `q4+thread4+unit~i+1@para`, `prev.line+opposite+find4+thread1+sign~opposite@para`), the first five by V (`uisi consi des`, `lena ecera uer`, `teta musta net`) and not even the best of the 32 families are Latin. Almost nobody used the step: a varied paragraph has 260 of 4,455 readings, of the best 32 families 1. \"Nothing\" is weak, not no: one page, 1 to 3 steps, the step only per paragraph, without scribe errors."
facts = ["I269"]
files = ["floor_w2_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, 4 Nov 2026)"
```

**What ran.** Wave 2 per `../2026-11-03_ei_wave2/README.md`, section "Wave 2": the programs of wave 1 with an e/i step per paragraph (book = the setting twice, copied and varied, the state of the paragraph is chosen at its start as a setting; `ei_step.ParaProgram`, name `<program>~<variant>@para`), f58r in his reading, P-A, gap `letter`, nonsense filter; job code `ab525d81`, registration `795b9410…`, all 140 checkpoints have it. Floor from `data/`: `short_programs_ei_floor.py 'checkpoints/short_programs_w2*.json' --dropped-names --gate --families` (`floor_w2_run.txt`: dropped by name, families, tables, 92 readings = the 50 best by V, 10 by gain_words, 4 candidates, the best of each family), floor code `63d590e4`.

**A fix of floor before this run (4 Nov).** When reading a record floor chose the settings of the paragraphs again (`straighten.read_under` chose a table for each paragraph by the search target with the final key), whereas the job chose them during the search with an earlier key (and at the paths over re-read streams). Where the target with the final key wants another table, a different V comes out and floor stopped: `gallowsplace.driven+below+sign~opposite@para` −8,394.86 under [302, 130, 130] against −8,265.64 of the job under [130, 130, 130]. The job counted correctly: the same program recomputed on x86 gives −8,265.64, the same settings and the same key (the job ran on x86); wave 1 on aarch64 repeated the same (`../2026-11-03_short_programs_w1/README.md`). Under the settings from the record the V of the job comes out in 389 of 389 checked records of wave 1. Floor now reads under the settings of the record (`read_under(…, settings)`, a paragraph with −1 is rejected; no record of either wave has −1), test `test_the_floor_reads_under_the_settings_the_job_chose_not_under_new_ones` and integration `test_a_record_of_f58r_is_read_back_to_its_value` (`para+opposite+find1+thread4+item`: the job −13,114.89 under [83, 111, 163], the new choice [83, 111, 165] −13,099.86). The order, z, candidates and records in the checkpoints do not change, no recomputation is needed; the only change is that floor reads every program and does not stop.

**By job family** (read = straightened programs in floor; under 50 letters = straightened but with fewer than 50 letters; dropped = nonsense filter):

| job family | variant | jobs | programs | read | under 50 letters | dropped by filter |
|---|---|---|---|---|---|---|
| `w2fix` (fixed quadrant) | `opposite` / `i+1` / `i-1` | 2 / 2 / 1 | 422 / 642 / 445 | 178 / 84 / 29 | 0 / 0 / 0 | 244 / 558 / 416 |
| `w2cut` (fixed cuts by the thread) | `opposite` / `i+1` / `i-1` | 13 / 25 / 17 | 697 / 1,522 / 984 | 566 / 959 / 638 | 7 / 22 / 19 | 124 / 541 / 327 |
| `w2step` (paths +1 / −1 / +2) | `opposite` / `i+1` / `i-1` | 33 / 8 / 13 | 2,394 / 1,926 / 1,494 | 768 / 216 / 91 | 88 / 21 / 23 | 1,538 / 1,689 / 1,380 |
| `w2drive` (driven paths) | `opposite` / `i+1` / `i-1` | 17 / 5 / 4 | 1,330 / 1,070 / 830 | 510 / 148 / 81 | 12 / 7 / 6 | 808 / 915 / 743 |
| total | | 140 | 13,756 | 4,268 | 205 | 9,283 |

**Candidates by numbers** (z = gain_order / gain_words over the family; Latin of paragraph 1 over the f58r words in the wheel alphabet, pieces divided by `.`):

| program | family (programs) | z | letters | words read | rank in the family by V | Latin of paragraph 1 |
|---|---|---|---|---|---|---|
| `q2+below+opposite+unit~opposite@para` | `quarter · unit · opposite` (145) | 5.27 / 5.40 | 648 | 0.52 | 2nd | `lad amaderu ameu te` over `k.o.r … o.t.o.r.al.ch.y … o.t.al.y d.al`; paragraphs 1 and 3 varied |
| `q1+find3+opposite+thread1+unit~i-1@para` | `quarter · unit · i-1` (168) | 3.51 / 3.61 | 482 | 0.42 | 11th | `atamode atue ru rcaru` |
| `q4+thread4+unit~i+1@para` | `quarter · unit · i+1` (293) | 3.27 / 3.33 | 410 | 0.36 | 33rd | `prie ti tsati`, `ulue ri eri ero` |
| `prev.line+opposite+find4+thread1+sign~opposite@para` | `walk by line · opposite` (241) | 3.83 / 4.02 | 407 | 0.31 | 12th | `ratgu lagru ragrat latu set` |

Not one is Latin. Floor formally says "undecided, a candidate must read a second page"; the first page they read as nonsense.

**The best by V** are driven paths with the output sign under the thread, all three paragraphs copied (the step unused): 1. `place.driven+below+opposite+bench2+sign~opposite@para` (−8,018.35) `uisi consi des cuidon`, 2. `gallows.driven+find4+above+opposite+sign~opposite@para` (−8,095.04) `lena ecera uer ulouer`, 3. `place.driven+below+opposite+sign~opposite@para` (−8,156.38) `teta musta net ntenit`. The same program as the 1st without the step has in wave 1 V −7,996.9 (`biti odati cet`): with the doubled book the straightener found it 21 bits worse.

**The best of each family** (32 families = family of wave 1 · variant; "var." = how many paragraphs it reads varied; Latin = the first five words read of paragraph 1):

| family | programs | best by V | V | var. | Latin |
|---|---|---|---|---|---|
| `driven · i+1` | 148 | `gallowsplace.driven+thread4+bench2+item~i+1@para` | −10,306.2 | 0 | `cti i ti bu ode` |
| `driven · i-1` | 81 | `gallowsplace.driven+thread4+bench2+item~i-1@para` | −10,287.0 | 0 | `cau n au dn ore` |
| `driven · opposite` | 510 | `place.driven+below+opposite+bench2+sign~opposite@para` | −8,018.4 | 0 | `pat uisi consi des cuidon` |
| `quarter · after · i+1` | 203 | `q2+below+after~i+1@para` | −11,282.3 | 0 | `setu m er seti scu` |
| `quarter · after · i-1` | 139 | `q2+find4+find1+thread3+after~i-1@para` | −11,300.5 | 0 | `tis um i si tis` |
| `quarter · after · opposite` | 112 | `q2+below+bench2+after~opposite@para` | −11,297.1 | 0 | `seta r en seti sca` |
| `quarter · afterx · i+1` | 10 | `q2+find4+thread1+bench2+afterx~i+1@para` | −11,819.7 | 0 | `de s u s se` |
| `quarter · afterx · i-1` | 8 | `q2+find4+thread1+bench2+afterx~i-1@para` | −11,812.6 | 0 | `pe t i t te` |
| `quarter · before · i+1` | 149 | `q2+opposite+thread4+bench2+before~i+1@para` | −10,623.5 | 3 | `erina tin es rin arin` |
| `quarter · before · i-1` | 87 | `q1+opposite+thread4+bench2+before~i-1@para` | −10,740.8 | 0 | `erumo cum et ho rum` |
| `quarter · before · opposite` | 108 | `q1+thread4+bench2+before~opposite@para` | −10,710.3 | 0 | `etuma cum en tum atum` |
| `quarter · i+1` | 84 | `q1+opposite+prev2+find4+item~i+1@para` | −11,418.7 | 0 | `d icia ant s enied` |
| `quarter · i-1` | 29 | `q1+opposite+thread4+bench2+item~i-1@para` | −11,666.8 | 0 | `en da ari c ert` |
| `quarter · opposite` | 178 | `q2+below+bench2+sign~opposite@para` | −8,331.8 | 0 | `len ecenorta dera ecora mor` |
| `quarter · unit · i+1` | 293 | `q2+below+unit~i+1@para` | −8,930.8 | 0 | `nab atabore atde md mlamd` |
| `quarter · unit · i-1` | 168 | `q2+below+unit~i-1@para` | −8,894.2 | 0 | `rex enexitu endu si slesd` |
| `quarter · unit · opposite` | 145 | `q2+below+unit~opposite@para` | −8,789.6 | 0 | `men esenita esia rp rderp` |
| `quarter · unitafter · i+1` | 228 | `q1+find4+find3+find4+unitafter~i+1@para` | −10,751.1 | 0 | `enta rt nt ant ani` |
| `quarter · unitafter · i-1` | 159 | `q3+find4+opposite+thread1+unitafter~i-1@para` | −10,824.0 | 0 | `sum at q atth r` |
| `quarter · unitafter · opposite` | 124 | `q3+find4+opposite+thread1+unitafter~opposite@para` | −10,824.3 | 0 | `sum at q atth r` |
| `quarter · unitbefore · i+1` | 76 | `q1+opposite+thread4+bench2+unitbefore~i+1@para` | −10,861.8 | 0 | `aperi ter per iber ibu` |
| `quarter · unitbefore · i-1` | 77 | `q1+thread4+bench2+unitbefore~i-1@para` | −10,868.2 | 0 | `ametu set met umet umc` |
| `quarter · unitbefore · opposite` | 77 | `q1+opposite+thread4+bench2+unitbefore~opposite@para` | −10,869.8 | 0 | `eruma cum rum arum ari` |
| `walk by letter · i+1` | 86 | `next.letter+opposite+opposite2+find4+item~i+1@para` | −10,409.1 | 0 | `net m et uuni ist` |
| `walk by letter · i-1` | 45 | `prev.letter+thread4+bench2+item~i-1@para` | −10,550.9 | 0 | `b em po s o` |
| `walk by letter · opposite` | 301 | `prev.letter+find4+opposite+thread1+sign~opposite@para` | −8,512.9 | 0 | `len erenistq uora uic a` |
| `walk by line · i+1` | 69 | `opp.line+opposite+opposite2+find4+item~i+1@para` | −11,482.6 | 0 | `d icia ant s enied` |
| `walk by line · i-1` | 27 | `opp.line+thread4+bench2+item~i-1@para` | −12,019.5 | 0 | `ms m u ent ent` |
| `walk by line · opposite` | 241 | `opp.line+below+sign~opposite@para` | −9,767.4 | 0 | `aenu edinu min umauer at` |
| `walk by word · i+1` | 61 | `opp.word+opposite+prev2+find4+item~i+1@para` | −11,496.3 | 0 | `m edet tri s oreom` |
| `walk by word · i-1` | 19 | `opp.word+thread4+bench2+item~i-1@para` | −12,022.2 | 0 | `per er ust e est` |
| `walk by word · opposite` | 226 | `opp.word+below+sign~opposite@para` | −9,698.6 | 0 | `lor oetu omeni dat doedat` |

No family reads Latin.

**The e/i step.** Readings with at least one varied paragraph are had by 260 of 4,455 programs with V (5.8 %), of the 92 read by floor 5, of the 32 best families 1. Against the same program without a step from wave 1 (4,392 pairs): V higher 3,429, the same 86, lower 877, median +57 bits. The raising of V is mostly extra freedom (the registration predicted it); the lower V of 877 programs whose book contains the copy is a loss of the straightener in the doubled space of settings, not a property of the manuscript.

**Words on `q-`.** There are 28 of them on f58r. Of the 92 read by floor 1 reads at least one (3 words, all with the same place of the row); over the whole wave (the field `qo` in the checkpoints) 91 of 4,268 straightened, 14 or more 4, the most 16 (`q4+find3+thread1+bench2+sign~opposite@para`), all with the same place of the row 74 of 91.

**Limits.** One page (f58r, his reading; the manuscript read still with `sh` as the bench `s|r|d|y`, header of the printout, switch T139). Programs of wave 1 (1 to 3 steps) with the e/i step only per paragraph (without the hours letter, word, line, quadrant), variants `opposite`, `i+1`, `i-1` (without `e±1`), fixed cuts only by the thread, setting per paragraph. The check has power only in a favourable draw and without scribe errors (I260, I261, I267). Hence "nothing" = weak, not no.

**Files.** `floor_w2_run.txt` (floor with `--dropped-names --gate --families`: dropped programs by name, families, tables by V, gain_order and gain_words, 92 readings with the setting and the state of the paragraphs, the Latin of paragraph 1 and words on `q-`).
