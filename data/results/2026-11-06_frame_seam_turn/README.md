# 2026-11-06 frame_seam_turn

```toml
name = "frame_seam_turn"
date = 2026-11-06
what = "Frame and seam across rings under the turning of the discs (item 3 of the thread plan of the wheel): the marks of one ring lying radially above the start and the end of a word of another ring at every turn, the divisions 12|34 and 1|2|34, nulls and a check with planted frames and seams."
question = "Frames (I68) and seams (I90) fit only inside one ring. Does the turning of a disc unite them: do the marks of one ring dress and seam the words of another ring when the disc stands in a certain position?"
measure = "For every pair (a word of ring 1/3/4, the marks of another ring) and turn (68 clicks of the row): the mark that the line through the center of the first (last) sign of the word crosses (within half a click of the sign). Frame = the word starts with a mark above the start and ends with a mark above the end. Strong seam = the end of the mark and the first unit of the word are a strong seam of the table I145 (lift ≥ 2, z ≥ 3, ≥ 20 occurrences, criterion I193). The seam by I90 (`seam_table.fit`) only printed. The sum over pairs across discs, the maximum over turns."
null = "The items of rings 1, 3, 4 dealt among the places of their ring (the lengths and the order of the gaps hold, the row stands) and each ring turned by its own random angle (the discs cease to be fixed), 200 draws each; the maximum over the same turns."
control = "On a dealt wheel 4 / 6 / 8 / 12 words planted in one position (frame: the first and the last sign = the marks above them; seam: a word of the wheel that forms a strong seam with the mark), 5 base wheels, nulls 100 and 40 draws. It passes when the planted position is the only first one and above the 95th percentile of both nulls. 12|34: frame from 6 words, strong seam from 8; 1|2|34: frame from 12, strong seam 12 only 4 of 5. The seam by I90 does not pass even with 12."
script = "scripts/analysis/kolo/frame_seam_turn.py"
commit = "aef2ddf8"
verdict = "no for 12|34 (effect ≥ 6 frames / ≥ 8 strong seams); weak for 1|2|34 and for a smaller effect"
result = "No turn unites frames or seams across rings. 12|34: at best 2 frames (null mean 2.0 / 2.1, p 0.88 / 0.94) and 3 strong seams (nulls 3.9 / 3.9, p 1.0). 1|2|34: at best 5 frames (nulls 3.9 / 4.2, p 0.15 / 0.22) and 5 strong seams (p 0.99 / 1.0). In the drawn position there are across rings 0 frames and 0 strong seams across discs; inside a ring I68 (2 frames) and I90 (13 of 14) hold."
facts = ["I286"]
files = ["frame_seam_turn_control.txt", "frame_seam_turn_run.txt"]
data_in_git = true
```

**Measure.** Every word of ring X has a first and a last sign (signs as in the VM: `ch`, `sh`, `169v` one sign, `171'` its own, `r` ≠ `s`; angles measured on the scan). At turn d the line goes through the center of a sign to ring Y. The sign it falls into (or the nearest within half a click, 2.65°) is a mark when its item is a mark or a numbered sign. Frame: the word starts with a mark above the start and ends with a mark above the end. Seam by I90: the mark above the start is the end of the previous word and the word has a start that the text writes most often after that end (`seam_table.fit` ≥ 0.5; the text of hands 1–3, paragraphs, `box.sources` with his reading, canon). Strong seam: the pair (end of the mark, first unit of the word) is strong in the table I145 (17 seams, `-s` > `aiin` 8.8×, `-o` > `l` 3.3×, `-o` > `k` 3.0×, …). Division `12|34`: rings 3 and 4 turn by a and against 1 and 2, pairs across discs (1,3), (1,4), (3,1), (3,2), (4,1), (4,2). `1|2|34`: in addition ring 2 by b against 1, 68 × 68 settings.

**Why a strong seam.** The seam by I90 fits easily. After almost every end the most frequent start is "nothing" or `o` when the next letter is given (the reservation of I90: "start nothing fits easily"). On a dealt wheel therefore 20 to 30 words fit in every setting and 12 planted ones get lost in it (check 0 of 5 at every size). A strong seam is rare (random maximum 4 in 12|34).

**Check** (`frame_seam_turn_control.txt`, dealt wheel, position drawn, 5 bases):

| division, measure | random maximum (mean / 95 %) | 4 | 6 | 8 | 12 |
|---|---|---|---|---|---|
| 12\|34 frame | 2.0 / 3 | 4 of 5 | 5 of 5 | 5 of 5 | 5 of 5 |
| 12\|34 strong seam | 4.0 / 5 | 1 of 5 | 2 of 5 | 5 of 5 | 5 of 5 |
| 12\|34 seam I90 | 21.2 / 23 | 0 | 0 | 0 | 0 |
| 1\|2\|34 frame | 3.8 / 5 | 1 of 5 | 4 of 5 | 4 of 5 | 5 of 5 |
| 1\|2\|34 strong seam | 6.2 / 7 | 0 | 1 of 5 | 1 of 5 | 4 of 5 |
| 1\|2\|34 seam I90 | 29.9 / 32 | 0 | 0 | 0 | 0 |

**Wheel** (`frame_seam_turn_run.txt`, nulls of 200 draws):

| division, measure | best (turn) | drawn position | dealt: mean [range], p | turned separately: mean [range], p |
|---|---|---|---|---|
| 12\|34 frame | 2 (6 turns) | 0 | 2.00 [1 4], 0.88 | 2.14 [1 4], 0.94 |
| 12\|34 strong seam | 3 (16, 19, 35) | 0 | 3.88 [3 6], 1.00 | 3.87 [3 7], 1.00 |
| 12\|34 seam I90 | 23 of 38 (27) | 11 | 20.99 [18 25], 0.15 | 21.14 [19 25], 0.17 |
| 1\|2\|34 frame | 5 (60, 67) | 0 | 3.92 [3 6], 0.15 | 4.17 [3 5], 0.22 |
| 1\|2\|34 strong seam | 5 (11 settings) | 1 | 5.99 [4 9], 0.99 | 5.66 [4 7], 0.99 |
| 1\|2\|34 seam I90 | 28 of 48 | 15 | 30.05 [27 36], 0.98 | 29.50 [27 34], 0.95 |

The five best turns of both divisions with words, marks and angles are in the printout (for the bands). Most often repeated: `okeeod` (ring 3) under `o` … `d` of the row of the second quadrant (46.2° and 55.9°) and `otal` under `o` … `l` of the row of the fourth quadrant (306.0° and 313.9°), both at the turn of ring 3 by 7 clicks (37°). The pair (3,2) has there 2 frames against a mean of 1.0 (p 0.02 for one pair of six, after the correction for the number of pairs not). `1|2|34` adds to that `daiir`, `yty`, `sos` to 5 and is still under the null.

**What follows.** Frames and seams do not arise by the marks of one ring lying above the words of another ring in one position of the disc. The difference between the two frames inside ring 3 and the other groups is therefore not explained by the turning of a disc by clicks, at least not for 6 frames and more (`12|34`). A fixed position is thus not a candidate for further programs.

**Limits:** the power only for an effect of at least 6 frames or 8 strong seams in `12|34` and 12 in `1|2|34`. A smaller unification (2–5 pairs) the test does not tell from chance. Turns only by 68 clicks; the intermediate positions are covered only by the half-click tolerance, a step by a degree (`--grid 360`) did not run. A mark only directly above the first and the last sign of the word, not a group of marks before the word around the circumference as in I68. The seam by I90 has no power and there is no verdict for it. The reading `ch` = `ee` in the seam table (the code reads the old way, T139). The check ran over the version of the script before the printout was completed (the same measure, sha `d612220e`).

**Files:** `frame_seam_turn_control.txt` (check), `frame_seam_turn_run.txt` (wheel).
