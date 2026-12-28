# A word as two discs and a counter

> !! **Candidate.** A word of the manuscript can be cut into ten small places, but those places are not free. It behaves like three larger parts: a front piece, a count of `e` and a back piece. The front piece has about seventeen ordinary settings, the back about fifteen, the count of `e` three. But even these three parts are not independent: the front piece shares 0.56 to 0.74 bits with the back. Two discs of seventeen positions and a small counter are therefore a description of the shape of a word, not evidence of an aid.

*Observation, 2 Oct 2026. RemoteFox's assignment: [is a word a row of small rings, each with a couple of positions](../archiv/EXPERIMENTY_do_2026-10-29.md#je-slovo-rada-malych-krouzku-z-nichz-kazdy-ma-par-poloh)? Measured on the paragraph text of [hands 1, 2 and 3](../../SCRIBES.md) in the transcription `data/ZL3b-n.txt`. Script `scripts/archive/analysis/slot_rings.py`, outputs `data/results/2026-10-02_slot_rings/slot_rings_run.txt` (ten places, neighbouring words, line margins, f49v) and `data/results/2026-10-02_slot_pieces/slot_pieces_run.txt` (front and back piece). The cipher built on the result is in `docs/archiv/hypotezy_agenti/mechanismus.md`, section M7.*

Run from the directory `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/slot_rings.py` (everything) or with the argument `pieces` (only the front and back piece).

## Summary

1. **Ten places, on each the most frequent is "nothing"** (except the place a/o for hand 1). The pattern covers 78%, 75% and 69% of the words of hands 1, 2 and 3.
2. **The places are not free.** A word carries 7.8 to 8.5 bits; ten free places would give 12.5 to 13.1. The back places are tied to each other by 0.3 to 0.66 bits, the front ones by 0.27 to 0.40.
3. **Three parts instead of ten.** The front piece (beginning, bench, gallows, second bench), the count of `e`, the back piece (a/o, count of `i`, `d`, final sign, `y`). Across all three hands the front piece has 17 settings above 1% of words and the back 15; for 90% of words 27 front and 14 back are enough.
4. **The number 17 depends on the threshold and on the hand.** Above 0.5% there are 29 front pieces, above 2% there are 11. For hand 1 there are 24 front pieces above 1%, for hand 2 17, for hand 3 15.
5. **Even the three parts are not independent.** The front piece shares with the back 0.56 to 0.74 bits above shuffling within a page, the count of `e` with each of them 0.12 to 0.49. Three free parts would give 9.5 to 9.9 bits, a word carries 7.8 to 8.5.
6. **Between words** the tie is weak and goes in one direction: the back places of a word say something about the beginning of the next word (0.12 to 0.14 bits for hands 2 and 3, for hand 1 only 0.02).
7. **What does not hold:** the counts of `e` and `i` do not step between neighbouring words; the mark at the margin of f49v does not say which place of the word is busy in its line; small angular rings of 2, 3 and 6 sides did not confirm ties between places.

## Ten places

A word is read from left to right by this pattern; each place may stay empty:

```
beginning   bench   gallows                 bench 2   count of e   a/o   count of i   d   final sign   y
qo o q      ch sh   k t p f                 ch sh     e ee eee     o a   i ii iii     d   n r l m s      y
d y s               ckh cth cph cfh
```

Words that fall into the pattern: hand 1 77.8% of 10,481, hand 2 74.8% of 10,806, hand 3 69.2% of 11,703. The rest are words with a different order of signs (for example `l` or `r` in the middle) and the measurement leaves them out.

Shares of the options at each place (of the words that fall into the pattern); "bits" say how much the place carries:

| place | hand 1 | bits | hand 2 | bits | hand 3 | bits |
|---|---|---|---|---|---|---|
| beginning | none 45%, `d` 17%, `o` 16%, `qo` 11%, `y` 6%, `s` 5% | 2.21 | none 36%, `qo` 23%, `o` 21%, `d` 9%, `y` 6%, `s` 4% | 2.25 | none 42%, `o` 25%, `qo` 21%, `d` 6%, `y` 5%, `s` 2% | 2.07 |
| bench | none 70%, `ch` 20%, `sh` 10% | 1.16 | none 75%, `ch` 14%, `sh` 11% | 1.05 | none 75%, `ch` 16%, `sh` 9% | 1.05 |
| gallows | none 58%, `k` 18%, `t` 12%, `cth` 5%, `ckh` 3%, `p` 2% | 1.86 | none 50%, `k` 28%, `t` 14%, `p` 3%, `ckh` 2%, `cth` 1% | 1.84 | none 47%, `k` 28%, `t` 18%, `p` 4%, `ckh` 2%, `cth` 1% | 1.89 |
| bench 2 | none 88%, `ch` 10%, `sh` 2% | 0.60 | none 93%, `ch` 5%, `sh` 1% | 0.40 | none 92%, `ch` 7%, `sh` 1% | 0.45 |
| count of e | none 78%, `e` 16%, `ee` 6%, `eee` 1% | 1.00 | none 61%, `e` 27%, `ee` 11%, `eee` 1% | 1.34 | none 59%, `e` 24%, `ee` 16%, `eee` 1% | 1.46 |
| a/o | `o` 41%, none 35%, `a` 24% | 1.55 | none 58%, `a` 32%, `o` 10% | 1.31 | none 47%, `a` 39%, `o` 15% | 1.45 |
| count of i | none 84%, `ii` 13%, `i` 3% | 0.79 | none 84%, `ii` 9%, `i` 7%, `iii` 1% | 0.83 | none 79%, `ii` 12%, `i` 9%, `iii` 1% | 0.99 |
| d | none 94%, `d` 6% | 0.32 | none 71%, `d` 29% | 0.86 | none 78%, `d` 22% | 0.76 |
| final sign | none 40%, `l` 21%, `r` 18%, `n` 16%, `s` 3%, `m` 3% | 2.14 | none 50%, `l` 18%, `n` 15%, `r` 14%, `s` 2%, `m` 1% | 1.94 | none 46%, `n` 18%, `l` 17%, `r` 15%, `m` 2%, `s` 2% | 2.04 |
| y | none 71%, `y` 29% | 0.87 | none 53%, `y` 47% | 1.00 | none 59%, `y` 41% | 0.97 |

The number of options above 2% of words is by place 6, 3, 5 (for hand 3 only 4), 2, 3, 3, 3, 2, 6 (for hand 2 only 4), 2. If the places could be set independently, 77,760 to 116,640 settings would come out. The hands use 1,317, 935 and 1,169 of them.

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| bits per word, as in the text | 8.46 | 7.82 | 8.34 |
| bits if the ten places were free | 12.50 | 12.83 | 13.13 |
| different settings in the text | 1,317 | 935 | 1,169 |

## Which places are tied

How many bits two places of the same word share, over the same text with values shuffled within a page. The eight strongest ties of each hand:

| tie | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| a/o and final sign | 0.588 | 0.645 | 0.663 |
| count of i and final sign | 0.524 | 0.563 | 0.606 |
| final sign and y | 0.402 | 0.662 | 0.590 |
| a/o and y | 0.283 | 0.414 | 0.419 |
| beginning and gallows | 0.359 | 0.401 | 0.401 |
| a/o and count of i | 0.312 | outside the eight strongest | 0.311 |
| beginning and bench | 0.266 | 0.347 | outside the eight strongest |
| count of e and final sign | outside the eight strongest | 0.368 | 0.370 |
| d and final sign | outside the eight strongest | 0.368 | outside the eight strongest |
| gallows and bench 2 | 0.227 | outside the eight strongest | outside the eight strongest |
| count of e and a/o | outside the eight strongest | outside the eight strongest | 0.300 |

The ties divide into two groups. The back places (a/o, count of i, d, final sign, y) hold together by 0.3 to 0.66 bits: `aiin`, `ol`, `dy` are finished pieces, not three independent choices. The front places (beginning, bench, gallows) hold by 0.27 to 0.40 bits: `qo` stands almost only before a gallows. The count of `e` stands between them and for hands 2 and 3 is tied to the final sign (0.37).

## Front piece and back piece

The front piece is what stands before `e`: beginning, bench, gallows, second bench together (`qok`, `ch`, `otch`). The back piece is everything after `e`: a/o, count of i, `d`, final sign, `y` together (`aiin`, `dy`, `ol`). The shares are of the words that fall into the pattern: 8,152, 8,086 and 8,096 words for hands 1, 2, 3, together 24,334.

### The twenty most frequent front pieces

| rank | hand 1 | hand 2 | hand 3 | all three |
|---|---|---|---|---|
| 1 | `ch` 15.5% | `qok` 15.0% | `ch` 12.6% | `ch` 12.7% |
| 2 | `d` 15.2% | `ch` 9.9% | `qok` 12.1% | `qok` 10.2% |
| 3 | `sh` 8.6% | `sh` 9.1% | none 11.0% | `d` 9.4% |
| 4 | `o` 4.7% | `d` 8.4% | `ot` 8.4% | `sh` 8.3% |
| 5 | `s` 4.6% | `o` 7.3% | `ok` 8.3% | none 6.9% |
| 6 | `ok` 4.5% | none 6.5% | `sh` 7.1% | `ok` 6.3% |
| 7 | `cth` 4.5% | `ok` 6.2% | `d` 4.7% | `o` 5.5% |
| 8 | `qok` 3.8% | `ot` 4.9% | `o` 4.5% | `ot` 5.3% |
| 9 | none 3.3% | `qot` 3.8% | `qot` 3.8% | `s` 3.4% |
| 10 | `ot` 2.6% | `s` 3.6% | `k` 3.1% | `qot` 3.1% |
| 11 | `k` 2.5% | `k` 2.4% | `s` 2.1% | `k` 2.7% |
| 12 | `qot` 1.7% | `qo` 2.3% | `t` 1.7% | `cth` 1.7% |
| 13 | `ckh` 1.6% | `t` 1.7% | `qo` 1.5% | `qo` 1.6% |
| 14 | `kch` 1.5% | `yk` 1.6% | `y` 1.1% | `t` 1.6% |
| 15 | `yk` 1.4% | `yt` 1.5% | `yk` 1.1% | `yk` 1.4% |
| 16 | `dch` 1.4% | `chckh` 1.3% | `opch` 1.0% | `yt` 1.2% |
| 17 | `qotch` 1.4% | `y` 1.1% | `qokch` 1.0% | `y` 1.1% |
| 18 | `otch` 1.3% | `qokch` 0.7% | `chckh` 0.9% | `qokch` 1.0% |
| 19 | `t` 1.3% | `tch` 0.6% | `yt` 0.9% | `chckh` 0.9% |
| 20 | `y` 1.2% | `shckh` 0.6% | `otch` 0.7% | `otch` 0.9% |

### The twenty most frequent back pieces

| rank | hand 1 | hand 2 | hand 3 | all three |
|---|---|---|---|---|
| 1 | `y` 22.2% | `dy` 26.0% | `y` 18.3% | `y` 19.4% |
| 2 | `ol` 15.8% | `y` 17.7% | `dy` 17.5% | `dy` 14.7% |
| 3 | `aiin` 11.2% | `aiin` 8.5% | `aiin` 11.1% | `aiin` 10.3% |
| 4 | `or` 10.6% | `ar` 7.9% | `ar` 8.1% | `ol` 8.5% |
| 5 | none 6.0% | `al` 5.7% | `al` 6.7% | `ar` 6.6% |
| 6 | `o` 5.3% | `ain` 5.7% | `ain` 6.0% | `al` 5.0% |
| 7 | `ar` 3.9% | `l` 5.6% | `ol` 4.9% | `or` 5.0% |
| 8 | `ody` 3.8% | `ol` 4.9% | `l` 3.5% | `ain` 4.6% |
| 9 | `al` 2.5% | none 3.0% | `ody` 2.8% | none 3.9% |
| 10 | `ain` 2.0% | `r` 2.7% | none 2.8% | `l` 3.7% |
| 11 | `r` 2.0% | `or` 2.1% | `o` 2.7% | `o` 2.8% |
| 12 | `l` 1.8% | `ody` 1.5% | `or` 2.2% | `ody` 2.7% |
| 13 | `os` 1.3% | `am` 1.3% | `air` 2.1% | `r` 2.1% |
| 14 | `am` 1.3% | `s` 0.9% | `am` 1.7% | `am` 1.5% |
| 15 | `s` 1.0% | `d` 0.9% | `r` 1.7% | `air` 1.2% |
| 16 | `oiin` 0.9% | `air` 0.8% | `d` 1.1% | `s` 1.0% |
| 17 | `od` 0.9% | `ly` 0.6% | `s` 0.9% | `os` 0.8% |
| 18 | `om` 0.9% | `aly` 0.6% | `os` 0.8% | `d` 0.7% |
| 19 | `air` 0.8% | `o` 0.4% | `aly` 0.7% | `od` 0.5% |
| 20 | `dy` 0.6% | `aiiin` 0.4% | `aiir` 0.4% | `aly` 0.5% |

### How many settings a piece has and how it depends on the threshold

| | hand 1 | hand 2 | hand 3 | all three |
|---|---|---|---|---|
| front piece: different in total | 119 | 111 | 109 | 147 |
| front piece: above 0.5% of words | 31 | 25 | 27 | 29 |
| front piece: above 1% of words | 24 | 17 | 15 | 17 |
| front piece: above 2% of words | 11 | 12 | 11 | 11 |
| front piece: how many are enough for 90% of words | 28 | 23 | 24 | 27 |
| front piece: how many words the 17 most frequent cover | 78.8% | 86.6% | 85.0% | 82.5% |
| front piece: bits | 4.73 | 4.55 | 4.53 | 4.72 |
| back piece: different in total | 71 | 59 | 71 | 87 |
| back piece: above 0.5% of words | 23 | 18 | 19 | 18 |
| back piece: above 1% of words | 14 | 13 | 16 | 15 |
| back piece: above 2% of words | 11 | 13 | 13 | 13 |
| back piece: how many are enough for 90% of words | 15 | 12 | 14 | 14 |
| back piece: how many words the 17 most frequent cover | 92.5% | 95.9% | 94.2% | 93.7% |
| back piece: bits | 3.88 | 3.64 | 3.94 | 4.00 |
| count of e: none, `e`, `ee`, `eee` | 77.6%, 15.7%, 6.0%, 0.7% | 61.2%, 27.0%, 11.3%, 0.5% | 58.7%, 23.6%, 16.2%, 1.4% | 65.8%, 22.1%, 11.2%, 0.9% |

What the table shows:

- **The back piece has a sharp edge, the front does not.** For the back piece the count above the threshold changes little (18, 15, 13 for thresholds 0.5%, 1%, 2%) and the 17 most frequent cover 94% of words. For the front the count changes almost threefold with the threshold (29, 17, 11) and the 17 most frequent cover only 82% of words; behind them is a long tail of compound pieces (`qokch`, `chckh`, `otch`, `opch`).
- **The number 17 for the front piece is the result of two choices:** the threshold of 1% and merging the three hands. Hand 1 has 24 front pieces above 1%, hand 3 has 15.
- **The hands differ mainly in the order.** Hand 1 has `ch` and `d` in front and `y`, `ol`, `aiin`, `or` behind; hands 2 and 3 have `qok` in front and `dy` behind, which for hand 1 is only twentieth (0.6%).

### Are they three independent parts?

They are not. How many bits two parts of the same word share; "shuffled" is the same after shuffling the other part among words of the same page (20 shufflings), "above that" is the difference:

| pair | hand 1 | hand 2 | hand 3 | all three |
|---|---|---|---|---|
| front piece and back piece: measured | 0.783 | 0.931 | 0.792 | 0.754 |
| front piece and back piece: shuffled | 0.224 | 0.187 | 0.208 | 0.130 |
| **front piece and back piece: above that** | **0.559** | **0.744** | **0.584** | **0.624** |
| front piece and count of e: measured | 0.161 | 0.374 | 0.356 | 0.260 |
| front piece and count of e: shuffled | 0.032 | 0.027 | 0.027 | 0.018 |
| **front piece and count of e: above that** | **0.129** | **0.347** | **0.329** | **0.241** |
| count of e and back piece: measured | 0.142 | 0.503 | 0.501 | 0.369 |
| count of e and back piece: shuffled | 0.018 | 0.015 | 0.019 | 0.014 |
| **count of e and back piece: above that** | **0.124** | **0.488** | **0.482** | **0.355** |
| bits per word | 8.46 | 7.82 | 8.34 | 8.66 |
| bits if the three parts were free | 9.60 | 9.53 | 9.93 | 10.02 |

Three parts are a much better description than ten places: the step against free parts is 1.1 to 1.7 bits instead of 4 to 5. But it is not zero. The front piece knows about the back by over half a bit, that is, roughly as much as two places inside the back piece know about each other. The count of `e` is for hand 1 almost free (0.12 and 0.13), for hands 2 and 3 it is tied to both pieces (0.33 to 0.49).

The "shuffled" number is not zero, because for a table with a hundred rows and tens of columns a positive value comes out of chance with eight thousand words, and because the pages each have their own preference. That is why the difference is counted.

## Between words

How many bits a place of a word says about the place of the next word of the same line, above shuffling within a page:

| direction | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| final sign → beginning of the next | 0.024 | 0.142 | 0.116 |
| y → beginning of the next | 0.019 | 0.140 | 0.122 |
| count of e → beginning of the next | at most 0.011 | 0.107 | 0.077 |
| d → beginning of the next | at most 0.011 | 0.080 | 0.071 |
| final sign → gallows of the next | 0.029 | 0.077 | 0.060 |
| y → gallows of the next | 0.021 | 0.072 | 0.064 |

The tie goes from the back places of a word to the beginning of the next word. For hands 2 and 3 it is 0.12 to 0.14 bits, for hand 1 only 0.02. It is the [seam](../../PROPERTIES.md#seam-between-words) known from elsewhere (`docs/pozorovani/hranice_slov.md`), here spelled out by places.

The same place in neighbouring words is almost not held:

| place | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| beginning | 0.005 | 0.025 | 0.018 |
| bench | 0.004 | 0.021 | 0.009 |
| gallows | 0.020 | 0.025 | 0.040 |
| bench 2 | 0.008 | 0.009 | 0.017 |
| count of e | 0.011 | 0.003 | 0.016 |
| a/o | 0.007 | −0.002 | 0.007 |
| count of i | −0.002 | 0.000 | 0.002 |
| d | 0.001 | 0.009 | 0.014 |
| final sign | 0.007 | 0.005 | 0.018 |
| y | 0.007 | 0.001 | 0.011 |

The only place that is held from word to word for all three hands is the gallows (0.02 to 0.04 bits). A disc that stayed put from word to word would give an order of magnitude more.

## Line margins

The first and last word of a line against words inside (lines of three or more words). Listed are the places with the largest difference:

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| first word: beginning occupied | 77% against 50% | 79% against 61% | 77% against 55% |
| first word: further difference | a/o `o` 55% against 42%; gallows `t` 21% against 11% | a/o `o` 20% against 9%; `y` at the end 40% against 48% | without a gallows 63% against 45%; `y` at the end 28% against 42% |
| last word: largest difference | a/o `a` 45% against 21%; beginning `d` 33% against 15% | without `e` 79% against 60%; without `d` 84% against 70% | final `m` 22% against 1%; without `e` 78% against 57% |
| first words in the pattern, outside the pattern | 1,042, 393 | 857, 347 | 746, 436 |
| last words in the pattern, outside the pattern | 962, 473 | 707, 497 | 597, 585 |

The first word of a line has the beginning occupied for all hands in 77 to 79% (inside a line 50 to 61%). The last word of a line has for hand 3 a final `m` in 22% (inside 1%) and for all hands fewer `e`. Mind the last two rows of the table: words at the margin fit the pattern worse than words inside (for the last words of hand 3 only half), so the line margin does something to a word that these ten places do not describe.

## What does not hold

**The counts do not step.** If the count of `e` or `i` were a counter that moves by one from word to word, neighbouring words would differ by one more often than chance gives. They do not:

| | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| count of e: same in neighbouring words (shuffled) | 68.1% (62.2%) | 48.4% (45.3%) | 47.5% (42.4%) |
| count of e: different by one (shuffled) | 23.4% (26.8%) | 38.7% (39.6%) | 35.7% (36.4%) |
| count of i: same (shuffled) | 72.0% (72.3%) | 71.3% (71.4%) | 62.5% (64.0%) |
| count of i: different by one (shuffled) | 5.6% (5.8%) | 12.9% (12.9%) | 16.0% (16.0%) |

The count of `e` repeats somewhat more often in neighbouring words (by 3 to 6 percentage points), a step by one is rather rarer than random. The count of `i` behaves exactly like the shuffled.

**The mark at the margin of f49v does not say which place is busy.** On f49v one sign stands before each of the 26 lines (`docs/pozorovani/rada_znacek.md`). If the mark said with which disc the line turns, the words of the line should carry that sign more often than the words of other lines. The share of words of a line with the sign of the mark, own line minus other lines: −0.038. With marks shuffled among lines the same or more comes out 4,029 times of 5,000. By marks: under `o` the sign is in 67% of words, in other lines also 67%; under `y` 25% against 30%; under `e` 13% against 24%; under `r` 0% against 14%; under `p` 0% against 1%.

![26 signs in the column before the lines of f49v, cut out individually and numbered](../../images/cisla/f49v_sloupec_26.jpg)

**Small angular rings.**

![ten angular rings on one rod set to the word qokeedy; below them the front piece, the count of e and the back piece marked](../../images/mechanismus/m7_krouzky.svg)

The original idea: a word is a row of small rings of 2, 3 and 6 sides (by the number of options at the place: 6, 3, 5, 2, 3, 3, 3, 2, 6, 2), each set separately. The counts of options at the places correspond to this, but the ties do not. Rings set separately would give 12.5 to 13.1 bits per word and tens of thousands of different settings; the text has 7.8 to 8.5 bits and around a thousand settings. The places inside the front and inside the back piece are tied by 0.3 to 0.66 bits, that is, as much as a whole small place carries by itself (bench 2 carries 0.4 to 0.6 bits, `d` 0.3 to 0.9). What looks like five back rings is one piece with fifteen positions.

## What this says about the aid

The most economical description that the measurement bears: **two discs of roughly seventeen positions each and between them a small counter with three positions.** The larger disc carries the front pieces, the smaller the back pieces, the counter says how many `e` are written between them. As a thing for the hand these are two parchment discs and a ring on one pin:

![two discs of seventeen pieces and the counter of e between them; spelling of the word AQUA by syllables on two sheets](../../images/mechanismus/m7_dva_kotouce.svg)

The positions on both discs are real pieces from the manuscript; the arrangement of syllables around them is invented. 17 × 3 × 17 is 867 settings; the hands use 935 to 1,317 different settings of the ten places, that is, the same order.

What this description holds and what it does not:

- **Holds:** the size. The 17 most frequent front pieces, three counts of `e` and the 17 most frequent back pieces cover together most of the words that fall into the pattern (front 82%, back 94%, count of `e` up to two 99%).
- **Does not hold:** independence. Two discs set each separately should share nothing. The front and back pieces share 0.56 to 0.74 bits. Either the discs are not set separately, or what sets them has an internal tie of its own (like the beginning and end of a syllable), or they are not discs.
- **Does not hold entirely:** the edge. The front piece has no sharp end at seventeen. A quarter of the words of hands 1 to 3 do not fall into the pattern at all.
- **Reading back:** of 867 settings 16 give a word that can be composed in two ways (`ol` is none + `ol` and `o` + `l`; likewise `or`, `os`, `ody`, `dy`, `y`, `o`, `s`), and one setting (none, no `e`, none) writes nothing. The remaining 850 read unambiguously.

**The row of seventeen marks on f57v.** The second ring on f57v carries a row of seventeen marks four times round (`docs/pozorovani/rada_znacek.md`, `docs/pozorovani/f57v_kotouc.md`). Seventeen positions of a disc and seventeen marks of a scale offer themselves to be joined. Carefully:

![the row of seventeen marks of the second ring of f57v, all four repetitions one below another](../../images/cisla/f57v_rada_ctyrikrat.jpg)

- Seventeen front pieces come out at the threshold of 1% on the three hands together. At the threshold of 0.5% there are 29, at 2% there are 11, for hand 1 at 1% there are 24. Back pieces at the threshold of 1% are fifteen, not seventeen. The exact agreement of the number is thus half a choice of threshold.
- The marks on f57v are single signs, including rare ones that hardly occur in ordinary words. The front pieces are compound (`qok`, `cth`, `yk`). The row on f57v thus does not list the front pieces; at most it could number the positions.
- The measurement of angles on f57v showed that the rings are not aligned against each other and that the quadrants do not have the same words against the same mark (`docs/pozorovani/f57v_kotouc.md`). That speaks against the drawing being a sketch of this aid in one position.

What remains of it as an honest claim: the order of magnitude fits (a disc with 15 to 25 positions is what would fit on a page of the size of f57v and what the shape of a word asks for), the exact number 17 proves nothing.

**A test by cipher.** A cipher built exactly on this (a syllable per word, the beginning of the syllable chosen by the front piece, the rest of the syllable by the count of `e` and the back piece) is measured in `docs/archiv/hypotezy_agenti/mechanismus.md`, section "[M7. Two discs of seventeen and the e counter](../archiv/hypotezy_agenti/mechanismus.md#m7-two-discs-of-seventeen-and-a-counter-of-e)". The result on 50 texts (`data/results/2026-10-02_cipher_family/cipher_family_run3.txt`, medians):

| | disc turned once per sheet | both discs turn after every word | manuscript |
|---|---|---|---|
| word linkage (bits) | 0.277 | 0.003 | 0.005 |
| core linkage (bits) | 0.032 | 0.002 | 0.000 to 0.003 |
| ending → next core (bits) | 0.026 | 0.072 | 0.030 to 0.082 |
| four most frequent cores | 51% | 51% | 45 to 53% |
| signs per letter of input | 1.38 | 1.39 | |
| different words in the first 10,000 words | 723 | 823 | 2,378 (A), 1,807 (B) |
| different words in 20,000 words | 797 | 855 | 3,290 (B) |
| of the different words stand only once (in 20,000 words) | 8% | 2% | 65 to 68% |
| facts met of 21 | 10 | 9 | |

The form with both discs in motion hits four measures on which earlier ciphers failed. But it fails on what is visible already from the count of 867: the vocabulary is four times smaller than in the manuscript and almost no word stands only once. Two discs of seventeen and a counter thus describe the shape of an ordinary word, but do not produce the whole vocabulary of the manuscript. Missing is the long tail of rare front pieces (147 different, of which 118 below 0.5% of words) and the quarter of words that do not fall into the pattern.

