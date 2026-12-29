# 2026-12-08 qok_fixed_place

```toml
name = "qok_fixed_place"
date = 2026-12-08
what = "`qok-` as one fixed place of the two-disc wheel (`box.wheel.two_discs`): words in `qok` (and `qo`, `q`) are written from the rays of the item `qokar` and only the turn of the inner disc changes, that is what stands under the ray on rings 3 and 4. For every word all turns that write it; the turns of the words of a line as a path of small steps. Description only, without a reader"
question = "Are the endings of the words in `qok-` pieces of the items of rings 3 and 4 that get under the ray `qokar` by turning, more than on a wheel with dealt items and more than for other stems; do the turns of neighbouring words hold, walk in small steps, or jump; does a word determine the turn uniquely?"
measure = "share of words with at least one turn (tokens, types); the smallest distance between the turns of two consecutive q-words with 1 to 3 turns; share of the words of a line / paragraph on the best path when the disc moves between two words at most 0, 1, 2, 4 places of the row (dynamic programming over sets of turns); share of words with a single turn"
null = "same code, 20 draws each. Wheels: `matched`, `slip`, `ring` (as 2026-12-08_skip_step_two_discs) and the same three with ring 1 kept as drawn (`inner matched`, `inner slip`, `inner ring`: `qokar` and its cuts stand, only what turns under them moves). Text: `order` (words of a line in a new order), `page` (words of a page dealt among its lines), `q places` (q-words of a page dealt among the places of q-words)"
control = "`test_qok_common.py` (11 tests): the ways of cutting by the row agree with the tables of the component at turn 65 in four regimes (tolerance × step), the ray `qokar` writes `qokeeody` / `qokeody` / `qokeedy` as yesterday, the sums of paths agree with a path computed line by line. A planted text was not run: it is a description, no reader is built"
script = "workbench/b0/2026-12-08_qok/qok_measure.py (sums), qok_describe.py (tables), qok_show.py (lines word by word), qok_mask.py (addendum: mask over an item, path at an unwritable word), shared qok_common.py; component scripts/box/wheel/two_discs.py unchanged"
commit = "see git log"
verdict = "no as a procedure: that a word in `qok-` has at least one turn says only that its ending is the ending of some item of ring 3 or 4 (a wheel with a dealt inner disc gives the same number per word, other stems the same share); the turns of neighbouring words do not hold or walk in small steps more than in a shuffled text or on a dealt wheel; with tolerance no word determines the turn uniquely. Nothing stands above the nulls in both hands"
result = "words in `qok-` with at least one turn (tolerance, skip step, end of an item): hand 2 458 of 706, hand 3 337 of 609, f57r + f88v + f66r 31 of 49; the wheel with a dealt inner disc (`inner matched`, `inner ring`) 458.0 / 337.0 / 31.0, `inner slip` 373.7 / 290.7 / 23.3 (the difference is `qokeedy` and `qokedy` above `oteeody`). Other stems by the same test: `qok` 0.60, `ok` 0.53, `sh` 0.62, `she` 0.85, `sa` 0.75, `ka` 0.69. From nothing go `-ain` (174) and `-eey` (149). Neighbouring q-words with a turn within 2 places: hand 2 0.83 against 0.79 (`q places`) and 0.80 (`inner matched`); hand 3 0.70 against 0.66 and 0.73. Path with step ≤ 1 by lines: hand 2 0.385 of the words against 0.387 (`order`) and 0.384 (`page`); hand 3 0.296 against 0.297 and 0.297. A single turn: with tolerance 0 of 635 q-words of hand 2, bare ray 88 of 381"
facts = ["I426", "I427"]
files = ["describe_run.txt", "show_lines_run.txt", "sums.npz", "mask_run.txt", "paths_unwritten_run.txt"]
data_in_git = true
filled = "builder (branch vynech_1208), 8 Dec 2026"
```

**Where the assignment came from.** The builder's hypothesis of the skip step from the end of `2026-12-08_skip_step_two_discs` (`> ??`), not measured until today: `qok-` is not a stem like the others but one fixed place of the wheel; the words `qok…` are always written from the same ray and only what stands under it on the inner disc changes, that is the turn. It is not RemoteFox's thesis. His words, as a picture and not a claim (25 Nov 2026): "maybe some circle turns every letter, maybe every word. maybe you have some specific output words, so from qokar you copy qo or qok sometimes more times, because you don't jump randomly along circle 1. idk." Everything else (which ray, which piece, tolerance, skip step, step of the path) are axes.

**Result:** no as a procedure. From the rays of `qokar` 55 to 65% of the words in `qok-` can be written at some turn, but the same number is given by a wheel on which the items of rings 3 and 4 are dealt elsewhere: with 68 turns the ray sweeps over the whole inner disc, so the test says only "the ending of the word is the ending of some item of ring 3 or 4". Other stems of ring 1 come out the same by the same test (`ok` 0.53, `sh` 0.62, `sa` 0.75, `qok` 0.60). The turns of consecutive words do not hold and do not walk in small steps more than when the words in a line or on a page are shuffled, and as a share of reachable words the path on the drawn wheel is shorter than on the dealt ones. With a tolerance of ± half a place no word has a single turn. The two most frequent endings after `-eedy` and `-edy`, `-ain` (174) and `-eey` (149), go from nothing.

**Limits:** only the wheel `12|34`, mark `drawn`; a word from two pieces on one ray (stem from ring 1 + a piece from ring 3 or 4); first reading of the word from `box.sources`; tolerance only 0 and 0.5; skip step only "every `o` of the piece"; nulls after 20 draws; "above how many of 20" is weak for one measure of many (7 levels × 3 texts × 2 units × 5 steps). The path lets the disc move even at a word that cannot be written, so over unreadable words it reaches anywhere (demo `f66r.53`). There was no planted text. Section 5 of the output (mask over `e e o d y`) is a count without a null.

## What is measured

Way = a word composed on one ray at one turn: stem (the head of an item of ring 1 up to the ray, a cut by the number of row signs or by the sign under the ray) + a piece of an item of ring 3 or 4 (end, head, whole, or inside: signs in the row that hold the sign under the ray and do not touch the edge of the item). Seven levels of freedom from "bare ray, cut by the row, end of an item" to "everything" (`qok_common.LEVELS`). Fixed place = ways where the item of ring 1 is `qokar` and the stem `q`, `qo` or `qok`.

The rays of `qokar` (start of the output): place 52 (`l` of the fourth quadrant) gives by a cut by the row `q`, place 53 (`d`) `qo`, place 54 (`r`) `qok`; with tolerance places 52 and 53 give `qok` too (a cut by the sign under the ray).

## 1. Endings of the words in `qok-`

Words with at least one turn, tokens (types), cut `qok`; nulls: mean of tokens (above how many of 20 draws the drawn wheel stands).

| text (words in `qok-`) | level | drawn | from ring 3 / 4 | `inner matched` | `inner slip` | `inner ring` | `matched` | `ring` |
|---|---|---|---|---|---|---|---|---|
| hand 2 (706) | bare, end | 241 (11) | 240 / 192 | 240.9 (2) | 227.7 (17) | 242.2 (0) | 31.9 (19) | 16.0 (20) |
| | bare, end, step | 352 (14) | 249 / 297 | 352.9 (2) | 297.2 (17) | 457.2 (0) | 40.0 (19) | 17.2 (20) |
| | tolerance, end | 243 (12) | 240 / 194 | 243.0 (0) | 242.7 (5) | 243.0 (0) | 32.1 (19) | 16.4 (19) |
| | tolerance, end, step | 458 (17) | 249 / 402 | 458.0 (0) | 373.7 (18) | 458.0 (0) | 45.4 (19) | 22.9 (20) |
| | + head, whole, inside | 460 (19) | 251 / 411 | 460.0 (0) | 377.4 (14) | 460.0 (0) | 48.5 (19) | 24.8 (20) |
| | everything (also stem by sign) | 460 (19) | 251 / 411 | 460.0 (0) | 434.2 (4) | 460.0 (0) | 439.5 (1) | 293.6 (15) |
| hand 3 (609) | bare, end | 201 (15) | 200 / 145 | 203.3 (2) | 184.8 (20) | 204.0 (5) | 18.4 (19) | 11.7 (20) |
| | tolerance, end, step | 335 (23) | 212 / 267 | 337.0 (0) | 290.7 (19) | 337.0 (0) | 28.4 (19) | 15.9 (20) |
| | everything | 349 (28) | 226 / 290 | 351.0 (0) | 338.2 (9) | 351.0 (0) | 335.1 (3) | 236.1 (15) |
| f57r + f88v + f66r (49) | bare, end | 18 (9) | 14 / 14 | 17.9 (2) | 16.2 (17) | 27.9 (0) | 4.4 (19) | 1.4 (20) |
| | tolerance, end, step | 31 (12) | 14 / 27 | 31.0 (0) | 23.3 (16) | 31.0 (0) | 5.0 (19) | 2.0 (20) |
| | everything | 34 (14) | 17 / 29 | 34.0 (0) | 31.5 (4) | 34.0 (0) | 32.6 (1) | 21.0 (13) |

(The null columns are for an arbitrary cut `q` / `qo` / `qok`; for the drawn wheel it differs from the cut `qok` by at most 3 words.)

- **Against the wheel with a dealt inner disc there is no difference.** `inner matched` and `inner ring` give with tolerance per word the same as the drawn wheel. Where an item falls on the disc does not matter, a turn always brings it under the ray.
- **`inner slip`** (ring 4 as a whole shifted by a random angle) gives less: 373.7 against 458 (hand 2), 290.7 against 337 (hand 3). The whole difference is `qokeedy` and `qokedy`: a cut of `oteeody` by the number of row signs after `ot` comes out only at some phases of ring 4 against the row. It is the same item as yesterday.
- **`matched`, `ring`, `slip` with a dealt ring 1** give a tenth, because `qokar` lies elsewhere there and a cut by the row does not make `qok` from it (on 1 wheel of 20, `stems_run.txt` of yesterday's folder). As soon as the stem may also be cut by the sign under the ray, the difference disappears (460 against 439.5, above 1 of 20).
- Words in `qo-` without `qok-` (`qot-`, `qol-` …): hand 2 170 of 364, hand 3 104 of 355, `inner matched` 170.0 and 104.0. Words in `q-` without `qo-`: 7 of 24 and 3 of 21.

**Other stems by the same test** (hand 2 + hand 3 + 507 words; words that begin with the stem and can be written from an item that gives it; level tolerance, end, step; on the right everything):

| stem | items of ring 1 | words beginning with it | written | share | everything | share |
|---|---|---|---|---|---|---|
| `qok` | `qokar` | 1,362 | 824 | 0.60 | 843 | 0.62 |
| `qo` | `qokar` | 2,093 | 340 | 0.16 | 366 | 0.17 |
| `ok` | `okal` (2×) `okees` `okeey` `okey` | 652 | 346 | 0.53 | 353 | 0.54 |
| `ot` | `otey` `oty` | 628 | a cut by the row does not give it | | 379 | 0.60 |
| `sh` | `sh` `sher` `shkeal` | 1,006 | 628 | 0.62 | 652 | 0.65 |
| `she` | `sher` | 745 | 630 | 0.85 | 636 | 0.85 |
| `sa` | `saly` `sar` | 159 | 119 | 0.75 | 119 | 0.75 |
| `ka` | `karody` | 115 | 79 | 0.69 | 79 | 0.69 |
| `pch` | `pchchy` | 77 | 53 | 0.69 | 55 | 0.71 |
| `d` | `d` `dal` `daiir` … | 651 | 349 | 0.54 | 351 | 0.54 |
| `a` | `a` `ar` | 590 | 376 | 0.64 | 376 | 0.64 |

`ch-` has no item on ring 1 (only inside `pchchy`), so `ch-` words are not written by this shape at all. `qok` does not stand out among the others; here too `inner matched` gives for all stems the same as the drawn wheel (the whole table: section 1b of the output).

**Ending → item and cut → turn** (cut `qok`; tokens f57r + f88v + f66r / hand 2 / hand 3; the first level that writes the ending; `o−` = `o` of the piece skipped; the whole table also for `qo-`: section 1c of the output):

| ending | tokens | item (ring) | turn |
|---|---|---|---|
| `-eedy` | 2 / 103 / 80 | `oteeody` (4) `o−` | 64, 65 |
| `-edy` | 1 / 103 / 40 | `oteeody` (4) `o−`, only with tolerance | 63, 64, 65 |
| `-aiin` | 0 / 52 / 74 | `aiin` (4); `chedaiin` (3); `daiin` (3) | 47; 22, 23; 54, 66 |
| `-al` | 2 / 64 / 30 | `dal` (3); `otodal` (4); `deeodal` (3); `otal` (3) | 1; 3; 12; 61 |
| `-y` | 7 / 38 / 13 | `chety` (3); `ofchey` (3); `otey` (3); `oteeody` (4); `sheky` (4) | 16; 47; 50; 62; 67 |
| `-ar` | 1 / 34 / 20 | `kedar` (3); `teodar` (4); `dkedar` (3) | 3, 4; 8; 31 |
| `-ey` | 1 / 29 / 24 | `otey` (3) | 51 |
| `-ol` | 1 / 16 / 10 | `lkeeol` (3) | 35 |
| `-eody` | 10 / 0 / 1 | `oteeody` (4), only with tolerance | 63, 64, 65 |
| `-chey` | 1 / 1 / 8 | `ofchey` (3) | 48, 49 |
| `-eed`, `-ed` | 0 / 8 / 9 | `okeeod` (3) `o−` | 40, 41 |
| `-or` | 1 / 1 / 7 | `tchor` (3) | 8 |
| `-eeody` | 3 / 0 / 3 | `oteeody` (4) | 64, 65 |
| `-eeo`, `-eo` | 2 / 1 / 11 | only inside: `deeodal` `lkeeol` `okeeod` `oteeody` | 12, 13; 34, 35; 40, 41; 63, 64 |

32 endings of 120 can be written (843 tokens of 1,364). **Endings that go from nothing under the rays of `qokar`, at no turn and no level** (88 endings, 521 tokens):

| ending | f57r + f88v + f66r / hand 2 / hand 3 | why |
|---|---|---|
| `-ain` | 0 / 132 / 42 | on rings 3 and 4 there is only `aiin` (`daiin` 2×, `aiin` 2×, `chedaiin`), `ain` nowhere |
| `-eey` | 4 / 50 / 95 | `e e y` is in no item of rings 3 and 4; `okeey` is on ring 1 |
| `-chdy`, `-chedy`, `-chy` | 1 / 11 / 25 | `ch` before `dy` / `y` only in `ofchey`, `chety` |
| `-am` | 0 / 5 / 7 | `am` is not on the inner disc (`rkedam`, `daram` are on ring 1) |
| `-eeey` | 0 / 1 / 10 | |
| `-air` | 0 / 2 / 7 | |
| `-aly`, `-eor`, `-eedar`, `-shy`, `-aldy`, `-an`, `-shedy` | 5 to 8 each | |

For `qo-`: `-tedy` (42), `-tain` (32), `-taiin` (30), `-tar` (24), `-pchedy` (16) do not go; `-l` (86, `dal`, `otodal`, `l` …), `-teedy` (47, `oteeody` `o−` at 64), `-ty` (32, `chety` at 16), `-tal` (26, `otal` at 61) go.

**From which items the words in `qok-` go** (section 1d; tolerance, end, step; a word is counted at every item that writes it): `oteeody` 24 / 245 / 138 (turns 62 to 65: `qokeedy qokedy qokeody qokeeody qokdy qoky qokody`), `aiin` and `daiin` 0 / 52 / 74 (`qokaiin`), `chedaiin` 0 / 52 / 75 (also `qokedaiin`), `otey` and `ofchey` 8 to 9 / 67 to 68 / 37 to 45 (`qokey`, `qoky`, `qokchey`), `dal` `otal` `otodal` `deeodal` 2 / 67 / 32 to 35 (`qokal`), `kedar` `dkedar` `teodar` 1 / 36 / 21 (`qokar`). Half of the written words of hand 2 stand on one item and four neighbouring turns.

## 2. The turn as a message, or as a state

**Consecutive q-words** with 1 to 3 turns in a line: the smallest distance of their turns along the circumference, in places of the row (section 2a). Level tolerance, end, step:

| text | pairs | 0 | 1–2 | 3–4 | 5+ | within 2 places | `q places` | `inner matched` | `inner ring` |
|---|---|---|---|---|---|---|---|---|---|
| hand 2, line | all | 70 | 4 | 0 | 15 | 0.83 | 0.79 (18) | 0.80 (17) | 0.65 (18) |
| | two different words | 32 | 4 | 0 | 15 | 0.71 | 0.69 (15) | 0.65 (17) | 0.41 (19) |
| hand 2, paragraph | all | 175 | 19 | 0 | 48 | 0.80 | 0.79 (17) | 0.75 (16) | 0.58 (20) |
| hand 3, line | all | 39 | 1 | 0 | 17 | 0.70 | 0.66 (14) | 0.73 (3) | 0.62 (13) |
| | two different words | 21 | 1 | 0 | 17 | 0.56 | 0.56 (11) | 0.60 (2) | 0.44 (16) |
| hand 3, paragraph | all | 81 | 5 | 2 | 41 | 0.67 | 0.65 (15) | 0.66 (11) | 0.52 (19) |
| f57r + f88v + f66r, line | all | 6 | 1 | 0 | 0 | 1.00 | 0.64 (18) | 0.89 (16) | 0.82 (11) |

The turns "hold" in four fifths of the pairs, but they hold just as much when the q-words of a page are dealt to other places, also on the wheel with a dealt inner disc. They hold because the words with few turns are almost all above `oteeody` (62 to 65); who neighbours whom does not enter into it. The distribution is two-peaked (0 or 5 and more places), small steps 1 to 4 are almost absent: either the same place, or a jump. On 507 words there are 7 pairs.

**Path over all words** (sections 2b and 2c; stem from any item of ring 1; share of all words of the text on the best path; step = by how many places the disc may move between two words; "free" = words that have at least one turn). Level tolerance, end, step, by lines:

| text | step | drawn | `order` | `page` | `matched` | `slip` | as a share of reachable: drawn | `matched` |
|---|---|---|---|---|---|---|---|---|
| hand 2 | 0 | 0.348 | the same | 0.344 (19) | 0.300 (20) | 0.298 (20) | 0.754 | 0.832 (0) |
| | 1 | 0.385 | 0.387 (4) | 0.384 (15) | 0.323 (20) | 0.322 (19) | 0.834 | 0.895 (0) |
| | 2 | 0.404 | 0.406 (3) | 0.404 (7) | 0.333 (20) | 0.332 (20) | 0.875 | 0.922 (0) |
| | 4 | 0.427 | 0.428 (3) | 0.427 (8) | 0.344 (20) | 0.343 (20) | 0.925 | 0.952 (1) |
| | free | 0.462 | | | 0.361 (20) | 0.361 (20) | | |
| hand 3 | 0 | 0.264 | the same | 0.264 (10) | 0.242 (20) | 0.241 (20) | 0.751 | 0.824 (0) |
| | 1 | 0.296 | 0.297 (6) | 0.297 (8) | 0.264 (20) | 0.264 (20) | 0.843 | 0.900 (0) |
| | 2 | 0.312 | 0.312 (18) | 0.311 (17) | 0.272 (20) | 0.273 (20) | 0.889 | 0.929 (0) |
| | 4 | 0.326 | 0.327 (4) | 0.327 (3) | 0.281 (20) | 0.281 (20) | 0.927 | 0.958 (0) |
| | free | 0.352 | | | 0.293 (20) | 0.293 (20) | | |
| 507 words | 0 | 0.258 | the same | 0.263 (2) | 0.244 (17) | 0.244 (18) | | |
| | 1 | 0.290 | 0.289 (9) | 0.290 (11) | 0.265 (20) | 0.265 (20) | | |
| | 2 | 0.304 | 0.305 (4) | 0.303 (8) | 0.275 (19) | 0.273 (19) | | |

- The drawn wheel stands above the dealt ones at all steps, but just as much already in the column "free": it is the number of words that have a turn at all (stems `qok` and `she` of a cut by the row, as yesterday), not the path. As a share of reachable words the path on the drawn wheel is **shorter** than on the dealt ones (0.754 against 0.832, below all 20).
- Against the shuffled order of words in a line (`order`) and against words dealt among the lines of a page (`page`) a path of small steps writes nothing extra in either hand. The only row above the null of the text is step 0 by lines in hand 2 (0.348 against 0.344, above 19 of 20) and step 0 by paragraphs in hand 3 (0.214 against 0.210, above 20 of 20); that is "stands for the whole section", measured on 7 Dec, by 0.4% of the words. It is carried by the cluster `qokeedy` / `qokedy` in a line.
- On the widest level (everything) the drawn wheel does not stand even above the dealt wheels (hand 2, step 1: 0.468 against 0.464, above 12 of 20).
- By paragraphs the same (hand 2, step 1: 0.357 against 0.358 `order`, 0.355 `page` above 18).

The picture "the disc turns a little after every word" is therefore not visible in the text, and the picture "stands for a line" only at the edge.

## 3. Uniqueness

Words with a turn and of them those with a single one (section 3):

| text | level | q-words with a fixed turn | with a single | words with any way | with a single turn |
|---|---|---|---|---|---|
| hand 2 | bare, end | 381 | 88 | 1,657 | 135 |
| | bare, end, step | 528 | 121 | 1,953 | 215 |
| | tolerance, end, step | 635 | 0 | 2,069 | 29 |
| | everything | 640 | 0 | 2,447 | 1 |
| hand 3 | bare, end | 287 | 99 | 1,648 | 160 |
| | tolerance, end, step | 444 | 3 | 1,965 | 46 |
| | everything | 465 | 0 | 2,489 | 0 |

With a tolerance of ± half a place, without which the ray does not write `qokeody` next to `qokeeody`, no word of hand 2 determines the turn uniquely: every ending comes out at two to four neighbouring turns and `-aiin`, `-al`, `-ar`, `-y` in addition from three to five items scattered over the disc. With the bare ray a quarter to a third of the written q-words has a single turn (88 of 381, 99 of 287), that is 8 and 10% of all q-words of the hand. A procedure that a reader would read back it is not in any form.

## 4. Demo word by word

`show_lines_run.txt`, level tolerance, end, step; step of the path at most 2 places. "Fixed" = the turns at which the word is written by the ray `qokar`; "any" = from any item of ring 1.

```
f66r.54   slovo      pevná natočení             jakákoli            cesta krok  jak
          qokeeody   64,65                      64,65                 64        qok<qokar + eeody<oteeody r4, r q4
          qokeody    63,64,65                   63,64,65              64   +0   qok<qokar + eody<oteeody r4, r q4, posunutý paprsek
          qokeody    63,64,65                   63,64,65              64   +0   totéž
          qokar      3,4,8,9,26,27,31,32,59,60  totéž                 64   +0   nenapíše (kedar 3,4; teodar 8,9; ar 26,27; dkedar 31,32; daro 59,60)
          sheky      -                          4–8,10–12,32–34       64   +0   nenapíše
          qokeeody   64,65                      64,65                 64   +0   qok<qokar + eeody<oteeody r4
          okedy      -                          16                    64   +0   nenapíše (ok<okees + edy<oteeody bez o, f q1, při 16)
          kodary     -                          -                     64   +0

f66r.51   sair shekey qokeedar   -                                    14        nenapíše
          okal       -                          13,14,22–27,33–36     14   +0   ok<okees + al<otal r3, f q1
          okedy      -                          16                    16   +2   ok<okees + edy<oteeody r4 bez o, f q1
          qokeedy    64,65                      64,65                 16   +0   nenapíše
          qokal      1,2,3,12,13,61,62          totéž                 16   +0   nenapíše
          okedy      -                          16                    16   +0   ok<okees + edy<oteeody r4 bez o
          qokshd     -                          -                     16   +0

f66r.53   shdy 0–9,28,29…; qotedy chdy chedy qotedal chcpheor ykady bez natočení; dar (64 natočení); qotey 50,51,52
          cesta 0 → 66 → 64 → … → 52 po dvou místech přes šest slov, která napsat nejdou

f66r.50, 52, 55   z 26 slov mají natočení 4 (pdaiin, oteedy, okeody při 16, dyky); qokees, qokeey nemají žádné

f57r.3    qokeeody   64,65        64    qok<qokar + eeody<oteeody
          cheooky    -            64
          qokeody    63,64,65     64    qok<qokar + eody<oteeody
          sheey      61–64 (jakákoli)   64    she<sher + ey<otey r3, e q4
          okeody     16 (jakákoli)      64    nenapíše
          cheody cheeody cheekeody  -
f57r.4    dchos cheocthy cheody -; qoteeody 63,64,65; octhody -; okeeody 16,17; chteody cheody s -
          cesta stojí na 16 (píše okeeody), qoteeody nenapíše
f57r.5–6  qokcho -; daiin (65 natočení); z 9 slov f57r.6 mají natočení dy a kedaiin (13,14,15)
```

Where it holds: `f66r.54` and `f57r.3`, words in `qok-` + the ending `oteeody`, turn 64. There the disc stands the whole line and it is yesterday's finding. Everywhere else a third of the words have a turn and the turns are scattered.

## 5. Where it breaks

- **Coverage is an inventory, not geometry.** With 68 turns the ray sweeps over the whole inner disc; "the word has a turn" means "the ending of the word is the ending of an item of ring 3 or 4", and that holds on every wheel with the same items. `qok-` is in this no different from `ok-`, `sh-`, `sa-`, `d-`.
- **A quarter of the words in `qok-` has an ending that is not on the inner disc**: `-ain` (174) and `-eey` (149). `ain` is nowhere on the wheel, `eey` only in `okeey` on ring 1. Another fifth (`-chdy`, `-chedy`, `-am`, `-eeey` …) neither.
- **The same ending after another stem wants another turn.** `qokedy` wants 63 to 65, `okedy` 16 (`okees` above `oteeody`), and in a line they alternate word by word: `f66r.51` `okal okedy qokeedy qokal okedy`, `f66r.54` `qokeeody okedy`, `f57r.3–4` `qokeody … okeody`, `qoteeody … okeeody`. The disc would jump between neighbouring words by 19 to 20 places there and back. The item `oteeody` can be under only one stem at a time.
- **The turns hold only where one item repeats.** Half of the written `qok-` words stand on `oteeody` at 62 to 65; the other endings want 1, 3, 8, 12, 22, 35, 47, 51, 61 and in the text they do not follow one another in any order of the disc (pairs have distance 0, or 5 and more).
- **With tolerance the turn cannot be told from the word**, without tolerance `qokeody` next to `qokeeody` is not written.

## What follows from it (the builder's hypothesis, not measured)

> ?? It is not only the place on the outer disc that is fixed, the whole posture is fixed: at turn 64 `oteeody` (ring 4) and `aiin` (ring 3) lie together under the rays of `qokar` and the disc does not move. What changes is **which of the five signs `e e o d y` are copied** (mask: `eeody`, `eedy`, `eey`, `eody`, `edy`, `ey`, `dy`, `y` …, 12 shapes with `y` kept), or one sign of the family `a` from ring 3 is taken in their place (`aiin`, `ain`, `al`, `ar`, `am`, `air`; by the wheel alphabet one sign). That is the skip from yesterday carried through: not "skip `o`" but "from the end of `oteeody` copy only some signs", and `-eey`, which today goes from nothing, is `eeody` without `o d`. A count without a null (section 5 of the output): such an ending has 1,084 of 1,362 words in `qok-` (0.80; 612 mask, 472 family `a`). But the same holds for `qot-` 0.71, `ok-` 0.68, `ot-` 0.69, `lk-` 0.70 (`ch-` 0.42, `sh-` 0.52), and `ok` and `ot` do not lie above `oteeody` at turn 64. The ending therefore does not depend on the stem on the ray: stem and ending are two independent choices and the ending has its own fixed place (`oteeody` + `aiin`), not `qok`. To try in place: (a) the mask keeps the order `e e o d y` without exception (`-dey`, `-yd` would refute it) and the remaining fifth of the endings (`-ol`, `-chdy`, `-chedy`, `-or`) is one more step (`ch` inserted before `dy`, `ol` from `lkeeol`), not a free collection; (b) which mask comes is not given by the stem or the neighbour, otherwise it carries nothing; (c) 12 shapes of the mask and 6 signs of the family `a` is a lot of freedom for short endings, so a null first: the same mask over another seven-sign item and over shuffled endings.

**What belongs to RemoteFox to decide:** whether the mask over `oteeody` should be tried further (it is a return to "one ending from which signs are skipped", that is to I416 to I418 from another side); and whether `-ain` and `-aiin` after a stem should for this purpose be taken as the same sign of family `a`, or as two.

**Files:** `describe_run.txt` (rays of `qokar`; 1 coverage; 1b other stems; 1c ending → item → turn for `qok-` and `qo-` and endings from nothing; 1d items; 2a neighbouring q-words; 2b paths; 2c paths as a share of reachable; 3 uniqueness; 5 count for the hypothesis), `show_lines_run.txt` (`f66r.50–55`, `f57r.3–6` word by word, two levels), `sums.npz` (sums of the drawn wheel and of all draws, from `qok_measure.py`, ~13 min).

## Addendum: the word ending as a mask over `oteeody`

`mask_run.txt`, `paths_unwritten_run.txt`, script `qok_mask.py`, tests `test_qok_mask.py` (8). It measures the hypothesis of the section above (the builder's, not RemoteFox's): the ending of a word after the stem is which of the five signs `e e o d y` of the item `oteeody` are copied, or one sign of the family `a`, independently of the stem. Description with nulls, without a reader.

**Result of the addendum:** partly. `oteeody` is the first among the items of the wheel for such a mask by a margin and the drawn order of the five signs is the best of 60 orders; but the mask and the family `a` together write only 35 to 48% of the endings of all words (for stems with a gallows in hands 2 and 3 65 to 87%, on f57r + f88v + f66r 56 to 65%, `lk` has 4 words there), no set of items of the wheel reaches 0.9 (all items of rings 3 and 4 together 0.63), and stem and ending are not independent: there are three classes of stems.

**How a word is divided** (the builder's axis): the word by units of the first reading (`ch`, `sh`, `ain`, bench = one unit), stem = the longest of 24 beginnings (`qok qot qop qof qo ok ot op of lk lt ch sh d s l r y k t p f q o`), ending = the rest. A word without a stem is entirely an ending; a word that is only a stem has an empty ending and the mask does not write it. Mask "with `y`": signs in order, the last always kept (12 shapes); "free": at least one sign (23 shapes).

**How it differs from I416 to I418.** Those measured a single sign of the mask, `o` between the run of `e` and `d`: I416 whether `o` is a setting of a section across different bodies (no), I417 and I418 counts of `o` by paragraphs and the dictionary `-eody`. Here `o` in time is not measured, but the whole ending against the inventory of the wheel (is it exactly `oteeody`? in this order?), how many endings of the book carry such a shape at all, the binding of the ending to the stem and whether signs of the mask other than `o` change between sections. The row "holds `o`" in the table of sections below repeats I417 by another measure and adds nothing to it.

### 1. How many endings does the mask write and is it `oteeody`?

Share of words (tokens), mask with `y` / family `a` / both; in parentheses how many of the 12 shapes the text uses:

| stem | hand 2 | hand 3 | f57r + f88v + f66r |
|---|---|---|---|
| all words (4,481 / 5,589 / 507) | 0.277 / 0.205 / 0.482 (7) | 0.214 / 0.235 / 0.449 (12) | 0.235 / 0.112 / 0.347 (10) |
| `qok` | 0.459 / 0.409 / 0.868 | 0.425 / 0.296 / 0.721 | 0.592 / 0.061 / 0.653 |
| `qot` | 0.474 / 0.322 / 0.795 | 0.332 / 0.316 / 0.648 | |
| `ok` | 0.337 / 0.406 / 0.743 | 0.295 / 0.354 / 0.649 | 0.417 / 0.167 / 0.583 |
| `ot` | 0.432 / 0.302 / 0.734 | 0.325 / 0.346 / 0.671 | |
| `lk` | 0.344 / 0.438 / 0.781 | 0.314 / 0.384 / 0.698 | |
| `ch` | 0.475 / 0.019 / 0.494 | 0.336 / 0.045 / 0.380 | 0.271 / 0.000 / 0.271 |
| `sh` | 0.571 / 0.024 / 0.595 | 0.416 / 0.037 / 0.453 | |
| `d` | 0.128 / 0.480 / 0.608 | 0.029 / 0.591 / 0.620 | |

The free mask (23 shapes) adds for all words 0.7 to 3.3 points (0.284 / 0.237 / 0.268). Freedom: the mask can do 12 (23) endings, the book has 594 (hand 2) and 1,053 (hand 3) different endings and of the shapes of the mask it uses 7 and 12 (15 and 23); a quarter of the words is carried by six shapes: hand 2 `-edy` 482, `-eedy` 254, `-ey` 177, `-y` 154, `-eey` 141, `-dy` 30; hand 3 `-edy` 305, `-eey` 292, `-eedy` 215, `-ey` 175, `-y` 77, `-dy` 40, `-eody` 39.

Nulls (all words, mask with `y`):

| null | hand 2 | hand 3 | 507 words |
|---|---|---|---|
| `e e o d y` | 0.277 | 0.214 | 0.235 |
| (a) the best five signs in a row from another item of rings 3 and 4 with 5 to 8 signs (11 items) | `deeodal` [`e o d a l`] 0.139 | `daiin` / `chedaiin` [`d a i i n`] 0.133 | `deeodal` 0.079 |
| (b) 200 random fives from the units of endings by frequency: mean / at most (above how many) | 0.030 / 0.276 (200) | 0.024 / 0.207 (200) | 0.017 / 0.140 (200) |
| (c) another order of the five signs: how many of 59 write more; the best other | 0; `e o e d y` 0.277 (tie) | 0; `e o e d y` 0.209 | 0; `e o e d y` 0.221 |
| (d) endings dealt among words of the same stem | the same (a check of the code) | the same | the same |

- `oteeody` is first in all three texts and writes two to three times more than the second item. For the stem `d` it is not first: there `d a i i n` leads (0.227 and 0.355 against 0.128 and 0.029).
- The drawn order is not worse than any of the 59 others. In hand 2 it is a tie, not a win: the mask hardly takes `o` there (10 words), so where `o` stands in the five does not matter; the order `e e d y` decides. In hand 3 and on the 507 words, where `-eody` is, the drawn order wins narrowly (0.214 against 0.209; 0.235 against 0.221).
- Limit: that endings of words go `e`, `e`, (`o`), `d`, `y` is just as well the grammar of the word as an item of the wheel; `oteeody` is itself a typical word. A null that would keep the grammar of the word and not the item is not here, so (a) to (c) say "it is this item and this order, if any", not "it is a copy from the wheel".

### 2. What the mask cannot do

Outside the mask (free) and the family `a` there are 2,289 of 4,481 words of hand 2, 2,949 of 5,589 of hand 3, 314 of 507. `-ain`, `-aiin`, `-al`, `-ar`, `-am` are the family `a` (inside); from an item `ain` and `aiin` could go from `d a i i n` by skipping (`daiin`, `chedaiin`), `al` from `dal`, `otal`, `otodal`, `deeodal`, `ar` from `kedar`, `teodar`; `am` is not on the inner disc. The most frequent endings outside (f57r + f88v + f66r / hand 2 / hand 3) and the items from which they could go by the same mask:

| ending | tokens | items |
|---|---|---|
| `-l` | 6 / 246 / 97 | `dal`, `otal`, `deeodal`, `lkeeol` (3), `otodal` (4) |
| empty (word = stem) | 10 / 126 / 130 | nothing |
| `-ol` | 10 / 127 / 101 | `lkeeol`, `deeodal`, `otal` (3), `otodal` (4) |
| `-chedy` | 7 / 104 / 116 | no item of the wheel |
| `-eol` | 8 / 37 / 77 | `lkeeol`, `deeodal` |
| `-r` | 0 / 61 / 49 | `kedar`, `dkedar`, `tchor`, `daro`, `aros` (3), `teodar`, `ar` (4) |
| `-chey` | 6 / 46 / 49 | `ofchey`, `chety` |
| `-or` | 9 / 44 / 41 | `tchor`, `teodar` |
| `-ckhy`, `-cthy`, `-eckhy`, `-ecthy`, `-ckhey` | 11 / 139 / 82 | none (there is no bench on the wheel) |
| `-chdy`, `-shedy`, `-eeey`, `-cheol`, `-aiiin`, `-cheey` | 27 to 77 each | none |
| `-eor` | 8 / 18 / 23 | `teodar` |

**Set of items** (free mask over a whole item, greedily, all three texts together): `oteeody` 0.263 → + `chedaiin` 0.395 → + `deeodal` 0.515 → + `teodar` 0.589 → + `chety` 0.605; all 25 items of rings 3 and 4 together 0.626, with ring 1 (53 items) 0.676. No set reaches 0.9: what is missing are the endings with `ch` / `sh` before `edy` (`-chedy`, `-shedy`, `-chdy`), the bench and empty endings. Nulls (100 wheels of the same number of items and lengths): signs of items dealt among items: first item 0.125 (at most 0.217), 14 items 0.262 (at most 0.404), the drawn above 100 of 100; every sign drawn from the units of endings: first item 0.217 (at most 0.333, the drawn above 83 of 100), 14 items 0.491 (at most 0.617, above 100 of 100). With a free mask over seven signs, therefore, `oteeody` as one item certainly does not stand above a random row from the units of endings (83 of 100; a mask over 7 signs has 91 shapes); a set of four items does.

### 3. Stem and ending are not independent

Mutual information stem × ending (bits; words with a stem whose ending is written by the mask or the family `a`; nulls: endings of those words dealt within a line / page, 200 draws, mean and above how many):

| text | words | all stems | line | page | only `qok qot ok ot lk` | line | page |
|---|---|---|---|---|---|---|---|
| hand 2 | 2,108 | 0.513 | 0.108 (200) | 0.089 (200) | 0.055 (1,083 words) | 0.039 (200) | 0.040 (197) |
| hand 3 | 2,347 | 0.514 | 0.166 (200) | 0.136 (200) | 0.082 (1,275 words) | 0.061 (200) | 0.053 (200) |
| 507 words | 183 | 1.222 | 0.869 (200) | 0.808 (200) | 0.561 (71 words) | 0.559 (108) | 0.551 (110) |

Half a bit of the 3.3 to 3.8 bits of entropy of the ending. It is carried by the division of stems into three classes (hand 2, share of the words of a stem with the given ending):

| stem | `-edy` | `-eedy` | `-ey` | `-eey` | `-y` | `-ain` | `-aiin` | `-al` | `-ar` |
|---|---|---|---|---|---|---|---|---|---|
| `qok` | 0.17 | 0.17 | 0.05 | 0.08 | 0.06 | 0.21 | 0.08 | 0.10 | 0.05 |
| `qot` | 0.18 | 0.22 | 0.03 | 0.02 | 0.14 | 0.13 | 0.07 | 0.10 | 0.08 |
| `ok` | 0.13 | 0.16 | 0.03 | 0.07 | 0.05 | 0.19 | 0.14 | 0.09 | 0.11 |
| `ot` | 0.20 | 0.14 | 0.08 | 0.05 | 0.11 | 0.12 | 0.05 | 0.10 | 0.12 |
| `ch` | 0.49 | 0.07 | 0.21 | 0.10 | 0.03 | 0.00 | 0.00 | 0.02 | 0.01 |
| `sh` | 0.48 | 0.09 | 0.22 | 0.09 | 0.03 | 0.00 | 0.00 | 0.02 | 0.02 |
| `d` | 0.01 | 0.01 | 0.00 | 0.00 | 0.19 | 0.17 | 0.20 | 0.20 | 0.20 |

Stems with a gallows (`qok qot ok ot lk`) take both the mask and the family `a` and differ little among themselves (0.055 bits against 0.039, above the null, but by 0.02 bits); `ch` and `sh` take only the mask and the family `a` hardly at all (2 to 5%); `d` only the family `a` and of the mask `-y`. "Stem and ending are two independent choices" therefore does not hold across the whole book; it nearly holds within stems with a gallows.

**What switches between sections of a page** (chi-squared of the sign over the sections of a page, sum over pages; null: endings dealt among the words of a page, 200 draws, mean and above how many):

| sign of the mask | hand 2 | hand 3 | f57r + f88v + f66r |
|---|---|---|---|
| takes `o` | 19.1 against 14.3 (173); only 10 words | 205.5 against 146.8 (200) | 25.2 against 17.0 (187) |
| takes `d` | 108.0 against 49.6 (200) | 209.5 against 145.8 (200) | 15.0 against 17.3 (67) |
| takes both `e` | 55.1 against 49.2 (146) | 212.6 against 145.5 (200) | 25.6 against 17.2 (190) |
| takes at least one `e` | 69.2 against 48.4 (192) | 191.0 against 145.2 (199) | 11.9 against 17.2 (31) |
| family `a` instead of the mask | 104.5 against 50.3 (200) | 250.9 against 145.4 (200) | 29.6 against 16.3 (197) |

In hands 2 and 3 it is not only `o` that switches between paragraphs: just as strongly or more strongly it changes whether the ending takes `d` (`-edy` against `-ey`) and whether it is the mask or the family `a`; in hand 3 all five signs. On f57r, f88v and f66r the family `a` and `o` are above the null most, `d` not, but there are 136 words with the mask there. In place: `f57r.1–5` 15 words with the mask, 12 with `o`, 11 with `d`, 5 with `ee`; `f57r.6–11` 10 words, 2 / 8 / 5; `f88v.15–20` 22 words, 17 / 16 / 3; block `qor` (`f66r.54–56`) 7 words, 5 / 6 / 3; block `rary` 4 words, 0 / 4 / 2 (the whole table at the end of `mask_run.txt`).

### 4. The path of turns when the disc does not move for free at an unwritable word

`paths_unwritten_run.txt`; level tolerance, end, step; by lines; step ≤ 1 place; share of all words on the best path:

| what the disc does at a word without a turn | text | drawn | `order` | `page` | `matched` | share of reachable: drawn / `matched` |
|---|---|---|---|---|---|---|
| moves as elsewhere (above) | hand 2 | 0.385 | 0.387 (4) | 0.384 (15) | 0.323 (20) | 0.834 / 0.895 (0) |
| | hand 3 | 0.296 | 0.297 (6) | 0.297 (8) | 0.264 (20) | 0.843 / 0.900 (0) |
| stands (a step only at a word with a turn) | hand 2 | 0.375 | 0.375 (11) | 0.371 (19) | 0.315 (20) | 0.812 / 0.874 (0) |
| | hand 3 | 0.286 | 0.285 (14) | 0.284 (16) | 0.257 (20) | 0.813 / 0.875 (0) |
| the path breaks and continues from anywhere | hand 2 | 0.414 | 0.418 (0) | 0.417 (1) | 0.341 (20) | 0.896 / 0.946 (0) |
| | hand 3 | 0.322 | 0.325 (1) | 0.324 (0) | 0.280 (20) | 0.916 / 0.954 (0) |

The picture does not change. When the disc stands at an unwritable word, the drawn order is at the level of the shuffled one (hand 2 above 11 of 20 `order`, above 19 of 20 `page`, a difference of 0.4% of the words; hand 3 above 14 and 16); when the path breaks, the actual order of words is **below** the shuffled one (above 0 and 1 of 20). As a share of reachable words the drawn wheel is in all three forms below all the dealt ones.

### Where the addendum breaks and what follows from it (the builder's hypothesis, not measured)

- The mask over one item carries a quarter of the words; with the family `a` not quite a half. The other half has endings that are not on the wheel at all (`ch` / `sh` inside the ending: `-chedy` 227, `-shedy` 77, `-chdy` 77; the bench; the bare stem).
- The stem binds the ending: `ch` / `sh` → mask, `d` → family `a`, gallows → both.

> ?? `-chedy`, `-shedy`, `-chey`, `-chdy` are the same shapes of the mask (`edy`, `ey`, `dy`) with `ch` / `sh` before them, and `ch` / `sh` as a stem takes the same mask and the family `a` not. `ch` / `sh` therefore does not look like a stem next to `qok`, `ok`, `ot`, but like the first sign of the ending: a word would be [stem with a gallows or nothing] + [`ch` / `sh` or nothing] + [mask `e e o d y`], and the family `a` would stand in the place of the pair [`ch` / `sh`] + [mask], not beside it. To try in place: after taking `ch` / `sh` out of the ending (`qokchedy` → `qok` + `ch` + `edy`) the mask has for words with `ch` / `sh` in the middle the same distribution of shapes as for words in `ch-` / `sh-`, and different from bare `qok-`, `ok-`; and the family `a` after a `ch` / `sh` in the middle is missing just as after `ch-` (2 to 5%). `ch` and `sh` are on the wheel as signs (`ofchey`, `chety`, `sheky`, `tchor`, `chedaiin`), before `e d y` not.

**Files of the addendum:** `mask_run.txt` (1 shares and nulls by texts and stems; 2 endings outside the mask; 2b set of items; 3 mutual information and tables stem × ending; 3b sections), `paths_unwritten_run.txt` (path in three forms, steps 0 to 4, all three texts).
