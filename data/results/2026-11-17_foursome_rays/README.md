# 2026-11-17 foursome_rays

```toml
name = "foursome_rays"
date = 2026-11-17
what = "Four letters, each in its own copy of the row, and what lies above and below them when the wheel stands; after a word it is turned by something"
question = "When the wheel stands in one turn and the k-th letter of a foursome is the sign of the k-th quarter of the row whose ray cuts a piece on ring 1, 3 or 4: does the order of quarters round and round write more words than other orders?"
measure = "Rings 3 and 4 turned by a bare beak `v` onto a sign of the row (68 × 68 turns), ring 1 as drawn. Words written in a row: each line at its best turn, each page at its best, and each line under the best rule of a step (after every word every rotating ring by 0, 1 or 2 signs of the row, one rule for all pages)."
null = "Other orders of four different quarters and orders that hold one quarter: the same search, the same freedom."
control = "A planted text: 30 lines written under the order 1234, the turn drawn per line, without errors: `foursome_rays_plant_whole_run.txt` (passed), `foursome_rays_plant_cut_run.txt` (did not pass); tests/analysis/test_foursome_rays.py"
script = "scripts/analysis/kolo/foursome_rays.py"
commit = "see git log"
verdict = "no for `whole` pieces (the whole item), where the measure has power (with the word as a quadruple a weak lead of the round-the-circle order, 14 words of 1,135); with cut pieces (`cut`) the measure does not see the order of the quadrants and the manuscript was not run on it"
result = "Pieces `whole`, the turn held per line, of 1,135 words: across words round and round 461 and 473, crosswise 461 to 474, one quarter 395 to 471; word as a foursome round and round on average 362.0, crosswise 348.3. Check: `whole` the true order 270 of 270, the others at most 167 (passed); `cut` the others 266 to 270 (did not pass)."
facts = ["I337"]
files = ["foursome_rays_plant_whole_run.txt", "foursome_rays_plant_cut_run.txt", "foursome_rays_whole_34_on_run.txt", "foursome_rays_whole_34_word_run.txt"]
data_in_git = true
filled = "by hand (write-up, 17 Nov 2026)"
```

**Question.** RemoteFox 17 Nov 2026, on the first test (`data/results/2026-11-17_dial_foursome/`): "the idea was rather that you simply assign a letter, not that you ride the beak onto it, you simply look, at some rotation of the wheels, at what is below / above those letters and then you copy that" and "yes, and then you simply turn it by something". The letters therefore do not turn the wheel: the wheel stands, a letter is a sign of the row in its quarter and what is copied is what its ray crosses on the rings above and below it; after copying it is turned by something.

**The check decided what can be measured.**
- Pieces `cut` (a whole item or a part before or after the ray): a text written by the order 1234 writes the true order entirely (270 of 270 words), but the other five orders almost entirely too (266 to 270) and one held quarter 244 to 255; one turn held across all 30 lines, each of which was written with a different one, 239 to 250. As long as the letter is not determined (any of the 17 signs of a quarter, any ring, any cut), the order of quarters and the turn hardly matter. It did not pass, the manuscript was not run.
- Pieces `whole` (only a whole item): the true order 270 of 270, the other orders 158 to 167, a held quarter 101 to 122, one turn across all lines 145. It passed.

**Verdict for `whole`: ne.** Four pages of his reading, 1,135 words (`foursome_rays_whole_34_on_run.txt`, `foursome_rays_whole_34_word_run.txt`):

| count | order | turn held per line | held per page | best step after a word |
|---|---|---|---|---|
| across words | round and round (1234, 1432) | 461, 473 | 365, 382 | 458, 473 |
| across words | crosswise (4 orders) | 461 to 474 | 354 to 383 | 460 to 472 |
| across words | one quarter | 395 to 471 | 356 to 429 | 390 to 461 |
| word is a foursome | round and round (8 orders) | 345 to 384 | 237 to 309 | 343 to 377 |
| word is a foursome | crosswise (16 orders) | 325 to 378 | 220 to 280 | 322 to 378 |
| word is a foursome | one quarter | 395 to 471 | 356 to 429 | 390 to 461 |

- With the count across words the order round and round does not write more than the order crosswise; on the planted text the difference was 270 against at most 167.
- With a word as a foursome the order round and round is on average 14 words higher (362 against 348 per line, 260 against 241 per page, 359 against 348 with a step), the ranges overlap, the direction does not matter (along the direction of the row 345 to 371, against it 345 to 384) and one held quarter writes more than either. Weak, without a null that would say how much such a difference gives by chance; do not build on it.
- A step after a word adds nothing against the turn held per line.
- 580 to 661 words of 1,135 are not written at any turn: the text mostly does not write whole items of the wheel.

**Limits.**
- The turn is only "a bare beak of a ring on the middle of a sign of the row" (68 per ring), only rings 3 and 4 rotate; which mark is placed and that ring 1 stands is the wheel agent's choice. The combinations 1,3 and 1,4 the script can do (`--turning`), not run.
- The step comes after a word, not after a foursome inside a word; with the count `word` it is the same.
- A letter copies one piece from one ring. A stricter form, where the ray gives a fixed output from all rings at once (68 outputs per turn), is not built; he has not yet answered the question whether everything is copied or one ring.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py plant --pieces whole --lines 30
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py plant --pieces cut --lines 30
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py run --pieces whole --turning 3,4 --count on
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py run --pieces whole --turning 3,4 --count word
```
