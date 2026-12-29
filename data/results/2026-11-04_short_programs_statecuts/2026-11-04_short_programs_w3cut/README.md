# 2026-11-04 short_programs_w3cut

```toml
name = "short_programs_w3cut"
date = 2026-11-04
what = "Wave 3 of the short-program cracker on f58r: cuts driven by a state (`first:A:B` the first piece of the word A, the rest B; `turns:A:B` A and B by letter; 12 rules, only a fixed quadrant; 634 jobs, 44,538 programs in 198 families); floor with the Latin text of the best, of the candidates and of the best program of each family over the f58r words, with a tolerant second tier."
question = "Among the short programs with a cut driven by a state, is there one whose reading of f58r is readable text?"
measure = "Floor (short_programs_statecut_floor.py): ordering by V (bits of the best path of the page), gain_order and gain_words are z-scored over the median / MAD of the family (kind · A · B); candidate = both gains > 0, gain per letter over pieces and atoms, >= 200 letters, z >= 3 in both. Readability of the Latin of paragraph 1 by eye, exactly and with scribe error tolerance (I272)."
null = "scoring.py: the same pieces out of order (dealt), whole words (words), atoms; the same program, the same code."
control = "Practical test of wave 3 (I270): a text with a cut driven by a state readable in 1st place among all 44,538 programs in 12 of 12 plants; without scribe errors, plants only over ring 1. Floor with --gate."
script = "scripts/bruteforcers/short_programs/short_programs_statecut.py"
commit = "277b4893"
verdict = "weak"
result = "Nothing readable on f58r: of 44,538 programs floor straightened 24,774, 3,100 under 50 letters, 16,664 dropped by the filter; 21 candidates by numbers (9 `first`, 12 `turns`; e.g. `q3+opposite+find4+above+first:after:sign` `ematu rit en umat umin`, `q4+opposite+thread4+turns:sign:before` `seta rit rserit`), 1st by V `q2+below+bench2+turns:sign:unit` `len erensta desa ci` and not even the best of the 165 families are Latin, the tolerance adds words, not sense. \"Nothing\" is weak, not no: one page, the state only in the word and by letter, a fixed quadrant, a check without scribe errors."
facts = ["I274"]
files = ["floor_w3_summary.txt", "families_best.tsv"]
data_in_git = false
filled = "by hand (agent blind_v2, write-up of wave 3 of the cuts, 4 Nov 2026)"
```

**What ran.** Wave 3 per `../README.md` (preparation, practical test, cost, jobs): an item under the thread is cut by one of two fixed cuts A, B and the state says which (`first`: the first piece of the word A, the rest B; `turns`: A and B alternate by letter), the phase is a VM2 reading register; only a fixed quadrant, f58r in his reading, P-A, nonsense filter. The jobs `short_programs_w3cutfirst_*` (428) and `short_programs_w3cutturns_*` (206) finished 4 Nov ~20:00, job code `f343a41d`, registration `47ca1975…`, all 634 checkpoints have it and are complete. Floor from `data/`: `short_programs_statecut_floor.py 'checkpoints/short_programs_w3cut*.json' --dropped-names --gate --families --tolerant` (floor code `277b4893`).

**By kind** (straightened = floor read, >= 50 letters; under 50 letters = read but shorter; dropped = nonsense filter; families = with at least one straightened program):

| kind | families (with straightened) | jobs | programs | straightened | under 50 letters | dropped by filter | candidates | best by V |
|---|---|---|---|---|---|---|---|---|
| `first` | 132 (103) | 428 | 29,692 | 14,934 | 2,452 | 12,306 (degenerate 2,476, reads little 9,830) | 9 | `q2+below+first:unit:sign` −8,314.5 `pen ecenorta dera ecora mor` |
| `turns` | 66 (62) | 206 | 14,846 | 9,840 | 648 | 4,358 (degenerate 1,426, reads little 2,932) | 12 | `q2+below+bench2+turns:sign:unit` −8,282.1 `len erensta desa ci` |
| total | 198 (165) | 634 | 44,538 | 24,774 | 3,100 | 16,664 | 21 | |

Without `sign`: the best `turns` `q2+below+bench2+turns:unit:wnext2` −8,715.1 `ral atalice dame ni al ore`, the best `first` `q4+opposite+find4+above+first:wprev2:unit` −9,866.6 `on l cspi si umi semu`. The best V of wave 3 (−8,282.1) is under the best of wave 1 (−7,996.9) and of wave 2 (−8,018.35): the cut driven by a state did not improve the reading of f58r. The sum of the times in the records is ~698 core-hours (`first` 442, `turns` 257; estimate 582).

**Candidates by numbers** (21; floor formally "undecided, a candidate must read a second page"; the registration predicted there would be none; Latin = the first words read of paragraph 1, words read exactly → with tolerance):

| program | family | words | Latin |
|---|---|---|---|
| `q2+below+turns:sign:wnext2` | `turns · sign / wnext2` | 0.477 → 0.794 | `cen erenuta desa erua ms mdems` |
| `q4+opposite+find4+above+turns:sign:unit` | `turns · sign / unit` | 0.485 → 0.796 | `eresunta eruma cum es entius ti arum` |
| `q2+find4+above+turns:sign:unit` | `turns · sign / unit` | 0.485 → 0.796 | the same reading |
| `q3+opposite+find4+above+first:after:sign` | `first · after > sign` | 0.284 → 0.681 | `ematu rit en umat umin` |
| `q2+find4+above+bench2+first:before:sign` | `first · before > sign` | 0.405 → 0.740 | `eresunta eruma cum es entius tus arum` |
| `q1+find4+above+first:item:sign` | `first · item > sign` | 0.190 → 0.651 | `it con es it` |
| `q3+thread4+bench2+first:unit:sign` | `first · unit > sign` | 0.434 → 0.799 | `les dema eruma cum cdecum es ilia` |
| `q1+find4+above+first:unitafter:sign` | `first · unitafter > sign` | 0.284 → 0.678 | `ematu rit en umat umin` |
| `q3+opposite+thread4+first:waround3:wprev2` | `first · waround3 > wprev2` | 0.231 → 0.512 | `ametu ret met umet umi` |
| `q3+opposite+find4+above+first:wnext2:sign` | `first · wnext2 > sign` | 0.276 → 0.727 | `ematu rit en umat umin` |
| `q2+find1+opposite+thread3+first:wnext2:sign` | `first · wnext2 > sign` | 0.233 → 0.611 | `on es entdis entetin` |
| `q2+find4+opposite+thread1+first:wprev2:sign` | `first · wprev2 > sign` | 0.324 → 0.713 | `cem dera tus tdetus em iia` |
| `q3+opposite+thread4+bench2+turns:after:unit` | `turns · after / unit` | 0.263 → 0.539 | `ametu set al met umet umc` |
| `q3+opposite+thread4+bench2+turns:item:before` | `turns · item / before` | 0.265 → 0.539 | `ametu set ar gu met umet umer` |
| `q2+opposite+find4+thread1+turns:sign:after` | `turns · sign / after` | 0.308 → 0.606 | `hab mapr u e an ro msae` |
| `q4+opposite+thread4+turns:sign:before` | `turns · sign / before` | 0.319 → 0.670 | `seta rit rserit en dit adit adin` |
| `q4+opposite+thread4+bench2+turns:sign:before` | `turns · sign / before` | 0.319 → 0.670 | the same reading |
| `q1+below+opposite+bench2+turns:sign:wprev2` | `turns · sign / wprev2` | 0.362 → 0.719 | `lit rise rie um arium it st` |
| `q2+find4+thread1+bench2+turns:unit:unitbefore` | `turns · unit / unitbefore` | 0.271 → 0.555 | `ametu set d ar met umet mo` |
| `q3+opposite+thread4+turns:unitbefore:wnext2` | `turns · unitbefore / wnext2` | 0.265 → 0.595 | `aeti nt ar cet icet icer` |
| `q3+opposite+thread4+bench2+turns:unitbefore:wnext2` | `turns · unitbefore / wnext2` | 0.265 → 0.598 | the same reading |

Not one is Latin. With `sign` 15, without it 6. Pairs and triples with the same reading are the same book over a different base (`bench2`, another quadrant).

**Best by V** (the first five; all with `sign`, all under `q2+below` or `find4+above`): 1. `q2+below+bench2+turns:sign:unit` −8,282.1 `len erensta desa ci en ilia estio`, 2. `q2+below+turns:sign:wnext2` −8,283.5 `cen erenuta desa erua`, 3. `q2+below+turns:sign:unit` −8,293.5 `len ecensta desa rs rders`, 4. `q2+below+first:unit:sign` −8,314.5 `pen ecenorta dera ecora mor`, 5. `q4+opposite+find4+above+turns:sign:unit` −8,348.7 `eresunta eruma cum`. Further in the table: `eremita deia ni` (`q1+below+bench2+turns:sign:unit`), `amateli rdare` (`q4+below+turns:sign:unit`).

**Best of each family** (`families_best.tsv`: 165 families with a straightened program, the best by V, words read exactly and with tolerance, the first six words read of paragraph 1). No family reads Latin. 21 of 165 read the same `ametu set … met umet`, 19 of them through `thread4` (ring 4): on the short items of ring 4 the cuts A and B hardly differ and the state tells nothing apart, as the preparation said; the families differ there by name, not by reading.

**Tolerant reading** (second tier of I272: key and setting from the exact reading, at most one edit per word, only for unread words; 233 printed programs): words read median 0.263 → 0.598 (0.094 to 0.649 → 0.247 to 0.847), the Latin measure C gets worse in 233 of 233. 28,299 words rescued, of which an inserted unit 17,125, a substitution 10,330, a deleted one 463; the most frequent edits in the printout `+ch` (402), `+sh` (351), `+t`, `+m`, `+k`. The rescued words are nonsense: the 1st by V 0.515 → 0.810 of words, `TESTA DETA TETES ERI` is added to `len erensta desa`. The tolerance adds words, not sense, as with waves 1 and 2.

**Words on `q-`.** There are 28 of them on f58r. Of the 233 printed, 12 read at least one, the most 13 (`q4+find4+thread1+turns:sign:unit`, `q2+opposite+find4+thread1+turns:sign:unit`), all with the same place of the key. Over the whole wave (the field `qo` in the checkpoints, 27,874 programs behind the filter): at least one 1,686, all with the same place 1,449, 14 or more 44, the most 17 (`q1+find4+opposite+thread1+first:before:sign`, two places). A cut driven by a state does not solve `qo-`: whoever reads the words on `q-` writes them almost always with one item with `q` (`q` is on the wheel once).

**Limits.** One page (f58r, his reading; the manuscript in the printout still with `sh` as the bench `s|r|d|y`, header of the printout, switch T139). The state only in the word (`first`) and by letter (`turns`), only a fixed quadrant, 12 rules (without rules from the edge of the item, the last piece, `any`); without a combination with a path by quadrants and the e/i step (the e/i clock wave runs separately). The check I270 without scribe errors and only over ring 1; the tolerance is only a second tier over the key from the exact reading. Hence "nothing" = weak, not no.

**Files.** `floor_w3_summary.txt` (an extract of the floor printout: registration, dropped by family and reason, families, tables by V, without `sign`, gain_order and gain_words, readings #1 to #7 and 18 candidates outside the tables with the setting, Latin, the cut A / B by pieces, words on `q-` and the tolerant reading, verdict), `families_best.tsv` (the best of each family). The whole printout `floor_w3_run.txt` (2.4 MB, 22,829 lines: in addition the dropped programs by name, readings #8 to #60 and the best of the families #79 to #233) is only in the synchronized folder, not in git (`.gitignore`).
