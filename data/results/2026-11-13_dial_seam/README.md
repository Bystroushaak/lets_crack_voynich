# 2026-11-13 dial_seam

```toml
name = "dial_seam"
date = 2026-11-13
what = "A seam from one setting of two rotating discs (wheel `12|3|4`, the wheel agent's hypothesis after I314 to I319): at one position of the discs one part of the wheel copies the piece with which a word ends, and another the piece with which the next one begins."
question = "Does one setting of two rotating discs give the end of one word and the start of the next?"
measure = "For each pair of the 576 parts of `dial_sieve.parts_of` (a part for the end, a part for the start; 331,776 pairs, 149,782 counted): of the neighbourhoods in a line where the first word ends with a piece of the first part and the second begins with a piece of the second, the share of those where both pieces lie under the knives at one position of the discs; text minus 20 dealings of the lines as z."
null = "The same pair with the positions of the start part turned against the end part by a drawn step on each disc (5 draws); all marks at drawn angles (`--marks-draw`, 3 draws); dealt lines inside the measure."
control = "tests/analysis/test_dial_seam.py; planted text no"
script = "scripts/analysis/kolo/dial_seam.py"
commit = "see git log"
verdict = "no: the wheel as it is does not hold the neighbourhood of the text better than marks at drawn angles; the only excess above the turned ones (both pieces under one knife) is the same also with marks anywhere"
result = "Pairs with z ≥ 5: wheel 960, turned 782 to 871, marks at drawn angles 933 to 1,085. Under one knife wheel 112 against turned 18 to 35, but with marks anywhere 111 to 117: a similarity of neighbouring words seen through the items of the wheel, not a step of the scribe."
facts = ["I320"]
files = ["dial_seam_dials0_run.txt", "dial_seam_dials0_marks1_run.txt", "dial_seam_dials0_marks2_run.txt", "dial_seam_dials0_marks3_run.txt", "dial_seam_dials13_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** Does one setting of two rotating discs give the end of one word and the start of the next? The wheel agent's hypothesis of 13 Nov 2026 after the batches `dial_sweep` (I314 to I319): there every piece has its own letter and that is free without a key, so no procedure holds the text above its dealt lines; a seam would make a step where the word boundary lies inside what one setting gives. RemoteFox on the running test (13 Nov ~23:25): "well, that is .. what for?"; it was computed and written up, nothing is built on it further.

**Verdict: ne.** The wheel as it is does not hold the neighbourhoods of the text better than wheels with marks at drawn angles. Over the same pieces turned against each other only one class of pairs stands out (both pieces under one knife, i.e. two halves of the same item) and it stands out equally with marks anywhere: it is a similarity of neighbouring words seen through the items of the wheel, which look like words of the book, not a step of the scribe.

**Measure** (`scripts/analysis/kolo/dial_seam.py`, docstring; test `tests/analysis/test_dial_seam.py`). Wheel `12|3|4`, 576 distinct parts of `dial_sieve.parts_of`, every pair (a part for the end of a word, a part for the start of the next), 331,776 pairs. Of the neighbourhoods in a line (both words without bench; 910 in the text of f66r, f58r, f49v, f85r1) where the first word ends with a piece of the first part and the second begins with a piece of the second, the share of those where both pieces lie under the knives at one position of the discs; text minus 20 dealings of the lines as z. Pairs of which every two pieces meet somewhere say nothing and are left out (128,424); 53,570 have pieces in fewer than 40 neighbourhoods; counted 149,782. The null for the wheel: the positions of the second part turned against the first by a drawn step on each disc (the pieces and the pattern stay, only what lies with what changes), and `--marks-draw N` (all marks at drawn angles).

**Numbers** (`dial_seam_dials0_run.txt`, 5 turns; `dial_seam_dials0_marks{1,2,3}_run.txt`; `dial_seam_dials13_run.txt` is the first pass with a different pair of setting marks and one turn, an older form of the printout). Number of pairs with z at least:

| | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| wheel as it is | 4,658 | 1,882 | 960 | 430 |
| the same pair turned (5 draws) | 4,374 to 4,485 | 1,737 to 1,816 | 782 to 871 | 345 to 384 |
| marks at drawn angles (3 draws) | 4,484 to 4,759 | 1,719 to 2,002 | 933 to 1,085 | 413 to 480 |

Only pairs under one knife (3,864):

| | 3 | 4 | 5 | 6 | −3 |
|---|---|---|---|---|---|
| wheel as it is | 352 | 154 | 112 | 46 | 3 |
| turned (5 draws) | 143 to 156 | 49 to 77 | 18 to 35 | 7 to 12 | 54 to 69 |
| marks at drawn angles (3 draws) | 341 to 350 | 148 to 154 | 111 to 117 | 35 to 44 | 7 to 12 |

Pairs under two knives (145,918): wheel 848 with z ≥ 5, turned 764 to 847. The largest z over all pairs: wheel 8.38, turned 8.57 (for two knives separately the printout does not print it). The second pair of setting marks (13) gives the same (963 against 817, one turn).

**On words.** The best pair of all (z +8.38): a whole item of ring 1 under the beak of ring 4 as the end of a word, a piece of ring 4 before a fixed sign of the row as the start of the next: `ar | aiin` 3×, `char | ar` 2×, `dar | al` 2×, `s | aiin` 2×, `s | ar` 2×; at one position 52 of 344 neighbourhoods with pieces (0.151), in the dealings 0.048 (200 further dealings: 0.027 to 0.095). Turned pairs reach equally high, so the peak itself says nothing. For pairs under one knife with z ≥ 5 (computed in the wheel agent's chat, no command) it is always "end of the word = a piece after the mark or the sign under it, start of the next = a piece before the same mark" (66 + 34 + 12 pairs) and the same neighbourhoods write it (`ar | aiin`, `dar | al`, `s | ar`, `qokor | al`): the first word ends with the end of an item, the second begins with the start of the same item. That happens when neighbouring words are similar; that they are is a known property of the text.

**Limits.** One pair of setting marks for the whole pass (the marks only name positions; the second pair gave the same). A mark anywhere on a sign of the row. There are 150 thousand pairs and they share pieces, so the tails against the null are read, not individual z. Three draws of marks, five turns. Planted text no: it is a view through a necessary condition, not a cracker. The null "wheel from the words of the book" was not computed; after the match with marks anywhere there is nothing to tell it apart by.

**Commands** (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_seam.py run --dials 0 --turns 5 > results/2026-11-13_dial_seam/dial_seam_dials0_run.txt`; the same with `--turns 1 --marks-draw N --show 3` for N = 1, 2, 3. `dial_seam_dials13_run.txt` was made by the command `run --dials 13` in the state of the script before the option `--turns` and before the split by knife (one turn, one table); in today's script it corresponds to `run --dials 13 --turns 1`, the table "all the pairs".
