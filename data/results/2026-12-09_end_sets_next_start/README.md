# 2026-12-09 end_sets_next_start

```toml
name = "end_sets_next_start"
date = 2026-12-09
what = "Description with nulls: the start of a word as the state after the preceding word, expressed by positions on a wheel with two discs. The pointer stands on the inner-disc item (rings 3, 4) whose ending has just been written, and the ring 1 item that lies above it when the section is turned starts the next word. Prediction table for all 68 turns, agreement with the text in four measures, six nulls each with its own turn search, four pairs from I441, a word-by-word demonstration, reproduction of the outer reader's prediction"
question = "When the turn is chosen so that `oteeody` lies under `qokar` (after `-y` comes `q-`), do the stems of those ring 1 items that lie above their inner-disc items follow the other endings (`-n`, `-l`, `-r`) at the SAME turn, and more often than on wheels with dealt items?"
measure = "seam = a pair of neighbouring words in a line where the ending of word i − 1 is the ending of an inner-disc item (longest, `o` kept or dropped) and the start of word i is the start of a ring 1 item (longest); it HOLDS when the start item lies above the end item (point of the item: start / middle / end, ± half a row place). (a) share of holding seams at one turn per hand, learned on odd pages and reported on even pages; (b) at the best turn of each paragraph; (c) the same only on seams without `-y` → `q-`, and `bound`: the turn found ONLY on `-y` → `q-`, share of the other seams holding at it above the mean of all 68 turns of the same wheel; (d) share of the positive excess of the table last unit → first unit over shuffled lines that lies on holding seams, minus the share of all neighbours that hold"
null = "by the same code, each draw with its own turn search: wheels `matched`, `slip`, `inner matched`, `inner slip`, 20 draws each (50 each of `slip` and `inner slip` for the reproduction of the reader); `order` (inner words of a line in a new order, edges in place) and `table` (seams of the book, end keys dealt among themselves: each ending gets the items of another ending), 50 draws each"
control = "without registration, without a reader and without planted text: description with nulls. Tests `test_above_common.py` (15): turn against `box.wheel.two_discs`, \"above\" without tolerance against the intersection `box.wheel.cut`, `oteeody` under `qokar` at 63 to 65, keys of endings and starts on words, measures on an artificial table, two draws of each null differ and the same draw repeats"
script = "workbench/b0/2026-12-09_lom/above_run.py, addendum above_more.py (shared above_common.py, tests test_above_common.py; wheel box.wheel.two_discs and two_beats, wheel nulls workbench/b0/2026-12-08_slozeni/beat_common.py, text and axis `clean` workbench/b0/2026-12-08_jednotky/unit_common.py, line shuffle workbench/b0/2026-12-09_sev/seam_common.py)"
commit = "see git log"
verdict = "weak: in the form in which the hypothesis was stated (pointer at the END of the item just written), no; the other endings at the turn that puts `y` under `q` hold the same or worse than on dealt wheels. With the point at the START of the item (turns 64 to 66) the other endings hold more often than on dealt wheels in hand 3 and, per paragraph, in hand 2 too; the difference is small (3 to 6 seams per hundred) and is carried mainly by `-n` / `-l` → `she-`. It is one of three tested forms of the point; a reader was not built"
result = "cleaned text, 12 pages. Form \"end\" (own): hand 2 (a) 0.329, against `matched` −0.053 (above 2 of 20), `inner slip` −0.041 (0 of 20); `bound` per hand −0.052 (−0.031, above 2 of 20), per paragraph −0.017 (−0.001, 9 of 20); hand 3 (a) 0.292 (−0.027, 2 of 20), `bound` per paragraph +0.011 (+0.017, 17 of 20). Form \"start\": `bound` per paragraph hand 2 +0.031 (`matched` +0.038, 17 of 20; `slip` 18; `inner matched` +0.018, 17; `inner slip` +0.038, 20), hand 3 +0.048 (+0.049, 19; 20; +0.038, 20; +0.054, 20); `bound` per hand hand 2 +0.006 (above 8 to 16 of 20), hand 3 +0.045 (16 to 20). Reproduction of the reader: 3,928 and 3,775 transitions, after `-n` `ch-` 164 and `sh-` 132, after `-l` 284 and 214 (hand 2): identical"
facts = ["I445"]
files = ["table_run.txt", "table_all_run.txt", "measure_run.txt", "carriers_run.txt", "pairs_run.txt", "show_run.txt", "reader_run.txt", "more_run.txt"]
data_in_git = true
filled = "builder (branch lom_1209), 12 Dec 2026"
```

**Where the assignment came from.** RemoteFox, 9 Dec 2026 14:00:51, on the recommendation of the outer reader: "well, okay then". The recommendation to measure it is hers. The hypothesis is the builder's, from the composite construction (the `> ??` block at the end of `data/results/2026-12-08_two_beats_two_pointers/README.md`), not a thesis of RemoteFox's. The point of the item (start / middle / end), the tolerance, the assignment of word ending and start to items, and all the measures are the builder's axes.

**Result:** weak. In the form in which the hypothesis was stated (the pointer stands at the end of the item it has written), the wheel does not predict the other endings: at the turn that puts the end of `oteeody` under `qokar` (60 to 62), the seams without `-y` → `q-` hold the same or worse than on wheels with dealt items (hand 2 `bound` per hand −0.052, under 18 of 20 draws of `inner slip`; hand 3 −0.007, above 11 of 20). With the point at the start of the item (turns 64 to 66, start of `oteeody` under `qokar`) the other endings hold more often than on dealt wheels: per paragraph in both hand 2 and hand 3 (+0.031 and +0.048 above the mean of the turns, above 17 to 20 of 20 draws of each wheel null), per hand only in hand 3 (+0.045, above 16 to 20). That is 3 to 6 seams per hundred and one of three forms of the point; the form "middle" lies below the nulls in hand 2.

**Limits:** only the wheel `12|34`, mark `drawn`; all three forms of the point were tested and one came out, so "above 20 of 20" for one of them is weaker than it looks; the word ending is assigned the longest ending of an item (`-edy` = `oteeody` without `o`), and on a tie all items with that ending (ending `-y` has 9 items, `-l` 11), the start the longest start of a ring 1 item; a word on `ch-`, `e-`, `t-` has no start on ring 1 and its seam is not counted (15 to 23 % of neighbours, in the cleaned text 19 to 23 %), so the measures speak only about the remaining four fifths; first reading of the word from `box.sources` (on f66r RemoteFox's reading), a bench gallows is a sign outside the wheel; 20 draws per wheel null, 50 per text null; the null `order` has (d) undefined (shuffled text has no excess); there was no planted text, there is no reader.

## What was measured

`above_common.py`. At turn `t` (the inner-disc mark at row place `t`) the point of an inner item lies at its drawn angle plus the turn angle; "above it" are the ring 1 items whose arc is within half a row place (2.65°) of it. A seam holds when some start item of the word lies above some end item of the preceding word.

- **Word ending:** the longest run of final signs that is the ending of a ring 3 or ring 4 item (`qokeedy` → `-eedy` = `oteeody` with `o` dropped; `daiin` → `daiin` on ring 3 twice and the ending of `chedaiin`; `qokain` → `-in`; `qokal` → `-al` = `dal`, `deeodal`, `otodal`, `otal`). 99.5 % of words have an ending.
- **Word start:** the longest run of initial signs that is the start of a ring 1 item (`qokeedy` → `qok` = `qokar`; `okeedy` → `okee` = `okees`, `okeey`; `shedy` → `she` = `sher`). Ring 1 has no item on `ch`, `e` or `t`.
- **Texts:** hand 2 (f75r–f80v), hand 3 (f103r–f108v), f57r + f88v + f66r (f57r and f88v are learned, f66r is reported), whole hands 1, 2, 3; raw and cleaned text (axis `clean` from `unit_common.py`: `l`-words cut, first line of the paragraph out).

| text (cleaned) | neighbours in lines | with ending and start | of them `-y` → `q-` |
|---|---|---|---|
| hand 2 | 3,928 | 3,183 | 750 |
| hand 3 | 3,775 | 2,912 | 469 |
| f57r + f88v + f66r | 398 | 293 | 42 |
| whole hand 1 | 7,767 | 5,126 | 321 |
| whole hand 2 | 9,103 | 7,273 | 1,344 |
| whole hand 3 | 8,451 | 6,438 | 922 |

## 1. Prediction table

`table_run.txt` (turns 63 to 65 in full), `table_all_run.txt` (all 68). Excerpt for turn 65, the items on which most endings of the book fall (counts of endings hand 2 / hand 3):

| inner item | above start | above middle | above end | endings of the book |
|---|---|---|---|---|
| r4 `oteeody` | `qokar` | `okal okal` | `d o` | `-edy` 647 / 325, `-eedy` 232 / 165, `-dy` 135 / 88 |
| r3 `daiin` (first) | `k sher` | `sher` | `sher saiin` | `-in` 372 / 258, `-aiin` 177 / 412, `-daiin` 41 / 101 |
| r3 `daiin` (second) | `qokar` | `qokar` | `okal` | the same |
| r3 `aiin` | `okal` | `okal` | `okal d` | `-in`, `-aiin` |
| r4 `aiin` | `saly` | `soeos` | `soeos vs` | `-in`, `-aiin` |
| r3 `chedaiin` | `ddal` | `yty` | `y` | `-in`, `-aiin`, `-daiin` |
| r3 `lkeeol` | `l m sos` | `sos okey` | `okey` | `-ol` 553 / 239, `-eol` 63 / 81 |
| r3 `dal` | `okeey` | `okeey` | `daram` | `-al` 168 / 221, `-dal` 48 / 25 |
| r3 `otal` | `okal d o` | `o l` | `shkeal` | `-al`, `-otal` 29 / 37 |
| r4 `otodal` | `karody` | `v` | `okeey` | `-al`, `-dal` |
| r3 `kedar` | `karody` | `v` | `r okeey` | `-ar` 146 / 228, `-dar` 36 / 24 |
| r4 `teodar` | `pchchy a` | `opaiin` | `dal` | `-ar`, `-dar` |
| r3 `tchor` | `r opaiin` | `opaiin` | `dal` | `-or` 143 / 120 |
| r3 `otey` | `sher saiin` | `saiin` | `v saiin` | `-ey` 366 / 452 |
| r3 `ofchey` | `v saly` | `saly` | `saly soeos` | `-ey`, `-chey` 117 / 117 |
| r4 `sheky` | `okeey daram` | `daram` | `qokar` | `-ky` 65 / 33 |

`oteeody` lies under `qokar` with its start at turns 64 to 66, with its middle at 62 and 63, with its end at 60 to 62. At 63 to 65, then, "under `qokar`" is the start or middle of the item, not its end; at 65 the end already lies in the gap between `d` and `o`.

## 2 and 3. Agreement with the text against the nulls

`measure_run.txt` (6 texts × raw / cleaned × 3 forms of the point). In the cells of the nulls: drawn wheel minus the mean of the null (above how many draws the drawn wheel stands). Cleaned text, 12 pages.

**Form "end" (the one the hypothesis states):**

| hand, measure | drawn | `matched` | `slip` | `inner matched` | `inner slip` | `order` | `table` |
|---|---|---|---|---|---|---|---|
| 2 (a) hand, turn 60 | 0.329 | −0.053 (2) | −0.043 (1) | −0.051 (0) | −0.041 (0) | +0.041 (50) | +0.049 (45) |
| 2 (b) paragraph | 0.402 | −0.012 (5) | −0.009 (5) | −0.016 (0) | −0.010 (6) | +0.033 (50) | +0.074 (48) |
| 2 (c) hand, without `-y` → `q-` | 0.210 | −0.049 (4) | −0.050 (2) | −0.033 (3) | −0.048 (0) | −0.013 (5) | −0.020 (16) |
| 2 (c) `bound` per hand | −0.052 | −0.036 (4) | −0.037 (2) | −0.024 (1) | −0.031 (2) | −0.035 (0) | −0.044 (2) |
| 2 (c) `bound` per paragraph | −0.017 | −0.005 (8) | −0.005 (9) | +0.002 (12) | −0.001 (9) | −0.012 (0) | −0.011 (12) |
| 2 (d) seam | +0.042 | −0.004 (10) | 0.000 (10) | +0.002 (10) | −0.006 (8) | | +0.042 (49) |
| 3 (a) hand, turn 62 | 0.292 | −0.035 (4) | −0.029 (3) | −0.028 (3) | −0.027 (2) | +0.001 (22) | +0.081 (49) |
| 3 (b) paragraph | 0.447 | −0.001 (10) | +0.003 (11) | +0.001 (11) | +0.001 (9) | +0.015 (50) | +0.111 (50) |
| 3 (c) `bound` per hand | −0.007 | −0.001 (8) | −0.007 (7) | +0.009 (11) | +0.004 (11) | 0.000 (25) | −0.002 (27) |
| 3 (c) `bound` per paragraph | +0.011 | +0.015 (14) | +0.013 (15) | +0.024 (19) | +0.017 (17) | +0.011 (50) | +0.016 (48) |
| 3 (d) seam | +0.070 | +0.020 (15) | +0.025 (15) | +0.013 (14) | +0.012 (13) | | +0.065 (48) |

**Form "start":**

| hand, measure | drawn | `matched` | `slip` | `inner matched` | `inner slip` | `order` | `table` |
|---|---|---|---|---|---|---|---|
| 2 (a) hand, turn 65 | 0.386 | +0.003 (12) | +0.014 (12) | −0.015 (5) | +0.004 (12) | +0.075 (50) | +0.102 (49) |
| 2 (b) paragraph | 0.445 | +0.028 (17) | +0.034 (18) | +0.014 (16) | +0.026 (18) | +0.062 (50) | +0.115 (49) |
| 2 (c) paragraph, without `-y` → `q-` | 0.377 | +0.041 (19) | +0.040 (20) | +0.028 (20) | +0.033 (19) | +0.027 (50) | +0.076 (48) |
| 2 (c) `bound` per hand | +0.006 | +0.014 (16) | +0.014 (14) | −0.005 (8) | +0.012 (13) | −0.005 (13) | +0.010 (30) |
| 2 (c) `bound` per paragraph | +0.031 | +0.038 (17) | +0.038 (18) | +0.018 (17) | +0.038 (20) | +0.011 (50) | +0.035 (49) |
| 2 (d) seam | +0.062 | +0.011 (13) | +0.019 (16) | +0.019 (18) | +0.026 (17) | | +0.064 (50) |
| 3 (a) hand, turn 66 | 0.337 | +0.001 (13) | +0.018 (13) | +0.008 (11) | +0.018 (15) | +0.039 (50) | +0.121 (50) |
| 3 (b) paragraph | 0.471 | +0.023 (19) | +0.029 (20) | +0.019 (20) | +0.026 (20) | +0.032 (50) | +0.133 (50) |
| 3 (c) paragraph, without `-y` → `q-` | 0.457 | +0.020 (18) | +0.022 (19) | +0.018 (20) | +0.021 (19) | +0.016 (50) | +0.123 (50) |
| 3 (c) `bound` per hand | +0.045 | +0.038 (16) | +0.045 (19) | +0.033 (18) | +0.052 (20) | +0.021 (50) | +0.045 (46) |
| 3 (c) `bound` per paragraph | +0.048 | +0.049 (19) | +0.052 (20) | +0.038 (20) | +0.054 (20) | +0.032 (50) | +0.047 (50) |
| 3 (d) seam | +0.075 | +0.019 (14) | +0.027 (17) | +0.019 (15) | +0.025 (18) | | +0.068 (49) |

What follows from the tables:

- **One turn per hand (a) does not stand above the dealt wheels in any form** in hand 2, and in the form "end" it lies below them. The share of holding seams (0.29 to 0.39) is produced by every wheel that searches for its turn. The exception is hand 3 in the form "middle": it takes turn 48 (another item on `-y` lies under `qokar` there) and stands at 0.357, above 16 / 18 / 20 / 20 of 20 draws; `bound` there is −0.025.
- **The decisive measure is `bound`** (the turn is searched only on `-y` → `q-`, the other endings are reported). In the form "end" it is negative or near the null (at most hand 3 per paragraph +0.011, above 14 to 19 of 20). In the form "start" it is positive in hand 3 both per hand and per paragraph (above 16 to 20 of 20 draws of each wheel null) and in hand 2 per paragraph (above 17 to 20); per hand in hand 2 it is not (above 8 to 16).
- **The same on other texts, form "start", `bound` per paragraph:** f57r + f88v + f66r +0.038 (above 19, 19, 18, 20 of 20); whole hand 2 +0.021 (18, 18, 18, 20); whole hand 3 +0.043 (19, 20, 19, 20); whole hand 1 −0.008 (10, 11, 8, 16). In hand 1 the pair `-y` → `q-` is almost absent (321 of 5,126 seams) and there is no link.
- **Form "middle":** hand 2 below the nulls (`bound` per hand −0.057, above 1 to 2 of 20), hand 3 nothing.
- **Null `table`** ("does some table always fit?"): no. The drawn assignment of endings to items stands above the dealt one in (a) and (b) in 44 to 50 of 50 draws in all forms; mainly `-edy` → `oteeody` → `qokar` does that, though. In `bound` it stands above it in hand 2 only in the form "start" per paragraph (49 of 50; per hand 30, middle and end 2 to 12); in hand 3 the start per hand and per paragraph (46 and 50) and per paragraph also the middle and end (46 and 48), not per hand (11 and 27).
- **(d) seam:** the holding seams carry 0.30 to 0.39 of the positive excess of the table ending → start and make up 0.24 to 0.33 of all neighbours; the dealt wheels also have a difference of +0.04 to +0.08 (the drawn one is above them by at most +0.027). This mechanism does not explain the seam of the book any better than a wheel with dealt items; here too the form "start" is highest (above 13 to 18 of 20).

### Which words carry the difference

`carriers_run.txt`, held-out pages, each wheel at its own turn; number of holding seams on the drawn wheel / mean of the null `inner slip`.

| hand, form | more on the drawn wheel | less on the drawn wheel |
|---|---|---|
| 2, start (65) | `-in` → `she-` 26 / 7.8; `-l` → `she-` 20 / 8.0; `-aiin` → `she-` 14 / 4.2; `-y` → `l-` 12 / 3.6; `-or` → `o-` 11 / 3.9 | `-ey` → `o-` 0 / 14.9; `-ol` → `o-` 0 / 14.4; `-edy` → `o-` 0 / 13.5; `-ol` → `she-` 0 / 6.5 |
| 3, start (66) | `-o` → `l-` 21 / 4.2; `-ar` → `a-` 25 / 13.8; `-in` → `she-` 12 / 3.6; `-daiin` → `she-` 10 / 3.0; `-aiin` → `oka-` 9 / 2.2 | `-ar` → `o-` 0 / 14.0; `-ey` → `o-` 0 / 12.6; `-ey` → `qok-` 0 / 6.8; `-aiin` → `ot-` 0 / 6.3 |
| 2, end (60) | `-or` → `o-` 11 / 3.9; `-ey` → `she-` 6 / 0.3 | `-ey` → `o-` 0 / 11.5; `-edy` → `o-` 0 / 10.8; `-ol` → `o-` 0 / 9.6; `-l` → `she-` 0 / 6.0 |
| 3, end (62) | `-or` → `a-` 19 / 1.9; `-ey` → `she-` 13 / 0.0; `-o` → `l-` 21 / 8.4 | `-aiin` → `o-` 0 / 23.0; `-in` → `o-` 0 / 22.0; `-ey` → `o-` 0 / 10.8 |

The gain of the form "start" is `-n` and `-l` → `she-`: at turn 65 the start of the first `daiin` of ring 3 and of `l` of ring 4 lie under `sher`, and the start of `oteeody` and of the second `daiin` under `qokar`. What the drawn wheel holds in no form is `o-` after `-ey`, `-ol`, `-edy`: bare `o` and the stem `ok` / `ot` after those endings do not lie above their items on the drawn wheel at the turn of the hand, while on dealt wheels they sometimes do. The total number of holding seams is therefore the same (hand 2: 551 against 546.0 of 1,426).

## 4. Four pairs from I441

`pairs_run.txt`. Drawn wheel, turns 63 to 65:

| pair (I441) | 63 | 64 | 65 | why |
|---|---|---|---|---|
| `-y` → `q-` | middle | start | start, end (via `sheky`) | `qokar` above `oteeody`; at 65 `qokar` also lies above the end of `sheky` |
| `-y` → core on `k` (1.44×) | yes | yes | yes | `qokar`, `okeey`, `okal` above `oteeody` and `sheky`; but "yes" holds at 65 to 66 of 68 turns, and there are nine items on `-y`: a prediction without content |
| `-ain` → core on `ch` (2.07×) | no | no | no | ring 1 has no item that starts on `ch` (the only `ch` it has is inside `pchchy` and `soefchees`). Above `daiin` / `aiin` at 65 lie: first `daiin` `k sher`, second `daiin` `qokar`, `aiin` r3 `okal`, `aiin` r4 `saly`, `chedaiin` `ddal` (starts); at 63: `dydas`, `okeey daram`, `qokar`, `v saiin`, `sar` |
| `-al` → core on `d` (2.63×) | yes (`dshdy`, `dkals`) | yes (`dal`, `dshdy`, `dkals`) | yes (`d`, `dkals`, `daram`) | above `deeodal` lie `dshdy` / `dkals`, above `otal` `d`; "yes" holds at 49 to 53 of 68 turns |

The only one of the four pairs that binds the turn is `-y` → `q-` (24 to 26 of 68 turns, because any of the nine items on `-y` can get under `qokar`). `-ain` → `ch-` cannot be predicted by the wheel at any turn; instead of `ch-` it puts `sher` above `daiin` at 65, and `she-` does occur in the text after `-in` / `-aiin` (the carrier of the difference above).

## 5. Word-by-word demonstration

`show_run.txt` (raw text; `f66r.50–56`, `f57r.3–6`, `f88v.15–16`, three forms). Form "start", turn 65:

```
f66r.54 | form start | paragraph: best turn 65 keeps 15 of 34
    qokeeody  -eeody > qokeody   qok-   | KEPT | end of oteeody | above: qokar
    qokeody   -eody  > qokeody   qok-   | KEPT | end of oteeody | above: qokar
    qokeody   -eody  > qokar     qokar- | KEPT | end of oteeody | above: qokar
    qokar     -ar    > sheky     she-   | no   | end of ar daro dkedar kedar teodar | above: defo ofol sar pchchy a karody shkeal
    sheky     -sheky > qokeeody  qok-   | no   | end of sheky | above: okeey daram
    qokeeody  -eeody > okedy     oke-   | no   | end of oteeody | above: qokar
    okedy     -edy   > kodary    k-     | no   | end of oteeody | above: qokar
f88v.15 | form start | paragraph: best turn 65 keeps 12 of 27
    kosholdy  -dy    > qotody    qo-    | KEPT | end of oteeody | above: qokar
    qotody    -ody   > opykey    op-    | no   | end of oteeody | above: qokar
    opykey    -ey    > oldaiin   o-     | no   | end of ofchey otey | above: v saly sher saiin
    oldaiin   -daiin > qoteody   qo-    | KEPT | end of chedaiin daiin | above: ddal qokar k sher
    qoteody   -eody  > yfolaiin  y-     | no   | end of oteeody | above: qokar
    yfolaiin  -aiin  > oraiin    o-     | KEPT | end of aiin chedaiin daiin | above: saly ddal qokar okal k sher
```

The paragraph of f66r with lines 50 to 56 takes turn 65 in the form "start" and holds 15 of 34 seams; f88v.15–16 also takes 65 (12 of 27). f57r.3–5 takes turn 9 (7 of 18); at 65 it also holds 7, different ones. Of the 8 seams of line `f57r.4`, 4 cannot be counted because the next word starts on `ch`.

## The outer reader's prediction, reproduction

`reader_run.txt`. Her probe is not in the repo; the prediction: after excluding `-y` → `q-` the gain of the remaining endings lies in the middle of or below the nulls (hand 2 at 61 to 65 above 26 and 30 of 50 draws, over all turns above 4 and 5; hand 3 above 13 and 12, over all above 3 and 0).

- **The counts match exactly:** 3,928 and 3,775 transitions in the cleaned text; hand 2 after `-n` `ch-` 164 and `sh-` 132, after `-l` `ch-` 284 and `sh-` 214 (hand 3: 225, 93, 218, 81). Her reason (ring 1 has no item on `ch-`) holds.
- **The direction matches for the point at the end and in the middle of the item, not for the point at the start.** Share of holding seams without `-y` → `q-`, drawn wheel against 50 draws (`slip` / `inner slip`), the turns that put `oteeody` under `qokar` on the wheel itself:

| hand | point | turn | drawn | above `slip` | above `inner slip` |
|---|---|---|---|---|---|
| 2 | end | 60 to 62 | 0.217 | 9 of 50 | 13 of 50 |
| 2 | middle | 62, 63 | 0.209 | 3 | 2 |
| 2 | start | 64 to 66 | 0.280 | 43 | 45 |
| 3 | end | 60 to 62 | 0.236 | 26 | 32 |
| 3 | middle | 62, 63 | 0.217 | 11 | 12 |
| 3 | start | 64 to 66 | 0.293 | 50 | 49 |

- **Where the instruments differ.** (1) Her window 61 to 65 mixes three forms: at 61 and 62 the end of `oteeody` lies under `qokar`, at 62 and 63 the middle, at 64 and 65 the start. My fixed window 61 to 65 gives above 34 to 46 of 50 in hand 2 and above 38 to 42 of 50 in hand 3, that is higher than her 26 / 30 and 13 / 12. (2) Over all turns the drawn wheel comes out in the middle of the nulls for me (hand 2 above 16 to 39 of 50, hand 3 above 10 to 48 depending on the form), at the bottom for her (0 to 5 of 50). The difference is probably made by the denominator: for me a seam with the next word on `ch-` drops out (ring 1 has no start for it, 19 to 23 % of neighbours), for her, going by her reason, it counts as unfulfilled; and my assignment of endings takes all items with that ending and a tolerance of ± half a place. I do not have her probe, so the latter is a guess, not a finding.

## 6. Where it breaks

- **Pointer at the end of the item: no.** Whoever has written the `…y` of `oteeody` and stands at its end has, at turn 65, the gap between `d` and `o` above, not `qokar`; for `qokar` to lie above the end the turn must be 60 to 62, and there the other endings hold worse than on dealt wheels.
- **One turn per hand adds nothing.** The share of holding seams at the best turn is the same for every wheel (except hand 3 in the form "middle" at turn 48); the link shows only as an excess of the other endings at the turn found on `-y` → `q-`, and only with the point at the start of the item.
- **A fifth of the seams is outside:** words on `ch-` (and `e-`, `t-`) do not begin on ring 1. After `-n` and `-l`, `ch-` is more common than `sh-` (hand 2: 448 against 346), and the wheel puts `sher` there.
- **`o-` after `-ey`, `-ol`, `-edy`:** the most common word start (`o`, `ok`, `ot`) after the most common endings is not held at all by the drawn wheel at turns 60 to 66 (0 against 10 to 15 on dealt wheels). At the turn where `oteeody` begins under `qokar`, `okal okal` lies up to above its middle.
- **Ambiguous endings:** `-y` has nine items, `-l` eleven, `-in` five; "holds" means "some of them", and three of the four pairs from I441 therefore hold at almost every turn.
- **Hand 1:** nothing (`bound` −0.008).

> ?? The gain is carried by `sher` above `daiin` and above `l`: after `-n` and `-l` comes `she-`. After the same endings comes `che-` even more often, and ring 1 has no item on `ch`. I read it as `ch-` and `sh-` after `-n` / `-l` being ONE stem of the wheel (`sher`, `sh`, `shkeal`), written with or without the loop, and the loop being a second choice that the turn does not determine. A prediction measurable with the same code: when a start on `ch` is assigned to the items on `sh` (`che-` = `sher`, `ch-` = `sh`), `bound` in the form "start" at turns 64 to 66 must rise above the dealt wheels more than today (today +0.03 to +0.05), and in hand 2 per hand too, where it does not stand today; on the dealt wheels it must not rise. If it does not rise, `sher` above `daiin` is a coincidence of one of the three forms. The builder's hypothesis, not measured. 12 Dec 2026: the addendum (1) below measures it and it came out in the predicted direction: in the form "start" `bound` after the merge rises in hand 2 per paragraph from +0.031 to +0.053 (above 18 to 20 of 20 draws of the wheel nulls) and per hand from +0.006 to +0.025 (only above 14 to 16 of 20), in hand 3 from +0.048 to +0.058 and from +0.045 to +0.079 (above 19 to 20), the rise is above the rise of 14 to 20 of 20 draws; hand 2 per hand it did not lift above the nulls.

**Is it worth a reader?** No: the link of two pairs at one turn is visible only in one of three forms of the point, at 3 to 6 seams per hundred and outside a fifth of the text, so a reader cannot stand on it; but it is not a third clean "no" for "what lies above what", because exactly that one form stands above the wheel nulls in two hands and in the recipe, and it can be confirmed or knocked down by one measurement (`ch-` as `sh-`).

## Addendum 12 Dec 2026: the hypothesis from the break, the cost of the choice, where the excess lies

`more_run.txt` (`above_more.py`), cleaned text, measure `bound`, the same nulls. Added after the first report; the prediction for (1) stands in the `> ??` block above and was written before the run.

**(1) `ch-` as a stem on `sh`** (a word on `ch-` gets the start of the same word with `sh`: `che-` = `sher`, `cho-` = `sh`, `sher`, `shkeal`; seams with both ending and start are then 97 % of neighbours instead of 77 to 81 %). The prediction came out in the direction: in the form "start" `bound` rises on the drawn wheel and rises less on dealt wheels; in the forms "middle" and "end" it falls.

| text | measure | without merge | with merge | above the wheel nulls after the merge (`matched` / `slip` / `inner matched` / `inner slip`) | rise, and above the rise of how many draws |
|---|---|---|---|---|---|
| hand 2 | per hand | +0.006 | +0.025 | +0.025 (16) / +0.032 (15) / +0.016 (14) / +0.026 (15) | +0.019 (14 / 17 / 20 / 17) |
| hand 2 | per paragraph | +0.031 | +0.053 | +0.053 (18) / +0.056 (19) / +0.037 (19) / +0.055 (20) | +0.021 (16 / 17 / 19 / 18) |
| hand 3 | per hand | +0.045 | +0.079 | +0.070 (19) / +0.076 (20) / +0.063 (20) / +0.085 (20) | +0.035 (18 / 19 / 19 / 19) |
| hand 3 | per paragraph | +0.048 | +0.058 | +0.058 (19) / +0.061 (20) / +0.045 (20) / +0.061 (20) | +0.011 (15 / 17 / 15 / 17) |
| f57r + f88v + f66r | per paragraph | +0.038 | +0.046 | +0.049 (19) / +0.055 (19) / +0.035 (20) / +0.051 (20) | +0.008 (14 / 18 / 18 / 17) |
| whole hand 2 | per paragraph | +0.021 | +0.037 | +0.041 (18) / +0.045 (19) / +0.029 (19) / +0.045 (20) | +0.016 (14 / 17 / 20 / 17) |
| whole hand 3 | per hand | +0.045 | +0.069 | +0.064 (19) / +0.069 (20) / +0.054 (19) / +0.078 (20) | +0.024 (14 / 16 / 18 / 19) |
| whole hand 1 | per paragraph | −0.008 | −0.007 | −0.001 (12) / 0.000 (9) / −0.006 (7) / −0.001 (10) | +0.002 (10 / 10 / 6 / 7) |

The forms "middle" and "end" fall after the merge in hands 2 and 3, on the 12 pages and in whole hands (hand 2 per hand: middle −0.057 → −0.071, end −0.052 → −0.060; hand 3: −0.025 → −0.041, −0.007 → −0.015); on the span f57r + f88v + f66r the middle per hand rises (−0.027 → −0.016) and stays negative. The weak spot remains: in hand 2 per hand the drawn wheel stands, even after the merge, only above 14 to 16 of 20 draws. The hypothesis therefore did not fall, but it did not lift hand 2 per hand where I expected.

**(2) The cost of choosing one form of three.** 50 draws of each wheel null; each draw taken as the "drawn wheel" against the remaining 49, its best form of the three, and the same for the drawn wheel. "In both hands" = the same form must stand in hand 2 and hand 3, and the lower of the two shares is taken.

| measure | null | share of draws above which the drawn wheel stands (best form = start) | dealt wheels that stand at least as high |
|---|---|---|---|
| per paragraph, in both hands | `matched` / `slip` / `inner matched` / `inner slip` | 0.94 / 0.96 / 0.86 / 0.98 | 2 / 1 / 8 / 1 of 50 |
| per paragraph, hand 2 only | | 0.94 / 0.96 / 0.86 / 0.98 | 7 / 4 / 14 / 1 of 50 |
| per paragraph, hand 3 only | | 0.98 / 1.00 / 0.98 / 0.98 | 2 / 3 / 3 / 2 of 50 |
| per hand, in both hands | | 0.84 / 0.74 / 0.52 / 0.68 | 5 / 16 / 32 / 23 of 50 |
| per hand, hand 3 only | | 0.90 / 0.98 / 0.92 / 0.96 | 9 / 3 / 9 / 5 of 50 |

After paying for the choice what remains: per paragraph in both hands at once the drawn wheel is higher than 42 to 49 of 50 dealt wheels that were also allowed to choose the best of three forms (2 to 16 %; weakest against `inner matched`, 8 of 50). Per hand in both hands nothing remains (5 to 32 of 50). Above all draws at once with the best form, 1 to 3 dealt wheels of 50 stand in one hand, 0 to 2 in both hands.

**(3a) Where the excess of the form "start" lies.** Decomposition of `bound` per paragraph by the turn the paragraph took on `-y` → `q-`:

| text | total | at 64 to 66 | elsewhere | paragraphs at 64 to 66 |
|---|---|---|---|---|
| hand 2 | +0.0313 | +0.0187 | +0.0125 | 42.1 of 55 |
| hand 3 | +0.0479 | +0.0328 | +0.0151 | 78.4 of 129 |
| whole hand 2 | +0.0213 | +0.0151 | +0.0062 | 116.3 of 145 |
| whole hand 3 | +0.0428 | +0.0328 | +0.0100 | 148.7 of 239 |

Sixty to eighty percent of the excess lies at 65 and 66 (64 carries −0.007 in hand 2 and +0.003 in hand 3); the rest at 47 to 49, where another item on `-y` lies under `qokar`. Over the whole text without searching per paragraph, turn 65 is, among the 68 turns by the share of holding other seams, 7th in hand 2 and 2nd in hand 3 (66: 12th and 4th; 64: 52nd and 25th). In hand 2 turns 60, 67, 48, 7, 25 and 61 are above it, in hand 3 only turn 25.

**(3b) Without `she-` after `-in` / `-aiin`** (seams with an ending on `n` before a start on `sh` taken out of the measure; and, more strictly, all seams before a start on `sh`). Form "start", `bound` per paragraph, in brackets above how many of 20 draws (`matched` / `slip` / `inner matched` / `inner slip`):

| text | all seams | without `-n` → `sh-` | without all `sh-` |
|---|---|---|---|
| hand 2 | +0.031 (17 / 18 / 17 / 20) | +0.014 (17 / 19 / 16 / 16) | +0.001 (13 / 15 / 6 / 16) |
| hand 3 | +0.048 (19 / 20 / 20 / 20) | +0.044 (19 / 20 / 20 / 19) | +0.040 (18 / 20 / 20 / 19) |
| f57r + f88v + f66r | +0.038 (19 / 19 / 18 / 20) | +0.017 (17 / 18 / 16 / 18) | +0.019 (19 / 19 / 17 / 20) |
| whole hand 2 | +0.021 (18 / 18 / 18 / 20) | +0.009 (15 / 18 / 16 / 18) | +0.003 (16 / 15 / 9 / 17) |
| whole hand 3 | +0.043 (19 / 20 / 19 / 20) | +0.039 (18 / 20 / 19 / 19) | +0.037 (18 / 20 / 19 / 19) |

In hand 2 it is one pair of items: `daiin` and `l` under `sher`. Without `-n` → `sh-` less than half of the excess remains (+0.014 of +0.031), without all `sh-` nothing (+0.001, above 6 of 20 against `inner matched`). In hand 3 not so: without `-n` → `sh-` +0.044 of +0.048 remains and without all `sh-` +0.040, still above 18 to 20 of 20 draws; per hand +0.045 → +0.030 → +0.025 (above 12 to 20). In hand 3 the excess is carried by other pairs of items at the same turn (`-ar` → `a-`: `teodar` under `pchchy a`; `-o` → `l-`; `-aiin` → `oka-`: `aiin` under `okal`).

**What follows from the addendum.** The link at turns 65 and 66 with the pointer at the start of the item stands, after paying for the choice of the form, per paragraph (2 to 16 % of dealt wheels reach the same) and not per hand. In hand 2 it is a single pair of items (`daiin` / `l` under `sher`) next to `oteeody` under `qokar`, that is two matches, not a table. In hand 3 the excess holds even without it and is carried by more items; that is the nearest thing to a "table at one turn" that the "what lies above what" line has given so far, of a size of 4 to 8 seams per hundred. The verdict "weak" stays, a reader still no.

**Files:** `more_run.txt` (addendum: merge of `ch-` with `sh-`, cost of the choice, decomposition by turns, measure without `sh-`; run of 7 minutes on one core), `table_run.txt` (predictions for turns 63 to 65), `table_all_run.txt` (all 68 turns), `measure_run.txt` (measures (a) to (d) against six nulls, 6 texts, raw and cleaned, 3 forms), `carriers_run.txt` (which pairs ending → start hold on the drawn wheel and on the nulls), `pairs_run.txt` (four pairs from I441 at turns 60 to 66 and over all 68), `show_run.txt` (word-by-word demonstration), `reader_run.txt` (reproduction of the reader's prediction, 50 draws). The whole run `above_run.py all` 4 minutes on one core (x86), about 0.07 core-hours.
