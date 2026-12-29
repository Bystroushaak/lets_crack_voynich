# 2026-11-05 short_programs_w3ei

```toml
name = "short_programs_w3ei"
date = 2026-11-05
what = "Wave of e/i clocks of the short-program cracker on f58r, subset word and line clock with period 2 (the e/i step as a VM2 register, the hour of the word or line, pattern 01; variants `opposite`, `i+1`, `i-1`, `e+1`, `e-1`; fixed quadrant, fixed cuts, paths +1 / −1 / +2; 347 jobs, 41,758 programs in 110 families); floor with the Latin text of the best, of the candidates and of the best program of each family over the f58r words, with a tolerant second tier."
question = "Among the short programs with an e/i step by the hour of the word or line, is there one whose reading of f58r is readable text?"
measure = "Floor (short_programs_eiclock_floor.py): ordering by V (bits of the best path of the page), gain_order and gain_words are z-scored over the median / MAD of the family (family of wave 1 · variant@clock); candidate = both gains > 0, gain per letter over pieces and atoms, >= 200 letters, z >= 3 in both. Readability of the Latin of paragraph 1 by eye, exactly and with scribe error tolerance (I272)."
null = "scoring.py: the same pieces out of order (dealt), whole words (words), atoms; the same program, the same code."
control = "Practical test of the clocks (I271): a planted program with a clock readable in 1st place in 11 of 12 plants, without the step 5 of 6 as before; without scribe errors. Floor with --gate."
script = "scripts/bruteforcers/short_programs/short_programs_eiclock.py"
commit = "277b4893"
verdict = "weak"
result = "Nothing readable on f58r: of 41,758 programs floor straightened 13,847, 791 under 50 letters, 27,120 dropped by the filter; 19 candidates by numbers (13 fixed quadrant, 3 fixed cuts, 3 paths; e.g. `q1+below+bench2+sign~e-1@line:01` `mes eresinta dena erina tin`), 1st by V `opp.letter+below+sign~e-1@line:01` −8,478.5 `bem etemusco lesi atero ler` and not even the best of the 100 families are Latin; the best V is under waves 1 to 3, the tolerance adds words, not sense, no printed program reads the words on `q-`. \"Nothing\" is weak, not no: one page, only the hour of the word and line with period 2, a check without scribe errors; the rest of the wave (~6,966 of the ~7,315 core-hours of the estimate) did not run."
facts = ["I279"]
files = ["floor_w3ei_summary.txt", "families_best.tsv"]
data_in_git = false
filled = "by hand (agent zapis_ei, write-up of the e/i clock wave, 5 Nov 2026)"
```

**What ran.** A subset of wave 3 of the e/i clocks per `../README.md` (preparation, practical test, cost, jobs): the e/i step is a VM2 reading register next to the setting, shifted by the hour of the word or line with period 2 (pattern 01: copied, varied; free start of the paragraph), variants `opposite`, `i±1`, `e±1`; only the kinds fixed quadrant, fixed cuts and paths +1 / −1 / +2 (driven paths have only the quadrant clock, they are not here). Jobs selected from the job files of the preparation by grep `_(word|line)2_` (347: `w3eifix` 20, `w3eicut` 139, `w3eistep` 188) finished 4 Nov ~19:40 to 5 Nov ~7:00, job code `3bbc4a8c`, registration `a0e6853b…`, all 347 checkpoints have it and are complete. Floor from `data/`: `short_programs_eiclock_floor.py 'checkpoints/short_programs_w3ei*.json' --dropped-names --gate --families --tolerant` (floor code `277b4893`).

**By kind** (straightened = floor read, >= 50 letters; under 50 letters = read but shorter; dropped = nonsense filter; families = with at least one straightened program; programs and under 50 letters by kind from the checkpoints, the rest from the printout):

| kind | families (with straightened) | jobs | programs | straightened | under 50 letters | dropped by filter | candidates | best by V |
|---|---|---|---|---|---|---|---|---|
| fixed quadrant | 10 (10) | 20 | 6,352 | 1,404 | 49 | 4,899 (degenerate 116, reads little 4,783) | 13 | `q2+below+bench2+sign~e-1@line:01` −8,606.0 `pen ecenorta dera ecora mor` |
| fixed cuts | 70 (60) | 139 | 12,366 | 7,330 | 275 | 4,761 (1,051 / 3,710) | 3 | `q2+below+unit~i-1@word:01` −8,950.5 `mul usuleti uspi re rdure ul` |
| paths +1 / −1 / +2 | 30 (30) | 188 | 23,040 | 5,113 | 467 | 17,460 (592 / 16,868) | 3 | `opp.letter+below+sign~e-1@line:01` −8,478.5 `bem etemusco lesi atero ler lleius` |
| total | 110 (100) | 347 | 41,758 | 13,847 | 791 | 27,120 | 19 | |

The best V of the wave (−8,478.5) is under wave 1 (−7,996.9, I268), wave 2 (−8,018.35, I269) and wave 3 of the cuts (−8,282.1, I274): the e/i step by word or line did not improve the reading of f58r. Best by variant: `e-1` −8,478.5, `e+1` −8,506.0, `i-1` −8,950.5, `opposite` −8,971.2, `i+1` −9,137.2; by clock line −8,478.5, word −8,506.0. The sum of the times in the records is ~521 core-hours (fixed quadrant 47, cuts 220, paths 254; the preparation estimate 349 = 21 / 139 / 189).

**How many programs used the step** is not printed by floor. A substitute from the checkpoints: of 7,118 pairs that differ only in the clock (`@word` against `@line`, the same base and variant, both straightened), 6,779 have a different V and 339 the same; for the same ones the step probably changed nothing (printed `#9` / `#10` `mes eresinth dura dic a us tib`, candidates `#64` / `#72`). Unlike wave 2 (a varied paragraph in 260 of 4,455 readings), here the step shows in the reading of most programs.

**Candidates by numbers** (19; floor formally "undecided, a candidate must read a second page"; the registration predicted there would be none; Latin = the first words read of paragraph 1, words read exactly → with tolerance):

| program | family | words | Latin |
|---|---|---|---|
| `q2+below+bench2+sign~e+1@line:01` | `quarter · e+1@line2` | 0.601 → 0.794 | `lem etemorca dera etura tur tdetur em` |
| `q1+opposite+thread4+unitbefore~e-1@line:01` | `quarter · unitbefore · e-1@line2` | 0.249 → 0.525 | `erumo cum rum orum ora erumo n` |
| `q4+opposite+next2+find4+unitafter~e-1@line:01` | `quarter · unitafter · e-1@line2` | 0.220 → 0.582 | `lam arie ti n am ulue ri` |
| `q4+opposite+prev2+find4+unitafter~e-1@word:01` | `quarter · unitafter · e-1@word2` | 0.220 → 0.585 | `nem estu at q em iniu st` |
| `q1+below+bench2+sign~e-1@line:01` | `quarter · e-1@line2` | 0.499 → 0.662 | `mes eresinta dena erina tin tdetin es` |
| `q2+find4+opposite+thread1+sign~e-1@line:01` | `quarter · e-1@line2` | 0.445 → 0.740 | `cen pera mor mpemor en ton ertecor` |
| `q2+opposite+thread4+sign~e-1@line:01` | `quarter · e-1@line2` | 0.386 → 0.633 | `mon datu alitu ret rdoret an lit` |
| `q4+below+bench2+sign~e-1@line:01` | `quarter · e-1@line2` | 0.493 → 0.662 | `mes eresinca dena erina tin tdetin es` |
| `q1+find4+above+opposite+sign~e-1@line:01` | `quarter · e-1@line2` | 0.520 → 0.721 | `ecenorta lera ecora mor mlemor en ton` |
| `q4+find4+opposite+thread1+sign~e+1@line:01` | `quarter · e+1@line2` | 0.391 → 0.724 | `tusla culta tultus cusa res rcures um` |
| `q2+find4+opposite+thread1+sign~e+1@line:01` | `quarter · e+1@line2` | 0.456 → 0.756 | `cen pera mor mpemor en ica ton` |
| `q4+thread4+sign~e+1@line:01` | `quarter · e+1@line2` | 0.410 → 0.740 | `mur cuti useti det scuset ur ami` |
| `q1+below+bench2+sign~e-1@word:01` | `quarter · e-1@word2` | 0.499 → 0.662 | the same reading as `~e-1@line:01` |
| `q4+opposite+thread4+sign~e-1@word:01` | `quarter · e-1@word2` | 0.410 → 0.756 | `bur cati umeti set scuset ur boli` |
| `q4+opposite+thread4+sign~e+1@word:01` | `quarter · e+1@word2` | 0.415 → 0.740 | `ras cone adine tin tcatin as pore` |
| `q4+find4+thread1+bench2+sign~e+1@word:01` | `quarter · e+1@word2` | 0.424 → 0.735 | `cen mor en ica ertion ton ertecor` |
| `prev.word+find4+above+sign~e+1@line:01` | `walk by word · e+1@line2` | 0.289 → 0.593 | `per tuetin et cia sin d assu` |
| `opp.word+find4+find3+thread1+sign~e+1@line:01` | `walk by word · e+1@line2` | 0.279 → 0.550 | `ten lia cer oncolin p tenca ten` |
| `opp.line+find4+above+opposite+sign~opposite@line:01` | `walk by line · opposite@line2` | 0.373 → 0.563 | `atasumce dame atume rum tr cate atce` |

Not one is Latin. By variant `e-1` 10, `e+1` 8, `opposite` 1, `i±1` none; by clock line 14, word 5. The candidates read for the most part the same as their base without the step: `q1+below+bench2+sign` (a candidate of wave 1 `dena erina tin`) is here three times (`q1` / `q4`, `@line` / `@word`), `ecenorta … ecora mor` is also read by wave 3 of the cuts.

**Best by V** (the first five; 44 of the first 50 are paths by letter, 6 fixed quadrant `q2+below`, all 50 with `sign`): 1. `opp.letter+below+sign~e-1@line:01` −8,478.5 `bem etemusco lesi atero ler lleius`, 2. `prev.letter+find4+opposite+thread1+sign~e+1@word:01` −8,506.0 `mes eresindo tura tic a us dig`, 3. `opp.letter+find4+opposite+thread1+sign~e-1@line:01` −8,509.4 `les teoten decu dic u es tig`, 4. `next.letter+find4+opposite+thread1+sign~e-1@line:01` −8,512.9 `les tonga mepta mena mic a es`, 5. `next.letter+find4+opposite+thread1+sign~e+1@word:01` −8,517.9 `lus compa tuxca tuma tem a us`. Further in the table: `mes eresinth dura dic a us tib` (#9, #10), `lon amonitpe catu emore cor ccauit` (#11).

**Best of each family** (`families_best.tsv`: 100 families with a straightened program, the best by V, words read exactly and with tolerance, the first six words read of paragraph 1). No family reads Latin.

**Tolerant reading** (second tier of I272: key and setting from the exact reading, at most one edit per word, only for unread words; 171 printed programs): words read median 0.381 → 0.625 (0.080 to 0.601 → 0.279 to 0.796), the Latin measure C gets worse in 167 of 171. 16,760 words rescued, of which an inserted unit 11,225, a substitution 4,529, a deleted one 71; the most frequent edits in paragraph 1 `+ch` (257), `+m` (196), `+sh` (193), `+f` (172), `+t` (121), `+[k]` (79), `+q` (58). The rescued words are nonsense: the 1st by V 0.493 → 0.657 of words, `LESCO CACAR LERERIU` is added to `bem etemusco lesi`. The tolerance adds words, not sense, as with waves 1 to 3.

**Words on `q-`.** There are 28 of them on f58r. Of the 171 printed, none reads even one. Over the whole wave (the field `qo` in the checkpoints, 14,545 programs behind the filter): at least one 323, all with the same letter 270, 14 or more 15, the most 17 (`q1+find4+opposite+thread1+sign~e-1@line:01`). The e/i step does not solve `qo-`.

**Limits.** One page (f58r, his reading; the manuscript in the printout still with `sh` as the bench `s|r|d|y`, header of the printout, switch T139). Only the hour of the word and line with period 2 and only fixed quadrant, fixed cuts and paths +1 / −1 / +2; the hour of the letter, periods 3 and 4, the hour of the quadrant, a register next to the path and driven paths did not run (~6,966 of the ~7,315 core-hours of the estimate of the whole wave). The best program of wave 1 (`place.driven…`, a driven path) has no counterpart in this subset, so the comparison of V with wave 1 is an upper bound of the difference. The check I271 without scribe errors; the tolerance is only a second tier over the key from the exact reading. How many programs used the step is not printed by floor (above only a substitute via pairs of clocks). Hence "nothing" = weak, not no.

**Files.** `floor_w3ei_summary.txt` (an extract of the floor printout: registration, dropped by family and reason, families, tables by V, gain_order and gain_words, readings #1 to #7 and 19 candidates with the setting, Latin, words on `q-` and the tolerant reading, verdict), `families_best.tsv` (the best of each family). The whole printout `floor_w3ei_run.txt` (2.5 MB, 16,346 lines: in addition the dropped programs by name, readings #8 to #60 and the best of the families #79 to #171) is only in the synchronized folder, not in git (`.gitignore`).
