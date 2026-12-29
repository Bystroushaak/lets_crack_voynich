# 2026-11-07 thread_walk

```toml
name = "thread_walk"
date = 2026-11-07
what = "Step 2b of peeling the last step (item 10 of the thread of the wheel; RemoteFox 7 Nov: \"it won't go once by 32° and the next time by 84°. it will go by quarters and halves, or by the signs above and below it\", \"honestly write that down too, that it stepped by signs. it makes more sense to me.\", \"count on more than one wheel possibly rotating\", a word carries 2–4 letters). Step 2 (I292) showed that a piece from one block per word does not write `qo-`, `ch-`/`sh-`, benches or long words. This tries the simplest human procedure that can: the thread walks along neighbouring signs of the row and the scribe copies what is under it on ring 1, 3 or 4. The assignment by the wheel agent from the analysis of Fable."
question = "Does the thread on the drawn wheel walk a shorter way than on the dealt one at the same coverage? Is there a step S (in signs of the row) at which the walk writes the text without filler (coverage ≥ 0.95) and a reader with the same wheel reads it unambiguously?"
measure = "The thread stands at a place of the row (68 places, across the seam of the quadrants), between consecutive pieces (inside a word and across a gap) it moves by at most S places, S = 0, 1, 2, 3, 5, ∞; the piece under the thread from ring 1, 3 or 4: the whole item, before the thread (with the sign under the thread), after the thread; the point of the thread in a sign (start, middle, end) is a choice per piece; a word 2–4 pieces; the disc 12|34 (r3 + r4) is held by a line (f66r) or a paragraph (f58r), 204 turns by a beak at a row sign. The best path of a section: the most written words (a slip = no word), among them the fewest places traveled. Coverage (continuous text and labels separately), places traveled per written word, the share of steps 0 / 1 / 2+, readings per word from the place where the path entered the word (by the rule) against the free reading, ties (several shortest sequences between the entry and the exit of a word), pins `q`, `p`, `ch`/`sh` at the start of a piece."
null = "the dealt wheel (`angle_rings.dealt`, the items of rings 1, 3, 4 dealt among the arcs, the row stands), the same model and S, the setting chosen again, 20 draws (`best` 50); words shuffled inside a line, 20 draws; `sign` (one glyph under the thread, any number of pieces) as a negative check; S = ∞. A calibration of the dealt null added after the check: 5 foreign plants (a walk S = 1 on dealt wheels outside the null, in the shape of the measured text), from the drawn wheel against the same 20 dealt. Criterion (into the docstring before the manuscript): the manuscript holds only where the z from the drawn wheel against the dealt ones (coverage up, path down) lies beyond the z of each of the five foreign plants at the same S and above the shuffled words, and even then at most \"weak\"."
control = "a plant of the walk S = 1 on the drawn wheel (shape of f58r by lines, 4 % of local errors, without filler) passed: S = 0 / 1 / 5 coverage 0.665 / 0.989 / 0.992, the dealt wheel at S = 1 0.70 to 0.76 (p 0.048), the path at S = ∞ 1.0 places per word against 3.9 to 4.9; the VM finds the place of the thread at 0.63 of the pieces (±1 at 0.88). A plant written by the dealt wheel did not pass: the drawn wheel reads it better than 20 other dealt wheels (I295), hence the calibration by foreign plants. I290: the window of the place 42 to 55 yes, at −30° the first four words from one thread; the whole line only at S = 5 (8/8, 22 to 26 places), Fable 10.1 clicks in another unit. VM2 and the search in numpy give the same value in all axes (test)."
script = "scripts/bruteforcers/short_programs/thread_walk.py (`control`, `calibrate`, `measure`, `best`, `demo`); reader of VM2 reading.py (`thread_walk_reader`, `thread_walk_model`)"
commit = "f34b8b4f"
verdict = "no"
result = "The walk of the thread by signs does not explain the outer layer. The drawn wheel does not walk a shorter way than the dealt one (f66r rather longer, z +0.95 at S = 5 and +1.32 at S = ∞; f58r the same), coverage 0.95 is given by no S ≤ 5 (f66r 0.83, f58r 0.76) and the reader does not read unambiguously (median 9 readings per word at S = 1, 108 at S = 5). The criterion is met only by f58r at S = 5, one of 24 cells, where the length of the path does not differ from the nulls."
facts = ["I294", "I295"]
files = ["control_run.txt", "calibrate_f66r_line.txt", "calibrate_f66r_line_34.txt", "calibrate_f58r_paragraph.txt", "calibrate_f58r_paragraph_34.txt", "measure_f66r_line.txt", "measure_f58r_paragraph.txt", "best_f66r_line_S1.txt", "best_f66r_line_S5.txt", "best_f58r_paragraph_S5.txt", "demo_S1.txt", "demo_S5.txt", "positions_f66r_line_S1.jsonl", "positions_f66r_line_S5.jsonl", "positions_f58r_paragraph_S5.jsonl"]
data_in_git = true
```

**Operation.** The scribe turns the disc (rings 3 and 4 together) so that the beak points at a row sign, and holds it across a line or paragraph. He lays the thread on a place of the row and copies the piece under it (the whole item, or the part before the thread or after the thread) from ring 1, 3 or 4. Then he moves the thread by at most S signs and copies the next piece. A word is 2 to 4 such pieces. The thread goes on across a gap too. A slip (a word that cannot be written) releases the thread.

In VM2 the thread is the state, a letter is a step of the thread (−8 to +8), the turn is a hole, and the point and the block are choices of the scribe. The value of the path is minus the places traveled and minus 1000 per slip. The search of the 204 turns computes the same in numpy, a test holds the agreement in all axes.

**Check.**

| plant | reads | S = 0 | S = 1 | S = 5 | S = ∞ | path S = ∞ (places per word) |
|---|---|---|---|---|---|---|
| walk S = 1, drawn wheel | drawn | 0.665 | 0.989 | 0.992 | 0.995 | 1.0 |
| the same | 20 dealt | | 0.70 to 0.76 | | 0.954 to 0.995 | 3.9 to 4.9 |
| walk S = 1, dealt wheel | drawn | | 0.812 | | 0.989 | 2.88 |
| the same | 20 other dealt | | 0.764 to 0.804 | | 0.973 to 0.989 | 2.90 to 4.03 |

The drawn wheel with evenly distributed glyphs (a construction of the null without shuffling) reads a foreign plant the same (0.812, 2.91), so the advantage is not carried by the width of the glyphs but by the placement of the pieces (I295). The reader of the plant finds the true setting at 0.42 of the lines, within 2° (inside one sign) at 0.68.

**Calibration and the manuscript.** z from the drawn wheel against 20 dealt, next to it from five foreign plants. The ranges are min .. mean .. max.

f66r by lines (287 words, 32 lines):

| S | coverage | dealt | z | z of the foreign plants | shuffled (p) | places per word | dealt | z | z of the foreign plants | labels |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.401 | 0.355 .. 0.382 .. 0.404 | 1.28 | −0.97 / 0.40 / 2.39 / 0.01 / 0.08 | 0.383 .. 0.418 (0.52) | 0 | 0 | – | – | 0.333 |
| 1 | 0.568 | 0.495 .. 0.544 .. 0.578 | 1.18 | 0.53 / 1.33 / 3.25 / 0.34 / 0.18 | 0.547 .. 0.578 (0.48) | 0.785 | 0.634 .. 0.79 .. 0.957 | −0.06 | 0.83 / −0.99 / −0.74 / 0.58 / 1.49 | 0.352 |
| 2 | 0.655 | 0.585 .. 0.639 .. 0.679 | 0.57 | 0.11 / 0.28 / 0.79 / 0.55 / 0.16 | 0.638 .. 0.669 (0.52) | 1.585 | 1.401 .. 1.75 .. 2.047 | −0.98 | −1.15 / −1.29 / −2.52 / 1.27 / 1.12 | 0.352 |
| 3 | 0.718 | 0.624 .. 0.713 .. 0.767 | 0.12 | 0.71 / 0.76 / 0.90 / 1.52 / 1.12 | 0.693 .. 0.735 (0.62) | 2.408 | 1.911 .. 2.716 .. 3.202 | −1.02 | 0.96 / 0.69 / −1.92 / 2.10 / 1.83 | 0.352 |
| 5 | 0.826 | 0.690 .. 0.806 .. 0.871 | 0.42 | 0.22 / 1.73 / 2.81 / 1.33 / 0.72 | 0.805 .. 0.843 (0.62) | 4.781 | 3.54 .. 4.358 .. 5.339 | 0.95 | −1.45 / 1.20 / 1.21 / 0.75 / 0.84 | 0.389 |
| ∞ | 0.976 | 0.781 .. 0.926 .. 0.976 | 0.76 | 0.58 / 1.58 / 0.94 / 1.31 / 1.37 | 0.976 (1.0) | 9.039 | 4.656 .. 7.541 .. 10.051 | 1.32 | 0.51 / −0.92 / −1.78 / −0.76 / 0.17 | 0.389 |

f58r by paragraphs (373 words, 3 paragraphs, the thread free at a new line):

| S | coverage | dealt | z | z of the foreign plants | shuffled (p) | places per word | dealt | z | z of the foreign plants |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.292 | 0.255 .. 0.273 .. 0.290 | 1.81 | 0.22 / 2.68 / 0.90 / −0.66 / −0.29 | 0.284 .. 0.314 (0.95) | 0 | 0 | – | – |
| 1 | 0.458 | 0.405 .. 0.432 .. 0.464 | 1.80 | −0.46 / 1.46 / 1.21 / 0.58 / 0.30 | 0.445 .. 0.464 (0.38) | 0.883 | 0.689 .. 0.818 .. 0.921 | 0.88 | −1.21 / 2.68 / −1.22 / 0.59 / 1.05 |
| 2 | 0.560 | 0.499 .. 0.542 .. 0.568 | 0.82 | 0.39 / 0.56 / 0.72 / 1.00 / 0.17 | 0.544 .. 0.574 (0.67) | 1.78 | 1.465 .. 1.774 .. 2.048 | 0.04 | 2.39 / −1.22 / −1.22 / −0.56 / 0.79 |
| 3 | 0.635 | 0.582 .. 0.618 .. 0.657 | 0.83 | 0.07 / 0.96 / 0.82 / 1.37 / 0.88 | 0.627 .. 0.660 (0.81) | 2.612 | 2.354 .. 2.7 .. 3.031 | −0.43 | −0.48 / −0.21 / −1.66 / 1.04 / 2.85 |
| 5 | 0.761 | 0.670 .. 0.718 .. 0.748 | 2.24 | −0.66 / 2.18 / −0.06 / 1.74 / 1.21 | 0.740 .. 0.759 (0.048) | 4.472 | 3.865 .. 4.389 .. 5.177 | 0.27 | 0.59 / −0.23 / −0.34 / 0.72 / 0.29 |
| ∞ | 0.941 | 0.826 .. 0.907 .. 0.944 | 1.02 | 1.66 / 2.04 / 1.44 / 1.34 / 0.42 | 0.941 .. 0.944 (1.0) | 1.889 | 0.939 .. 4.094 .. 7.455 | −1.62 | 1.40 / −0.01 / 1.57 / 0.78 / −0.41 |

The criterion is met only by f58r at S = 5 in coverage: z 2.24 (2.39 at 50 draws, p 0.02) against at most 2.18 of the foreign plants, narrowly above the shuffled words (p 0.048). It is one of 24 cells (2 texts × 6 S × coverage and path) and the length of the path does not differ there from the nulls (z 0.27). At f58r at S = ∞ the path is shorter than at the dealt ones (z −1.62, beyond all foreign plants), but not than at the shuffled words (p 0.48).

The negative check `sign` (glyph by glyph, any number of pieces): f66r 0.42 / 0.79 / 0.91 / 0.99 / 1.0 / 1.0, f58r 0.35 / 0.72 / 0.90 / 0.96 / 1.0 / 1.0 at S = 0 / 1 / 2 / 3 / 5 / ∞. Coverage alone thus tells nothing apart. Pieces 1–N instead of 2–4 add 0.03 to 0.1 of coverage and do not get above the dealt wheel.

**Reader and axes** (the best run, 50 draws of the dealt wheel):

| text, S | coverage (dealt p) | steps 0 / 1 / 2+ | readings per word (median, single) | freely | ties | settings in a tie per section |
|---|---|---|---|---|---|---|
| f66r by line, S = 1 | 0.568 (0.12) | 0.59 / 0.41 / 0 | 9, 0.117 | 60,429, 0 | 0.72 | 1 to 9 (mean 1.9) |
| f66r by line, S = 5 | 0.826 (0.45) | 0.29 / 0.24 / 0.47 | 108, 0.008 | 63,770, 0 | 0.83 | 1 to 4 |
| f58r by paragraph, S = 5 | 0.761 (0.02) | 0.27 / 0.26 / 0.47 | 115.5, 0.007 | 76,431, 0 | 0.86 | 1 to 2 |

The axes (a pair before + after as a whole item, the thread stands after a slip, only the center of a sign, 1–N pieces, at f58r the thread across a line) overturn nothing. None gives the drawn wheel a shorter path. Coverage above z 2.18 is had only by the axes of the same cell of f58r at S = 5: a pair as an item 2.46 (10 draws), the thread across a line 2.38, only the center of a sign 2.98 (coverage 0.58). On f66r at S = 5 the center of a sign has z 2.11, the other axes under 1.

**Pins.** `q` is only on ring 1 in `qokar` (places 52, 53). `p` is on ring 1 in `pchchy` (37, 38) and also in `opaiin` (41); the assignment had only `pchchy`. The pieces starting with `ch` give besides `chedaiin` and `chety` (r3) also the parts after the thread `soefchees` and `pchchy` (r1) and `ofchey` and `tchor` (r3).

Lines 1 and 2 of f66r as one section with the thread across a line, S = 5 (`demo_S5.txt`):
- The drawn wheel: the `p` of line 1 lies on the `r` of q3 (37) and the `qok` of line 2 on the `l`/`d` of q4 (52, 53). Between the last `p` (`ypches`) and the first `q` (`qokeedar`) the thread travels 34 places, the prediction was ~16. The intermediate words `okedals` (34–38), `sair` (29–34) and `shekey` (33–48) pull it into q2 and q3 and then up again. It writes 15/18 words in 105 places.
- The best of 20 dealt wheels: `p` on the `l` of q1, `q` on the `171` of q1. It writes 14/18 words in 71 places.
- At S = 1 the thread does not reach the `qok` of line 2 (8/18).

**A demonstration, f66r l. 4 (I290), S = 5, the drawn wheel.** Setting 64: the beak `v` of ring 4 points at `170` of q4, the disc −28.57° = −5.4 signs of the row.
- `qokeeody`: the thread on the `d` of q4 (place 53, the start of the sign), r1 `qok` (from `qokar`, before the thread); the thread on the `d` of q4 (the end of the sign), r4 `eeody` (from `oteeody`, after the thread).
- `qokeody` (twice): `qok` on the `d` of q4, the thread a sign further on the `r` of q4 (54), r4 `eody`.
- `qokar`: `qok` on the `d` of q4, under the same thread r1 `ar`.
- `sheky`: the thread 4 back on the `e` of q3 (49), r4 `shek` (before the thread); the thread on the `172` of q3 (50), r4 `y`.
- `qokeeody`: back on the `d` of q4 (+3), `qok` + `eeody`.
- `okedy`: `y` of q3 (48), r1 `oke` (from `okeey`); `s` of q3 (45), r1 `dy` (from `karody`).
- `kodary`: `169v` of q3 (43) r1 `k`; `p` of q3 (42) r4 `o`; `169v` of q3 r3 `dar` (from `kedar`); `s` of q3 r1 `y`.

The line is 8/8 in 26 places. The best of 20 dealt wheels (`q` on the `171` of q1) writes it in 57 places. Across the whole page, however, the difference vanishes (dealt p 0.45). At −30° exactly one thread on the `d` of q4 writes the first four words without a step. The whole line is 8/8 only at S = 5 (22 places), at S ≤ 3 only 7/8 words. Fable has 10.1 clicks. The units differ: Fable takes the thread as a range of angles and between overlapping ranges counts 0, here the thread stands on a sign and every place is paid for. The same word by word for l. 1, 2 and f58r par. 1, next to the best dealt wheel, is in `demo_S1.txt` and `demo_S5.txt`.

**Limits:**
- Not measured: f66r by paragraphs (pins across a line only in the demonstration), a turn to the boundaries of signs (it changes nothing at I290: −31.16° and −25.57° give the same as −30°), two turning discs 12|3|4, a turn of the disc inside a line, 10 foreign plants.
- Five foreign plants are too few for a distribution. The criterion therefore has no distribution and the verdict is at most "weak".
- The axis `item` only against 10 draws (the search is ten times slower).
- The readings and ties of the reader are computed under the best setting of the section, not over all settings.
- The setting only by beaks at row signs (204 turns 12|34).
- His reading, `ch` and `sh` signs of the wheel, f66r text lines from the paper, the labels of f66r separately (each its own section).

**Files:**
- `control_run.txt`: a plant on the drawn and the dealt wheel, I290;
- `calibrate_<text>.txt`, `calibrate_<text>_34.txt`: foreign plants 0–2 and 3–4;
- `measure_<text>.txt`: S in order against dealt wheels, shuffled words, `sign`, labels;
- `best_<text>_S<k>.txt`: the best run with 50 draws, reader, pins, axes;
- `demo_S1.txt`, `demo_S5.txt`: a word-by-word demonstration, the drawn wheel next to the best dealt one;
- `positions_<text>_S<k>.jsonl`: the sequence of positions, a line per piece (place, sign and quadrant, ring, cut, point, piece, step, setting, turn).
