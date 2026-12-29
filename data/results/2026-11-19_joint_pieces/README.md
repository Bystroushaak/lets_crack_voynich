# 2026-11-19 joint_pieces

```toml
name = "joint_pieces"
date = 2026-11-19
what = "The text chopped into pieces of the wheel (a piece = a run of signs of one item of rings 1 to 4, a word into the fewest pieces) and hypotheses about the use of the wheel tried by pieces: on angles, in units that survive a redrawing of the wheel, and as the number of signs after which an item is cut."
question = "RemoteFox 19 Nov 2026 (the wheel agent's chat): \"good, so chop it up and try the hypotheses again\"; in the middle of the work: \"now we tried with the neighbouring thread to count on the words not having to be written exactly; if you copy it, which you must, because you will not be cutting up a book (and nobody cut it up), then it must work somehow without exact dependence on angles\"; about the count: \"yeah, more like something would tell you where you have to cut it, like the third sign from the left\"; about the quarter: \"couldnt it be determined by which quarter the wheel is turned in? like if it gives 1-4 then it correlates with quadrants and rings and so on no?\"; \"very interesting, verify and so on\""
measure = "`cut`: pieces per word, lengths of pieces, in how many items a piece stands, the most frequent first, middle and last pieces. On angles: `thread` (a piece ends on the ray where the next begins, the best 1 / 2 / 4 / 8 turns by 0.5°), `row_marks` and `row_marks_turned` (the sign of the row under the cut inside an item of ring 1), `row_piece` (a sign of the row + a piece from its ray). In units: `items` (a walk by k items along a ring; item under item at a turn by whole signs of the row, 68 positions). Count: `counts` (after which sign an item is cut, what outside the word determines the count, in bits), `count_quarters` and `count_purity` (the cut against the quarter and ring of the item), `fixed_seam` (one fixed seam per item, word = front + end)."
null = "`thread`, `row_piece`, `items`: a rotated ring with the items in a new order (30 / 30 and 12 / 120 and 40 wheels); `row_marks_turned`: ring 1 turned by every other 0.5°; `counts`: the same column dealt anew within an item (200); `count_quarters`: quarters (rings) dealt among items (2,000); `count_purity`: quarters dealt among items (4,000); `fixed_seam`: one seam per item at a random place (300, for three parts 60)."
control = "Without a planted text: every \"ne\" is weak."
script = "scripts/analysis/kolo/joint_pieces.py cut | thread | row_marks | row_marks_turned | row_piece | items | counts | count_quarters | count_purity | fixed_seam"
commit = "see git log"
verdict = "the cutting and the place of the cut hold as a description (a word 2.07 to 2.25 pieces; head of an item 3 signs in 0.51 to 0.54); hypotheses on angles no, and by his sentence the procedure cannot stand on exact angles; in units of items and 68 positions no (weak); the place of the cut determines nothing outside the word, neither the quadrant nor the ring (weak no); one fixed seam per item does not write more than random seams, so \"the seam is a property of the item\" did not hold as a procedure"
result = "2.25 / 2.07 / 2.15 pieces per word (four pages / A / B), a third of the pieces is one sign, pieces of 2+ signs stand in a single item in 0.41 to 0.48. Thread, a cut over the row, a sign of the row + a piece: nothing above the null. Walk and item under item: 36 tests, the best two 1 of 40. The head of an item 3 signs in 0.53 / 0.51 / 0.54 (all cuts equally 0.22 to 0.24). Quarter = count 8 of 33 / 7 of 35 / 8 of 37 (dealt 8.5 to 9.6); purity 15 of 33 / 17 of 35 / 15 of 37 (dealt 15.3 / 16.8 / 16.0). A fixed seam: random 0.37 / 0.44 / 0.41 of words, \"after the 2nd sign\" 0.42 / 0.51 / 0.47, \"after the 3rd sign\" 0.33 / 0.36 / 0.37."
facts = ["I348", "I349", "I350", "I351", "I352", "I353"]
files = ["cut_run.txt", "thread_pages_run.txt", "thread_A_run.txt", "row_marks_run.txt", "row_marks_turned_run.txt", "row_piece_pages_run.txt", "items_run.txt", "counts_run.txt", "count_quarters_run.txt", "count_purity_run.txt", "fixed_seam_run.txt"]
data_in_git = true
filled = "by hand (write-up, 20 Nov 2026)"
```

## Why

The scribe copies pieces of the wheel. When a word is chopped into the fewest pieces, each of which is a run of signs inside one item, hypotheses about how the wheel is used can be tested on neighbouring pieces: where on the wheel they lie, how far apart, after which sign an item was cut. First on angles, then (after his sentence that the reader redraws the wheel and will not have exact angles) in units that a copy preserves: the order of items and a turn by whole signs of the row, and finally as a count of signs. Text: his four pages (f66r, f58r, f49v, f85r1 in his reading), the rest of the manuscript in the ZL transcription by languages A and B. A bench gallows is read as a bare gallows.

> !! (RemoteFox, 19 Nov 2026 19:32, the wheel agent's chat) "it is not a bug, just a thing that is practical and we have to take it into account, wheels imho still rotate, but it must somehow be used in a way that allows approximate redrawing"

## What came out

**Result:** the chopping and the place of the cut hold as a description; all hypotheses about where on the wheel the pieces lie (angles, order of items, 68 positions) ne (weak, without a planted text); the place of the cut is visible in a word, but nothing outside the word determines it, and a fixed seam per item the text does not write.

### Chopping (`cut_run.txt`)

| | four pages | language A | language B |
|---|---|---|---|
| words | 1,137 | 11,337 | 23,188 |
| pieces per word | 2.25 | 2.07 | 2.15 |
| words of 1 / 2 / 3 / 4 pieces | 0.20 / 0.43 / 0.29 / 0.06 | 0.27 / 0.47 / 0.20 / 0.05 | 0.21 / 0.49 / 0.25 / 0.04 |
| pieces of 1 / 2 / 3 / 4 signs | 0.36 / 0.33 / 0.19 / 0.08 | 0.41 / 0.32 / 0.17 / 0.06 | 0.35 / 0.33 / 0.18 / 0.10 |
| pieces of 2+ signs in a single item | 0.44 | 0.48 | 0.41 |

The first piece of a word is most often one sign (four pages `ch` 142, `sh` 100, `q` 68, `o` 50, `y` 47, then `qok` 37, `d` 33), the last a short ending (`dy` 128, `y` 79, `ol` 48, `ar` 40, `aiin` 38, `or` 37). Examples of chopping: `qok·eeody` (f66r line 5), `ot·ched·y`, `q·oke·dy`, `ch·eol`.

### On angles

- **Thread** (`thread_pages_run.txt`, `thread_A_run.txt`): neighbouring pieces of 2+ signs inside a word and across a space, the first ends on the ray where the second begins, on rings 1, 3, 4 (also the same ring), 1 to 8 best turns. Four pages: the best 2 of 30 wheels with items in a new order (`3 > 1` inside a word and `4 > 3` with four turns, `4 > 1` across a space 3 of 30); language A the best 8 of 30. Language B was not run.
- **A cut over a sign of the row** (`row_marks_run.txt`, `row_marks_turned_run.txt`): cuts inside an item of ring 1 (four pages 328 cuts in 47 places, A 2,700 in 57, B 5,451 in 65). Over the beaks `v`, `x` a cut never (four pages 0 of 328, A 17 of 2,700, B 11 of 5,451), but at another turn of ring 1 it is so for 68 of 719 turns. Over a special sign of the row at all (`v`, `x`, 169v to 172) 0.14 / 0.13 / 0.16 of cuts against 0.25 of all places where an item of ring 1 can be cut; numbered signs alone 45 cuts against 63.7 for other turns (250 of 719 equally few). Over `d` 39 cuts against 7.8 (31 of 719 turns equally), it is carried by the single cut `qok|ar`.
- **A sign of the row + a piece from its ray** (`row_piece_pages_run.txt`, four pages): a word begins with one sign of the row and the next piece begins on the ray of a copy of that sign (or a piece ends on the ray of the sign after it). Ring 1 in the drawn position 9 of 149 (turned on average 8), 6 of 96 (5); ring 3 the best 1 of 30 only for "piece + sign" (51 of 117 against 42).

By his sentence (the box above) a procedure cannot stand on exact angles; the "ne" here is mainly a confirmation that angles read nothing.

### In units of items and 68 positions (`items_run.txt`)

Neighbouring pieces of 2+ signs standing in at most three items (four pages 172 pairs inside a word and 180 across a space, A 1,275 and 2,272, B 2,420 and 3,643).

- **Walk:** the next piece is from an item k further along the same ring (k = −3 to +3): over 120 orders only ring 4 by one item (A across a space k −1: 11 against 0, B inside a word k +1: 8 against 0), a few pieces; neighbouring items of ring 4 across a seam are known from I327 and I328.
- **Item under item:** the next piece from an item of another ring that lies over the same signs of the row at some of the 68 turns (by whole signs of the row); 36 tests (6 pairs of rings × inside a word and across a space × 3 texts), the best twice 1 of 40 (B `3 > 4` inside a word and across a space).

### Count: where an item is cut (`counts_run.txt`)

Pieces of 2+ signs standing in a single item: the head = the first n signs of an item, the tail = the item from the n-th sign.

| | four pages | language A | language B |
|---|---|---|---|
| heads / tails | 238 / 359 | 1,655 / 3,739 | 5,644 / 5,429 |
| the head has 3 signs | 0.53 (all cuts equally 0.24) | 0.51 (0.24) | 0.54 (0.22) |
| the head has 2 or 3 signs | 0.89 | 0.91 | 0.80 |
| the tail has 2 or 3 signs | 0.79 | 0.88 | 0.82 |

An item has one prevailing place of the cut and it holds for the head and the tail: `qok|ar`, `pch|chy`, `ok|eey`, `op|aiin`, `dai|ir`, `yt|y` (exceptions in B `qo|kar` 348 and `qoka|r` 350 beside `qok|ar` 749). What reduces the uncertainty of the count (bits, in brackets the same column dealt within an item):

- the end of the previous word: A 0.050 and 0.038 (0.050 and 0.033), B 0.025 and 0.028 (0.022 and 0.023; 9 and 5 of 200 equally high), head and tail; practically nothing;
- the first word of a line, the place in a line: nothing;
- the piece beside in the word (after the head 0.39 to 0.50 bit, before the tail 0.26 to 0.30) and the first sign of the word for the tail: a lot, but it is the spelling of the same word (a circle), not a setting.

### The cut against the quarter and the ring (`count_quarters_run.txt`, `count_purity_run.txt`)

- "A cut after the n-th sign = the number of the quarter of the item": 8 of 33 / 7 of 35 / 8 of 37 items, quarters dealt among items 8.5 / 8.9 / 9.6. Ne.
- "n = the number of the ring": four pages 13 of 33 (dealt 8.9; 75 of 2,000 equally), A 8 of 35 (7.3), B 11 of 37 (8.8). Ne.
- Purity (for each quarter the most frequent count, under any assignment quarter → count, i.e. nothing selected after looking): by items 15 of 33 / 17 of 35 / 15 of 37, dealt 15.3 / 16.8 / 16.0. By cuts only in B with halves 13|24 47 of 4,000, and with `ch`/`sh` as two strokes 4,000 of 4,000: carried by a few frequent items. The pattern 2–3–2–3 by quarters, which was seen after looking, falls with it.
- The choice of a cut for items with more cuts (`qokar`, `lkeeol`, `tchor`, `oteeody`, `sheky`) does not depend on `p`/`f` in the line.

### One fixed seam per item (`fixed_seam_run.txt`)

Every item of the wheel is a front and an end with one fixed seam; a word is an item, a front, an end, or a front + an end. The share of written words:

| seam | four pages | language A | language B |
|---|---|---|---|
| without a seam (only whole items) | 0.194 | 0.248 | 0.201 |
| a random seam per item (mean) | 0.369 | 0.441 | 0.412 |
| after the 2nd sign | 0.416 (30 of 300 random equally) | 0.505 (35) | 0.468 (18) |
| after the 3rd sign | 0.325 (265) | 0.358 (296) | 0.368 (278) |
| in the middle (a longer front) | 0.451 (0) | 0.520 (17) | 0.487 (5) |
| the seam that the text shows most often | 0.358 | 0.492 | 0.442 |
| with three parts: after the 2nd sign / random | 0.688 / 0.603 | 0.707 / 0.643 | 0.759 / 0.637 |

No simple rule of the seam writes much more than seams placed randomly, and "after the 3rd sign" writes less. The wheel agent's reading of 19 Nov 20:19, that the place of the cut is a property of the item (front | end) and only which front joins which end is variable, thereby did not hold as a procedure: "3 signs from the left" describes the pieces after chopping, the text does not write it forward. The unwritten words are still the same: `ch` + an end (`chol`, `chor`, `chy`, `chey`), `-edy` (`qokeedy`, `qokedy`), `qot-`.

**Limits:** without a planted text; the chopping is one (the fewest pieces, then the longest pieces) and a piece can stand in more places of the wheel, for the measures only pieces with a single or at most three places are taken; thread and a cut over the row on angles by 0.5° (a precision that a redrawn copy does not have); `thread` not run on language B; the counts in bits are small and dealing within an item is the only null.

**Files:** `cut_run.txt`, `thread_pages_run.txt`, `thread_A_run.txt`, `row_marks_run.txt`, `row_marks_turned_run.txt`, `row_piece_pages_run.txt`, `items_run.txt`, `counts_run.txt`, `count_quarters_run.txt`, `count_purity_run.txt`, `fixed_seam_run.txt`.

The probes were run on 19 Nov outside the repo (`pieces.py`, `pieces_marks_turn.py`, `pieces_row.py`, `pieces_items.py`, `counts.py`, `counts_quarters.py`, `counts_verify.py`, `seams.py`); the script in the repo gives the same numbers, the printouts are identical to the character with one exception: the row "over a special sign of the row" in `row_marks_run.txt` the probe counted only from `v` and `x`, because it named the numbered signs of the row `169v`…`172`, whereas the wheel has them as `@169;v`…`@172;`; in the repo it is fixed (0.14 / 0.13 / 0.16 of cuts against 0.25 of places instead of 0.00 / 0.01 / 0.00 against 0.08).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py cut
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words pages
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words A
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks_turned
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_piece --words pages
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py items
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py counts
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_quarters
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_purity
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py fixed_seam
```
