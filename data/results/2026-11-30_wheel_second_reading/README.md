# 2026-11-30 wheel_second_reading

```toml
name = "wheel_second_reading"
date = 2026-11-30
what = "Verification of three descriptive findings about wheel f57v from an independent second reading of the data (30 Nov 2026): the gallows of the inscription of ring 1 against the row under it, the endings after a run of `e` on the wheel against languages A and B, the margin of f66r against the text and against the inscriptions of ring 1."
question = "Do the reported diagnostics measure what they claim, do the same numbers come out from the `box` components, and do they hold against nulls computed by the same code?"
measure = "1. Number of items of ring 1 with a gallows (20) under which the same sign stands in the row (under the sign itself / under the arc of the item, window ± 0, 1, 2 places). 2. Share of `dy` among the endings after the last run of `e`; coverage of the endings after `ee`; the whole profile of the endings of the items of rings 1, 3, 4 against A and B (Jensen-Shannon, value JS(wheel, B) − JS(wheel, A)). 3. Counts of features in the 15 words of the margin; profile of the first and last sign against the pool."
null = "1. Ring 1 dealt as `matched` (`box.wheel.dealt_items`, 200 draws) and the row turned by 1 to 67 places. 2. A sample of words A and a sample of words B of the same size with the same lengths in units (1,000 draws). 3. 15 words drawn without replacement (10,000×) from the body of f66r, from the labels of the book and from the items of ring 1; for the profile in pairs (sample against the rest of the pool). No binomial p over tokens."
control = "1. `box.control`, registration before measuring the drawn wheel (sha256 in the output): a planted wheel with 20, 10 and 5 items above their own sign of the row found (of 7.1 / 5.3 / 3.5), a planted wheel with the row turned by 8 places not (z −0.6). PASSED. 2. Without registration; samples A and B check each other (on the right side 0.88 to 1.00). 3. Strength of the profile: 15 words of the body of f66r rejected as a sample of labels in 0.95, as a sample of ring 1 only in 0.21; false alarm 0.04 to 0.06."
script = "workbench/b0/2026-11-30_overeni/second_common.py (reading in the wheel alphabet, splitting a run of `e`, profile, draws), gallows_over_row.py, wheel_endings.py, margin_as_ring1.py, test_second_common.py"
commit = "see git log"
verdict = "The numbers of the second reading hold in all three. 1: there is no alignment (formally weak, power 0.77). 2: the narrow claim (no `dy` right after `e` on the wheel) holds as a description; the general \"the wheel writes like A\" does not. 3: the margin is not a sample of the text or of the labels (holds); whether it is a sample of the inscriptions of ring 1, undecided."
result = "1: 1 / 4 / 6 of 20 (± 0 / 1 / 2 places) against the turned row 1.44 / 3.44 / 5.44 (p 0.88 / 0.43 / 0.44) and against the dealt ring 0.66 / 3.15 / 6.66 (p 0.51 / 0.39 / 0.81); registered line from +0.14. 2: `dy` after a run of one / two `e`: wheel 0 of 16 / 0 of 7, A 0.7 % / 1.4 %, B 41.7 % / 35.8 %, f66r 32.4 % / 20.7 %; coverage of the endings after `ee` A 71.7 %, B 45.5 %, without `dy` 72.7 % and 70.9 %; profile of the last sign of items of 2+ signs −0.010 (samples A −0.009 to +0.086, samples B −0.101 to −0.006). 3: `ch`/`sh`/bench 0 of 15 and `-dy` 0 of 15; P(0) from the body < 0.0001 and 0.004, from the labels 0.007 and 0.065, from ring 1 0.021 and 0.23; `qo-` 4 of 15 (ring 1 has one such item)."
facts = ["I405", "I406", "I407"]
files = ["gallows_over_row_run.txt", "wheel_endings_run.txt", "margin_as_ring1_run.txt"]
data_in_git = true
filled = "builder, 30 Nov 2026"
```

**Where this comes from.** Three descriptive findings from an independent second reading of the data (30 Nov 2026). The code of that reading is not in the repo; here its diagnostics are repeated with our own code over `box.sources` and `box.wheel` and supplemented with nulls. All the choices of measure below are choices of the agents, not RemoteFox's.

**Result:** The reported numbers fit (1 / 4 / 6 of 20; 12 of 1,875 and 9 of 698 in A, 2,737 of 6,778 and 1,106 of 3,138 in B; 0 of 15 and 0 of 15). The gallows of the inscription of ring 1 does not stand above its sign of the row (z +0.14, the check passed; the box's word "weak", strength 0.77). On the wheel there is no `dy` right after `e` and in that the wheel resembles A, but the whole profile of the endings of the inscriptions is not closer to A. The margin of f66r is not a sample of the text or of the labels; against the inscriptions of ring 1 undecided.

**Limits:** 20 items with a gallows, 16 + 7 items of the wheel with an ending after a run of `e`, 53 items of two or more signs, 15 words of the margin. Measure 1 sees alignment of about five items of twenty, not weaker. The profile of the margin against ring 1 has no strength (0.21). The manuscript is paragraph text (kind P) where RemoteFox read it, his reading, elsewhere ZL; the body of f66r from the paper transcription.

**Files:** `gallows_over_row_run.txt`, `wheel_endings_run.txt`, `margin_as_ring1_run.txt`.

## 1. The gallows of the inscription of ring 1 against the row (`gallows_over_row_run.txt`)

Places under an item in two ways: under the arc of the whole item (the reported way) and under the gallows itself (the one place of the row nearest the centre of the sign). `f` and `p` separately and merged.

| under what | window | hits | ring dealt as `matched` (p) | row turned, 68 positions (p) |
|---|---|---|---|---|
| item | ± 0 | 1 of 20 | 0.66 (0.51) | 1.44 (0.88) |
| item | ± 1 | 4 of 20 | 3.15 (0.39) | 3.44 (0.43) |
| item | ± 2 | 6 of 20 | 6.66 (0.81) | 5.44 (0.44) |
| sign | ± 0 | 1 of 20 | 0.88 (0.62) | 1.00 (0.65) |
| sign | ± 1 | 4 of 20 | 3.15 (0.39) | 3.00 (0.28) |
| sign | ± 2 | 6 of 20 | 5.71 (0.57) | 5.00 (0.34) |

With `f` = `p` merged the hits are the same (1 / 4 / 6). By sign (under the sign, ± 0 / 1 / 2): `k` 11 items, 1 / 2 / 3; `t` 3 items, 0 / 1 / 1; `f` 4 items, 0 / 0 / 1; `p` 2 items, 0 / 1 / 1. The only exact hit is the second `okal` (place 41), whose `k` stands above the `k` of the row. Three gallows (`okey`, `otey`, the lone `k`) stand above the mark 171 and three (`yty`, `karody`, `shkeal`) above the mark 169v.

Check: a planted wheel 20 of 20 gives 20 hits against 7.3 ± 1.8 (z 7.1), 10 of 20 gives 11 (z 5.3), 5 of 20 gives 6 (z 3.5); with the row turned by 8 places 0 hits (z −0.6).

Limit of the reported null: the row is seventeen signs four times around, so 68 turns give only 13 to 44 different images and the smallest p it can give is 4 of 68. This changes nothing about the conclusion "there is nothing there".

## 2. Endings after a run of `e`: wheel against A and B (`wheel_endings_run.txt`)

Splitting: a run is the longest series of units `e` in a row, the last run of a word is taken and the ending is everything after it (`ch`, `sh` and bench gallows are not `e`). The reported splitting (the first run of exactly one or two `e` over the written word) is beside it in the output and gives the reported numbers exactly.

| | `dy` after one `e` | `dy` after `ee` |
|---|---|---|
| wheel, rings 1, 3, 4 | 0 of 16 | 0 of 7 |
| A | 13 of 1,910 (0.7 %) | 10 of 703 (1.4 %) |
| B | 2,819 of 6,760 (41.7 %) | 1,117 of 3,121 (35.8 %) |
| f66r | 36 of 111 (32.4 %) | 6 of 29 (20.7 %) |
| hand 1 | 8 of 1,780 (0.4 %) | 9 of 665 (1.4 %) |
| hand 5 | 112 of 345 (32.5 %) | 31 of 105 (29.5 %) |

The wheel does have `dy`, just not right after `e`: `dshdy`, `karody`, `oteeody`.

Coverage of the endings after `ee` by the endings that the wheel has after `ee` (`od`, `odal`, `ody`, `ol`, `s`, `y`): A 504 of 703 (71.7 %), B 1,420 of 3,121 (45.5 %), f66r 18 of 29. Without the endings `dy` it is 72.7 % and 70.9 %: the coverage is the same finding a second time, not a new one.

The whole profile of the endings (positive value = closer to the first of the pair; in brackets the range of 2.5 to 97.5 % of the samples):

| items | profile | pair | wheel | samples of the first | samples of the second |
|---|---|---|---|---|---|
| all (106) | last sign | A / B | +0.065 | +0.032 to +0.097 | −0.066 to +0.004 |
| of 2+ signs (53) | last sign | A / B | −0.010 | −0.009 to +0.086 | −0.101 to −0.006 |
| of 2+ signs (53) | last sign | hand 1 / hand 5 | −0.048 | +0.013 to +0.142 | −0.134 to −0.019 |
| of 2+ signs (53) | last two | A / B | +0.000 | +0.037 to +0.173 | −0.177 to −0.047 |
| ring 1, 2+ signs (30) | last sign | A / B | −0.016 | −0.024 to +0.105 | −0.113 to +0.009 |

The wheel comes out closer to A only with the one-sign items counted. Inscriptions of two or more signs lie by the last sign on the side of B and of hand 5; by the last two signs they are far from both (JS 0.42 to A and to B).

Hands: `box.sources` distinguishes them. It lists the text on f57v as hand 1 (the hand of almost all pages of A), f66r as hand 5 (seven pages, language B). Both are in the tables.

## 3. The margin of f66r (`margin_as_ring1_run.txt`)

Fifteen words from the paper transcription: `rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral`. Pools only from words of two or more units: body of f66r 278, labels of the book without f66r and f57v 1,024, items of ring 1 30.

| feature | margin | body of f66r: mean in 15, P(≤) | labels: mean, P(≤) | ring 1: mean, P(≤) |
|---|---|---|---|---|
| `ch` / `sh` / bench | 0 | 7.65; < 0.0001 | 4.14; 0.007 | 2.51; 0.021 |
| ends in `dy` | 0 | 4.67; 0.004 | 2.50; 0.065 | 1.02; 0.23 |
| has `e` | 2 | 7.67; 0.002 | 4.44; 0.13 | 5.01; 0.026 |
| has a gallows | 6 | 7.77; 0.25 | 9.49; 0.055 | 9.02; 0.028 |
| begins with `qo` | 4 | 2.37; P(≥) 0.20 | 0.09; P(≥) < 0.0001 | 0.50; P(≥) < 0.0001 |
| has the sign of the family `a` | 11 | 4.70; P(≥) 0.0004 | 7.86; P(≥) 0.082 | 8.01; P(≥) 0.037 |

Profile of the first + last sign (p = how often a true sample of the pool is at least as far from the rest of it as the margin): body of f66r 0.0015, labels < 0.0001, ring 1 0.29. The strength of the same test: a sample of the body is rejected as a sample of ring 1 only in 0.21, so 0.29 says nothing.

Words that are an item of ring 1 exactly: 2 of 15 (`saly`, `saiin`); 15 words of the body of f66r give at least as many in 0.083, of the labels in 0.054.

The margin is therefore not a sample of the text or of the labels. It differs from the text in the same direction as ring 1 (fewer `ch` / `sh`, fewer `e`, no `-dy`, more of the family `a`) and goes further than it; a plain sample of its inscriptions it is not, because it has `qo-` four times and ring 1 once (`qokar`).

## A fourth thing from the same reading (not repeated)

A model with a counter on ring 4. Its evaluation (`evaluate_flow.py`, not in the repo) in the line "drawn against matched" does not measure the share of words taken apart: for words that have a gallows, `ch` or `sh`, it takes a pair (run of `e`, ending) and counts how many of these pairs on a page fall into the one best window of 17 items of ring 4, where the table of the window is built by hand rules (it reads `d` as `dy`, assigns the length of the run of `e` by the order of repetition in the window), and the left half of the word, ring 1 and the bench are not tried.
