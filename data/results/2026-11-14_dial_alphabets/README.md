# 2026-11-14 dial_alphabets

```toml
name = "dial_alphabets"
date = 2026-11-14
what = "A condition of a readable cipher for the family of two rotating discs, on the wheel itself: does every letter have its own piece when the marks hold their quarter?"
question = "Is there in the family of two rotating discs (one knife per disc) a procedure in which each of the 17 signs of the row copies, at every position of the second disc, a piece that no other sign copies?"
measure = "For a part of a disc and a pair of marks (`dial_sieve.parts_of`, `dial_pairs`), marks on the middles of signs: at every position of the second disc in one quarter the share of the 17 letters of the disc in one quarter that copy a piece (`written`) and that copy a piece that no other letter copies there (`own`), for every pair of quarters. The discs do not meet in this condition, so the whole shape of `dial_sweep.py` (20 pairs of marks × 320 parts of ring 3 × 328 parts of ring 4 = 2,099,200 procedures) is pairs of parts; a procedure gets its best pair of quarters, where the smaller of the two `own` is the largest."
null = "All special signs as marks at drawn angles (`--marks-draw N`, 3 draws)."
control = "tests/analysis/test_dial_alphabets.py; no text, the wheel is counted"
script = "scripts/analysis/kolo/dial_alphabets.py"
commit = "see git log"
verdict = "no: no procedure of the form gives every letter its own piece; at most 12 of 17, and marks at drawn angles give at least as much (the wheel is on them or below them)"
result = "Of 2,099,200 procedures a share of letters with an own piece (the smaller of the two discs, the best pair of quarters) of at least 0.8 is had by none, at least 0.7 by 18 (the most 0.706 = 12 of 17), at least 0.5 by 180,877. By discs: ring 3 at most 0.706 (5 parts and marks of 6,400 have ≥ 0.7), ring 4 at most 0.706 (72 of 6,560). Marks at drawn angles: ≥ 0.8 none, ≥ 0.7 is had by 84, 87 and 21, ≥ 0.5 by 185,044, 179,170 and 179,745; the most 0.765, 0.706 and 0.765."
facts = ["I325", "I326"]
files = ["dial_alphabets_run.txt", "dial_alphabets_marks1_run.txt", "dial_alphabets_marks2_run.txt", "dial_alphabets_marks3_run.txt", "dial_alphabets_pairs_run.txt", "dial_alphabets_pairs_marks1_run.txt", "dial_alphabets_pairs_marks2_run.txt", "dial_alphabets_pairs_marks3_run.txt", "dial_alphabets_pairs_whole.json", "dial_alphabets_pairs_whole_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** The planted text (`data/results/2026-11-14_dial_plant/`) showed that the family "a letter sets the mark of its disc on a sign of the row, the mark cuts a piece" is readable for its own reader only when the quarter in which the mark stands is a state that the reader knows, and then 40 to 60 % of letters have no piece in the given quarter. RemoteFox 22 Oct 2026: the book was written and read by five scribes; 2 Nov 2026: "if there is a space under it, we can throw it all away". A cipher of this family therefore needs that in the quarters in which it works every letter copies a piece and no two letters the same one. That is a condition on the wheel itself, without text, and can be computed exactly over the whole shape of 13 Nov, because the discs do not meet in it.

**Verdict: ne.** None of 2,099,200 procedures (one knife per disc) gives each of the 17 letters an own piece, not even in its best pair of quarters. The best give an own piece to 12 letters of 17 (0.706); above 0.8 there is none. The wheel with marks at drawn angles gives at least as much (the most 0.765 = 13 of 17 in two draws of three, and above 0.7 have 84, 87 and 21 procedures against 18 for the wheel): the wheel as drawn is not above the draws in any row, so the special signs are not placed so that this family has a complete alphabet. It is a "ne" by construction, independent of the text: as a cipher that a reader with the same wheel reads in one way, this shape does not work.

**Numbers** (`dial_alphabets_run.txt`; marks on the middles of signs). The share of letters with an own piece, procedures with at least that many:

| | ≥ 1.00 | ≥ 0.95 | ≥ 0.90 | ≥ 0.80 | ≥ 0.70 | ≥ 0.50 |
|---|---|---|---|---|---|---|
| the wheel as it is (2,099,200 procedures) | 0 | 0 | 0 | 0 | 18 | 180,877 |
| marks at drawn angles, draw 1 | 0 | 0 | 0 | 0 | 84 | 185,044 |
| draw 2 | 0 | 0 | 0 | 0 | 87 | 179,170 |
| draw 3 | 0 | 0 | 0 | 0 | 21 | 179,745 |

By discs, the wheel as it is: ring 3 (6,400 parts and pairs of marks) ≥ 0.7 has 5, ≥ 0.5 has 1,983; ring 4 (6,560) ≥ 0.7 has 72, ≥ 0.5 has 1,953. The best parts have a fixed mark (a sign of the row or a beak of ring 1) that cuts the ring of the disc: "the sign under `171` of the row on ring 3" (0.706), "the piece after `169v` of the row on ring 4" (0.706).

**On letters** (a computation in the wheel agent's chat, no command): which letters lack an own piece differs from part to part (`o d x k 171`; `o l r k 169v e`; `d r k m 170`; `r v m f 170`) and among them are common letters of the text. They are not special signs of the row, so it does not follow that the alphabet would be smaller than 17.

**Two knives per disc, the second as a substitute** (`pairs`, added 14 Nov 2026 in the evening; `dial_alphabets_pairs_run.txt`, three draws of the null `dial_alphabets_pairs_marksN_run.txt`). RemoteFox 8 Nov 2026 10:42:51: "if there is something here in this circle at the beak, then you take single signs. if not, then you copy the right part. if so, then you skip the sign"; 14 Nov 2026: "if you want, you can test it". In the simplest form: a letter gives the piece of the first part, and when that cuts nothing at the given position, the piece of the second. For every ordered pair of parts of a disc and a pair of marks (2,048,000 for ring 3, 2,151,680 for ring 4) the share of letters with an own output in the best pair of quarters:

| | ring 3: 17 of 17 | ≥ 0.90 | ring 4: 17 of 17 | ≥ 0.90 |
|---|---|---|---|---|
| the wheel as it is | 310 | 4,645 | 264 | 3,636 |
| marks at drawn angles, draw 1 | 455 | 4,680 | 676 | 4,622 |
| draw 2 | 330 | 5,005 | 684 | 4,483 |
| draw 3 | 315 | 4,830 | 880 | 5,260 |

Complete alphabets therefore exist with a second knife (with one none), but the wheel does not have more of them than marks at drawn angles; on the disc of ring 4 it has fewer than every draw. And all 574 complete pairs are without a knife between the two rotating discs (`dial_alphabets.py whole`, `dial_alphabets_pairs_whole_run.txt`): the piece in them depends on the position of a single disc, it is a fixed table letter → piece for each disc, i.e. a shape that I299 and his rule of 26 Oct against a static encoder exclude. Parts with a knife between the discs, the only ones in which the piece depends on both discs (72 of 320 and 72 of 328 parts), give a complete alphabet not even with the substitute. From the complete pairs 4,092 procedures can be assembled (a pair for each disc under the same marks, complete in the same pair of quarters, `dial_alphabets_pairs_whole.json`); they have not been tried on text. The join `--join both` (both pieces in a row) has not been run.

**Limits.** One knife per disc (the shape of 4.2 million procedures of 13 Nov; the order of discs in a word plays no role here, hence 2.1 million). Of the procedures with more parts per disc only the substitute is computed (the section above); a free choice among parts (growth of 13 Nov) is not. The mark on the middle of a sign; the form with the mark anywhere on the sign (`--on sign`) has not been run. The condition is necessary for a readable cipher of this family, it says nothing about other families.

**Commands** (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_alphabets.py run > results/2026-11-14_dial_alphabets/dial_alphabets_run.txt`; with `--marks-draw N` for N = 1, 2, 3 into `dial_alphabets_marksN_run.txt`.
