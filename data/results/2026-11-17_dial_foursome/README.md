# 2026-11-17 dial_foursome

```toml
name = "dial_foursome"
date = 2026-11-17
what = "Four letters at once, each in its own copy of the row: is the copy of the sign on which a letter is placed given by the order of the letter in the foursome?"
question = "Does the family of two rotating discs write more words when the quarters of the row go by letters round and round (1234, 1432) than when they go in another order?"
measure = "A `dial_sweep.py` procedure (a letter turns a disc with the mark onto its sign of the row and one piece is copied); the k-th letter of a foursome may stand only in the k-th quarter of the order. Words written in a row from the position and place in the foursome where the previous word ended; the count of letters runs across words (`on`), or begins with every word (`word`). A bench read as its gallows."
null = "Other orders of four different quarters (the same number, the same freedom): with `on` 6 orders, of them 2 round and round; with `word` 24, of them 8 round and round. Beside it a letter on any copy (the ceiling) and orders that hold one quarter."
control = "A planted text written by one procedure under the order 1234, without errors: `dial_foursome_plant_*_run.txt`; tests/analysis/test_dial_foursome.py"
script = "scripts/analysis/kolo/dial_foursome.py"
commit = "see git log"
verdict = "no (only for the family of one knife per disc): the round-the-circle order does not write more than the crosswise order, in none of the three layouts and with neither of the two countings"
result = "The order of quarters round and round minus crosswise, median per procedure, count across words: `12|3|4` −5.2 words (higher for 426 of 1,159), `1|2|34` −6.9 (156 of 436), `1|23|4` −9.4 (92 of 268); count from the start of a word +1.1 / −0.1 / −1.9. A letter on any copy 559 / 569 / 567.5 words of 1,135. Planted text: the true order 400 of 400, the best other 223 / 209 / 329."
facts = ["I336"]
files = ["dial_foursome_summary_run.txt", "dial_foursome_plant_12_3_4_run.txt", "dial_foursome_plant_1_2_34_run.txt", "dial_foursome_plant_1_23_4_run.txt", "dial_foursome_on_run.txt", "dial_foursome_word_run.txt", "dial_foursome_1_2_34_on_run.txt", "dial_foursome_1_2_34_word_run.txt", "dial_foursome_1_23_4_on_run.txt", "dial_foursome_1_23_4_word_run.txt", "dial_foursome_sample_1_2_34_run.txt", "dial_foursome_sample_1_23_4_run.txt"]
data_in_git = true
filled = "by hand (write-up, 17 Nov 2026)"
```

**Question.** RemoteFox 17 Nov 2026: "what if it is enciphered so that from each alphabet on wheel 2 one letter is taken, so we will be doing 4 letters at once each in its own quadrant". The family of two rotating discs of 13 Nov let a letter stand on any of the four copies of a sign and then read a word in dozens of ways. Here the copy is determined by the order of the letter in the foursome, so the scribe has no choice and a reader who counts knows the copy. To his "or with rotations" (words in `q` stand next to each other, `qokar` lies only over the fourth quarter) there are, beside the drawn layout `12|3|4`, two where ring 1 turns against the row: `1|2|34` and `1|23|4`.

**Verdict: ne, and only for this family.** The order round and round writes the same or a few words less than orders that cross the row. The family has a ceiling known from I325 (in a quarter not every letter has an own piece; planted texts lost 14 to 32 % of letters), so about the idea outside it the result says nothing.

**Numbers** (`dial_foursome_summary_run.txt`; four pages of his reading, 1,135 words, medians of words written in a row over procedures):

| layout | procedures | any copy | round and round, `on` | crosswise, `on` | round − crosswise, `on` | round − crosswise, `word` |
|---|---|---|---|---|---|---|
| `12|3|4` | 1,159 seeds of 13 Nov | 559 | 281 and 282 | 284 to 285 | −5.2 words, better for 426 | +1.1 words, better for 630 |
| `1|2|34` | 436 drawn | 569 | 304 and 308 | 315 to 321 | −6.9 words, better for 156 | −0.1 words, better for 217 |
| `1|23|4` | 268 drawn | 568 | 301 and 303 | 310 to 311 | −9.4 words, better for 92 | −1.9 words, better for 105 |

- A fixed copy costs about half of the words when counting across words and three quarters when counting from the start of a word (130 to 153 of 1,135 in `12|3|4`).
- With the count `word` in `12|3|4` the most is written by orders beginning with the fourth quarter, round and round and crosswise equally (4123 best for 98 procedures, 4132 for 103.5): it is `qokar` over the fourth quarter, not the foursome.
- The order round and round with the count `on` is in all three layouts 5 to 9 words below the others. With two alternating discs the order round and round gives each disc two opposite quarters and the order crosswise two neighbouring ones; I read the difference as this property of the construction, not as a finding.

**Check.** A text written by a procedure under the order 1234 is written entirely (400 of 400) by the same procedure under the true order and by less under another: `12|3|4` at most 223 (foreign procedures at most 190), `1|2|34` 209 (foreign 263), `1|23|4` 329 (foreign 331; here the gap is the smallest). Letters without a piece in their quarter: 19 %, 32 %, 14 %.

**Limits.**
- One knife per disc, the discs alternate after a letter, one piece per letter: the construction of the family of 13 Nov, not his word.
- For `1|2|34` and `1|23|4` there are no seeds from the pool; the procedures are drawn (2,000 draws, kept are those that with a letter on any copy write at least 0.4 words in a row). The threshold is the wheel agent's choice.
- The last row of the printouts `dial_foursome_on_run.txt` and `dial_foursome_word_run.txt` (the best order round and round against the median of all) is a biased measure from the first version of the script; `dial_foursome_summary_run.txt` applies.
- On the same day he specified that the letters do not turn the wheel ("the idea was rather that you simply assign a letter, not that you ride the beak onto it"): that is tried by `data/results/2026-11-17_foursome_rays/`.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --seeds ../scripts/dial_sweep_seeds.json --count on --out results/2026-11-17_dial_foursome/dial_foursome_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py sample --layout '1|2|34' --draws 2000 --least 0.4 --out results/2026-11-17_dial_foursome/dial_foursome_sample_1_2_34.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --layout '1|2|34' --seeds results/2026-11-17_dial_foursome/dial_foursome_sample_1_2_34.json --count on --out results/2026-11-17_dial_foursome/dial_foursome_1_2_34_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py summary results/2026-11-17_dial_foursome/dial_foursome_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py plant --key 1.4.110.35+60 --turn 1234 --words 400 --others 12
```
