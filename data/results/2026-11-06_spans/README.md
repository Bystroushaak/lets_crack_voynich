# 2026-11-06 spans

```toml
name = "spans"
date = 2026-11-06
what = "A piece between two threads (item 1 of the thread plan of the wheel): a letter = the signs of the output ring between the thread of the letter and the thread of the next letter, 1–10 signs, without filler; VM operation `steps.Composer.span_book`, a plant by the same book, strict reading, a check and a family of programs q1–q4 on f58r and f66r."
question = "Does the wheel write text so that the scribe copies what lies on the output ring between the threads of two consecutive letters? Does the measure I281 see it on a plant, and does any program write the manuscript?"
measure = "dV = V(text) − V(atoms), dW = words read of the text − of atoms (I281) via `scoring.score_program` with the strict reading (the register of the promise of the next letter); on the manuscript the share of the words that the program writes at all (strict flat reading, the best table of the paragraph), and the flat dW of every program of the family; babble = the share of neighbouring words that are the same and that differ by one unit."
null = "atoms (the units of the paragraph dealt among its words, the same code and freedom); family null = the best program of the family on the second dealing of atoms; on a plant the false programs of the same family. Coverage is without filler a necessary condition and needs no null."
control = "A plant without filler (F = 0) written by the true program `q3+thread4+arc_one`, shape of f58r, Latin in 17 classes, draws favourable (1) and valid (11), clean and with 4 % of scribe errors, loss of letters ≤ 0.2 per paragraph; the truth 1st of 5 by dW and dV on all 4 plants."
script = "scripts/bruteforcers/short_programs/spans.py, spans_check.py, spans_page.py; operation steps.py (span_book), reading reading.py (read_walking)"
commit = "d5c9a435, 0e82764b, e4cd8c9c"
verdict = "no in the space: by the shorter path and only clockwise, input q1–q4, 0–2 steps, output ring 1/3/4"
result = "Without filler the true program must write almost every word (plant 95–100 %); the programs of the shorter way (`arc_one`, `arc_item`, `arc_next`, 285 each) write on f58r and f66r only 3–13 % of the words, so none is the true one. Independently: the shorter way predicts 38–46 % of neighbouring words differing by a unit, f58r has 4.9 %, f66r 3.6 %. Only clockwise does not hold the loss bound (at best 0.23 to 0.46 in the worst paragraph) and a word would be a contiguous stretch of the ring, which only ~15 % of the words of the manuscript are, the same as for a shuffled wheel; the same holds for `any`."
facts = ["I283"]
files = ["spans_check_run.txt", "spans_loss_probe_run.txt", "spans_page_f58r_run.txt", "spans_page_f66r_run.txt", "spans_page_f58r_arc_item_run.txt", "spans_page_f58r_arc_next_run.txt"]
data_in_git = true
```

**Operation.** A letter finds its place on the row (a fixed quadrant q1–q4) and the thread is stretched. 0–2 steps take it to the output ring 1, 3 or 4 (P-A). The letter writes the signs of the output ring between its thread and the thread of the next letter, across the boundaries of items, 1–10 signs. A longer or empty piece means a lost letter. The last letter of the word is an axis: `*_one` one sign after the thread, `*_item` from the thread to the end of the item, `*_next` up to the thread of the first letter of the next word. The direction is an axis too: `span_*` only clockwise, `arc_*` the shorter way (an arc ≤ half a circle, read clockwise from the earlier thread; a doubled letter copies one sign after the thread). The book is `[setting, 17, 18]`, column = the next letter. The plant and the reading stand on the same book. The strict reading (`spans.SpanWalk`) keeps the promised next letter in a register and rejects another letter (FAIL). A word that it does not read it skips as hidden letters (`slip exact`). The free reading of the same book (any piece at a letter) reads anything, as I262 (a probe on `q2+thread4+span_one`, outside the printouts: plant 1.00, atoms 0.992).

**Only clockwise.** With a fixed quadrant only pairs of letters can be written where the thread of the next lies ≤ 10 signs clockwise behind the thread of the previous. Ring 1 has ~2.2 signs per place of the row, ring 3 ~1.4, ring 4 ~0.85. The best favourable draw over whole families (119 / 285 / 285 programs) loses in the worst paragraph 0.46 (`span_next`), 0.33 (`span_one`) and 0.23 (`span_item`) of the letters, the bound is 0.2 (`spans_loss_probe_run.txt`). A word without a loss is moreover a contiguous stretch of the output ring, regardless of the setting, key and input (also `any`). The wheel agent measured on the manuscript that such words are ~15 %, the same as for a shuffled wheel (`~/.cache/kolo_pouziti_save/contiguous.py`, outside the repo).

**The shorter way: the check `arc_one` passed** (`spans_check_run.txt`, true program `q3+thread4+arc_one`, F = 0):

| draw | scribe errors | loss by paragraphs | truth dW / dV | false dW (4 programs) |
|---|---|---|---|---|
| favourable 1 | 0 | 0.021 / 0 / 0.010 | +0.292 / +3,302 | −0.013 to +0.131 |
| favourable 1 | 4 % | 0.021 / 0 / 0.010 | +0.287 / +3,220 | −0.019 to +0.137 |
| valid 11 | 0 | 0.072 / 0.109 / 0 | +0.341 / +3,997 | −0.019 to +0.019 |
| valid 11 | 4 % | 0.072 / 0.109 / 0 | +0.330 / +3,791 | −0.029 to +0.013 |

The truth is 1st by dW and dV in all four draws. The nearest false programs are related turns of ring 4 (`q1+opposite+prev2+thread4`, `q1+opposite+find4`), a gap of ~0.15 dW. The plant reads 0.95 to 1.00 of the words, atoms 0.62 to 0.71. The loss bound holds for the whole family with a margin: the best programs lose in the worst paragraph 0.03 to 0.14.

**Manuscript.** Without filler the coverage is a necessary condition: the true program must write almost every word, which the plant does (0.95 to 1.00).

| page, axis | programs | words writable by the program (median / max) | atoms (median) | flat dW median / max | family null max | babble: same / by a unit |
|---|---|---|---|---|---|---|
| f58r `arc_one` | 285 | 0.056 / 0.115 | 0.094 | −0.038 / −0.005 | +0.032 | 0.005 / 0.049 |
| f66r `arc_one` | 285 | 0.031 / 0.073 | 0.070 | −0.038 / −0.017 | +0.004 | 0.011 / 0.036 |
| f58r `arc_item` | 285 | 0.080 / 0.123 | 0.072 | +0.003 / +0.059 | +0.032 | |
| f58r `arc_next` | 285 | 0.072 / 0.134 | 0.088 | −0.021 / +0.016 | +0.032 | |
| plant `arc_one` (check) | | 0.95–1.00 | 0.62–0.71 | +0.29 to +0.34 | | 0.003–0.024 / 0.38–0.46 |

The full tier (the 4 best and 2 random programs per page, `arc_one`) has all 12 programs dropped by the cheap filter (f58r 4× `degenerate`, 2× `reads_too_little`; f66r 6× `reads_too_little`), so there is no Latin.

**What follows.** A piece between the threads with a fixed quadrant writes a small vocabulary of short pieces from one quadrant of the output ring. The manuscript cannot be written with this vocabulary, a program writes 3 to 13 % of its words. The babble that the hypothesis predicts the manuscript does not have (ten times fewer neighbouring words differing by a unit). Both hold without a key and for f58r and f66r. The positive flat dW at `arc_item` (the best +0.059) changes at most the shape of the edges of words on the null, it does not affect the "no", because the coverage stays at 8 to 12 %. The wheel agent therefore had the positional null not run.

**Limits:** only a fixed quadrant q1–q4, 1–3 steps, output 1/3/4, one setting per paragraph. `any` by the shorter way not tried. The check on one true program in 4 draws. `arc_item` and `arc_next` only on f58r and only by the cheap tier. The loss clockwise is from a probe before the rule of the doubled letter (it does not lower the loss below the bound). The strict reading cannot do a hidden lost letter, a word with it is not read.

**Files:** `spans_check_run.txt` (check), `spans_loss_probe_run.txt` (loss by axes), `spans_page_f58r_run.txt`, `spans_page_f66r_run.txt` (manuscript `arc_one`), `spans_page_f58r_arc_item_run.txt`, `spans_page_f58r_arc_next_run.txt`.
